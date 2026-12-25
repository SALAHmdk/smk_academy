"""Contenu de la formation « Ressources humaines : recrutement et paie » (SMK Academy).

Fil rouge : Camille, assistante RH récemment recrutée chez « Fraîcheur Express », PME de 45 salariés
spécialisée dans la livraison de produits frais à Lyon. Elle gère le recrutement, l'administration du
personnel et la préparation de la paie. Les taux, plafonds et montants (SMIC, cotisations) évoluent :
la formation renvoie vers service-public.fr, urssaf.fr et code.travail.gouv.fr.
`scripts/build_seed.py --content ressources_humaines --json` produit content/build/ressources-humaines.json.
"""

COURSE = {
    "slug": "ressources-humaines",
    "title": "Ressources humaines : recrutement et paie",
    "subtitle": "Les bases de la fonction RH.",
    "description": (
        "Découvrez les fondamentaux de la fonction RH en France : recruter sans discriminer, choisir et "
        "rédiger un contrat de travail, intégrer, gérer le temps de travail et les absences, comprendre "
        "un bulletin de paie, accompagner la formation et gérer les fins de contrat. Vous suivez Camille, "
        "assistante RH dans une PME de logistique. Chaque leçon propose des exercices corrigés et chaque "
        "module se termine par un quiz noté sur 20."
    ),
    "category": "Management et RH",
    "category_slug": "management-rh",
    "topic": "RH",
    "cover_label": "RH",
    "level": "debutant",
    "duration_minutes": 360,
    "objectives": [
        "Conduire un recrutement dans le respect du droit",
        "Choisir le bon contrat de travail et réussir l'intégration",
        "Gérer le temps de travail, les congés et les absences",
        "Lire et vérifier un bulletin de paie",
        "Connaître les règles essentielles de la vie du contrat et de sa fin",
    ],
    "prerequisites": ["Aucun prérequis"],
    "status": "published",
    "is_premium": True,
    "position": 84,
}

M1_L1 = r"""
## La fonction ressources humaines

La fonction **ressources humaines** (RH) accompagne les salariés tout au long de leur parcours dans l'entreprise : du recrutement au départ. Elle veille à ce que l'entreprise dispose des **bonnes compétences**, au **bon moment**, dans le **respect du droit** et dans de bonnes conditions de travail.

Chez Fraîcheur Express, Camille travaille avec Sophie, responsable administrative et financière, et avec les managers des équipes de préparateurs et de livreurs.

## Les grandes missions RH

| Mission | Exemples chez Fraîcheur Express |
|---|---|
| Recrutement et intégration | Recruter des préparateurs de commandes, des chauffeurs-livreurs |
| Administration du personnel | Contrats, déclarations, registre du personnel, dossiers salariés |
| Paie | Préparer les éléments variables, vérifier les bulletins |
| Temps de travail | Plannings, heures supplémentaires, congés, absences |
| Formation et compétences | Plan de développement des compétences, entretiens professionnels |
| Relations sociales | Comité social et économique (CSE), dialogue avec les représentants |
| Santé et sécurité | Prévention des risques, visites médicales, document unique |
| Fin de contrat | Démissions, ruptures, licenciements, documents de fin de contrat |

## Les sources du droit du travail

Les règles applicables à un salarié viennent de plusieurs sources, qui s'articulent entre elles :

- le **Code du travail** : les règles légales (durée du travail, SMIC, congés, licenciement) ;
- la **convention collective** de la branche : elle complète ou adapte la loi pour un secteur (pour Fraîcheur Express, celle du transport routier ou du commerce de gros selon son activité principale) ;
- les **accords d'entreprise** négociés avec les représentants du personnel ;
- le **contrat de travail** de chaque salarié ;
- le **règlement intérieur** (obligatoire à partir de 50 salariés), qui fixe les règles d'hygiène, de sécurité et de discipline.

En principe, la règle la plus favorable au salarié s'applique, mais les accords d'entreprise peuvent primer sur la convention de branche dans de nombreux domaines : on vérifie toujours la règle applicable.

## Où trouver l'information fiable

- **code.travail.gouv.fr** : informations officielles du ministère du Travail, simulateurs, conventions collectives ;
- **service-public.fr** et **entreprendre.service-public.fr** : fiches pratiques ;
- **urssaf.fr** : cotisations sociales et déclarations ;
- **Légifrance** : textes de loi et conventions collectives.

## La confidentialité et les données personnelles

La fonction RH manipule des **données personnelles** sensibles : adresse, numéro de sécurité sociale, salaire, arrêts maladie, situation familiale. Le **RGPD** impose de ne collecter que les données nécessaires, de les protéger, d'en limiter l'accès et de ne pas les conserver au-delà de la durée utile. Camille range les dossiers dans un espace sécurisé auquel seules les personnes habilitées ont accès.

## À retenir

- La fonction RH accompagne les salariés du recrutement au départ, dans le respect du droit.
- Missions : recrutement, administration, paie, temps de travail, formation, relations sociales, santé, fin de contrat.
- Code du travail, convention collective, accords d'entreprise, contrat et règlement intérieur s'articulent.
- Les données RH sont sensibles : le RGPD impose minimisation, protection et confidentialité.

## Exercices

### Exercice 1 — Identifier la source

Où Camille doit-elle chercher en priorité : (a) la durée de la période d'essai d'un préparateur ; (b) les horaires précis de Mehdi ; (c) les règles disciplinaires en cas de non-port des chaussures de sécurité ?

```solution-text
(a) Dans le Code du travail (durées maximales) et la convention collective (qui peut prévoir des durées
plus courtes), puis dans le contrat de travail, qui doit mentionner la période d'essai.
(b) Dans le contrat de travail et les plannings, dans le respect de la durée du travail légale et
conventionnelle.
(c) Dans le règlement intérieur, qui fixe les règles de sécurité et l'échelle des sanctions.
```
"""

M1_L2 = r"""
## Définir le besoin

Un recrutement réussi commence **avant** la publication de l'annonce. Fraîcheur Express doit remplacer un préparateur de commandes et créer un poste de chauffeur-livreur.

Camille et le manager se posent les bonnes questions :

- Faut-il **remplacer à l'identique** ou faire évoluer le poste ?
- Le besoin est-il **permanent** ou **temporaire** (pic d'activité, remplacement d'une absence) ?
- Peut-on le pourvoir **en interne** (mobilité, promotion) ?

## La fiche de poste

La **fiche de poste** décrit le poste :

```text
Intitulé : Préparateur de commandes (H/F)
Rattachement : responsable d'entrepôt
Missions : préparer les commandes à l'aide d'un terminal, contrôler la qualité et la température
des produits frais, charger les camions, participer aux inventaires
Horaires : du lundi au vendredi, 5 h – 12 h, 35 heures hebdomadaires
Conditions : travail en environnement froid (4 °C), port de charges, équipements fournis
Compétences : rigueur, respect des règles d'hygiène et de sécurité ; CACES (chariots) apprécié
Rémunération : selon convention collective et expérience
```

## Le profil recherché

On distingue :

- les **compétences indispensables** (critères éliminatoires) : le permis C pour un chauffeur poids lourd ;
- les **compétences souhaitées** : une expérience en logistique du froid ;
- les **qualités professionnelles** utiles au poste : ponctualité, rigueur, travail en équipe.

Exiger trop de critères non nécessaires réduit le nombre de candidats et peut exclure des profils capables d'apprendre.

## L'annonce

Une bonne annonce est **claire**, **attractive** et **non discriminatoire** :

- intitulé précis, mention « H/F » ;
- présentation de l'entreprise et de ses atouts ;
- missions, horaires, lieu, type de contrat ;
- rémunération ou fourchette (la transparence attire les candidats ; les règles européennes de transparence salariale renforcent cette tendance) ;
- modalités de candidature.

Elle ne doit contenir aucune mention discriminatoire (âge, sexe, origine, situation de famille…) et doit être rédigée en français.

## Les canaux de diffusion

- **France Travail** et les sites d'emploi généralistes ou spécialisés en logistique ;
- les **réseaux sociaux professionnels** ;
- la **cooptation** (recommandation par les salariés), souvent efficace ;
- les **écoles** et centres de formation (pour les apprentis et les métiers techniques) ;
- les **agences d'intérim** et cabinets de recrutement ;
- le **site carrière** de l'entreprise.

## Le coût d'un mauvais recrutement

Un recrutement raté coûte cher : temps passé, formation perdue, désorganisation de l'équipe, nouveau recrutement. D'où l'importance de bien définir le besoin et de soigner la sélection et l'intégration.

## À retenir

- On définit le besoin avant de recruter : remplacement, évolution, permanent ou temporaire, interne ou externe.
- La fiche de poste décrit missions, conditions et compétences ; on distingue l'indispensable du souhaitable.
- L'annonce est claire, attractive, en français, et sans aucune mention discriminatoire.
- On diversifie les canaux : France Travail, sites d'emploi, cooptation, écoles, intérim.

## Exercices

### Exercice 1 — Corriger une annonce

Repérez les problèmes de cette annonce et proposez une correction : « Cherche jeune livreur dynamique, 25-35 ans, sans enfants, disponible tôt le matin, permis B. »

```solution-text
Problèmes : « jeune » et « 25-35 ans » (âge), « livreur » au seul masculin (sexe), « sans enfants »
(situation de famille) : ce sont des critères discriminatoires interdits. L'annonce manque aussi
d'informations (contrat, horaires, rémunération, lieu).
Correction : « Chauffeur-livreur (H/F) en CDI à Lyon – permis B exigé. Tournées de livraison de produits
frais du lundi au vendredi, prise de poste à 5 h. Rémunération selon convention collective et expérience.
Candidature par email. »
```
"""

M1_L3 = r"""
## Sélectionner les candidatures

Pour l'offre de préparateur, Camille reçoit 60 candidatures. Elle les trie selon les **critères définis à l'avance** dans la fiche de poste, de manière identique pour tous. Une grille de présélection garantit l'équité et facilite la justification des choix.

## L'entretien de recrutement

L'entretien vérifie les compétences, la motivation et l'adéquation au poste. Une structure **identique pour tous les candidats** permet de les comparer objectivement :

1. **Accueil** et présentation du déroulé.
2. **Présentation** de l'entreprise et du poste (horaires, froid, port de charges : dire la vérité évite les départs rapides).
3. **Parcours** du candidat, à partir d'**exemples concrets** : « Racontez-moi une situation où vous avez dû travailler vite sans faire d'erreur. »
4. **Mise en situation** : visite de l'entrepôt, test de préparation sur terminal.
5. **Questions du candidat**.
6. **Conclusion** : prochaines étapes et délai de réponse.

## Les questions interdites

Le Code du travail interdit toute **discrimination** à l'embauche. Les informations demandées doivent avoir un **lien direct et nécessaire** avec le poste et les aptitudes professionnelles. Sont notamment interdites les questions sur :

- l'origine, la nationalité (sauf vérification de l'autorisation de travail), le nom ;
- le sexe, l'orientation sexuelle, l'identité de genre ;
- l'âge, la situation de famille, la grossesse, le projet d'enfant ;
- l'état de santé, le handicap (sauf adaptation du poste à la demande du candidat) ;
- les opinions politiques, l'activité syndicale, les convictions religieuses ;
- l'apparence physique, le lieu de résidence.

Le candidat n'est pas tenu de répondre à une question discriminatoire. L'employeur s'expose à des sanctions pénales et civiles.

## Évaluer objectivement

Après chaque entretien, Camille complète une **grille d'évaluation** avec les mêmes critères pour tous, notés à partir de faits observés. Elle se méfie des **biais** : la première impression, la ressemblance avec soi, l'effet de halo (une qualité marquante qui masque le reste).

## Les vérifications

- **Les diplômes et permis** exigés pour le poste (copie du permis C pour un chauffeur).
- **L'autorisation de travail** pour un candidat étranger hors Union européenne : l'employeur doit la vérifier auprès de l'administration avant l'embauche.
- **Les références** : un contact avec un ancien employeur, avec l'accord du candidat.

## Répondre à tous les candidats

Informer les candidats non retenus est une marque de respect et protège l'image de l'employeur. Les candidatures non retenues sont conservées pour une durée limitée (une durée de deux ans est souvent recommandée), avec l'information du candidat, conformément au RGPD.

## À retenir

- Les candidatures sont triées selon des critères définis à l'avance, identiques pour tous.
- L'entretien est structuré, fondé sur des exemples concrets et complété par une mise en situation.
- Les questions doivent avoir un lien direct avec le poste ; les critères discriminatoires sont interdits.
- Grille d'évaluation, vérifications (diplômes, autorisation de travail) et réponse à tous les candidats.

## Exercices

### Exercice 1 — Questions légales

Reformulez en questions légales et utiles : (a) « Vous êtes marié ? Vos enfants sont gardés le matin ? » ; (b) « Vous avez des problèmes de dos ? »

```solution-text
(a) Interdite (situation de famille). Question possible : « Le poste commence à 5 h du lundi au vendredi.
Ces horaires sont-ils compatibles avec votre organisation ? »
(b) Interdite (état de santé). Question possible : « Le poste implique du port de charges et un travail
au froid. Avez-vous déjà occupé un poste avec ces conditions ? Avez-vous des questions sur les équipements
fournis ? » L'aptitude médicale relève de la médecine du travail.
```
"""

M2_L1 = r"""
## Les principaux contrats de travail

Le choix du contrat dépend de la nature du besoin. En France, le **contrat à durée indéterminée** (CDI) est la forme normale et générale de la relation de travail ; les autres contrats ne peuvent être utilisés que dans des cas précis.

## Le CDI

Le **CDI** n'a pas de date de fin. Il peut être à temps plein ou à temps partiel. Il peut prévoir une **période d'essai**, dont la durée maximale dépend de la catégorie du salarié (Code du travail et convention collective), renouvelable une fois si un accord de branche le prévoit et si le contrat le mentionne.

## Le CDD

Le **contrat à durée déterminée** (CDD) est réservé à des **cas limitativement énumérés** par la loi, notamment :

- le **remplacement** d'un salarié absent (congé maladie, congé maternité) ;
- l'**accroissement temporaire d'activité** (pic saisonnier, commande exceptionnelle) ;
- les **emplois saisonniers** ;
- certains secteurs où il est d'usage de ne pas recourir au CDI.

Il ne peut pas pourvoir durablement un emploi lié à l'activité normale et permanente de l'entreprise. Il doit être **écrit**, préciser son motif, et être remis au salarié dans les délais légaux. Sa durée maximale et le nombre de renouvellements sont encadrés. À la fin du contrat, le salarié perçoit en principe une **indemnité de fin de contrat** (prime de précarité), sauf exceptions (CDD saisonnier, embauche en CDI à l'issue, refus d'un CDI équivalent…).

Un CDD irrégulier (sans motif valable ou sans écrit) peut être **requalifié en CDI** par le conseil de prud'hommes.

## Le travail temporaire (intérim)

L'entreprise fait appel à une **agence d'intérim**, qui emploie et rémunère le salarié et le met à disposition. Les cas de recours sont les mêmes que pour le CDD. Fraîcheur Express y recourt pour les pics d'activité de fin d'année.

## Le temps partiel

Le contrat à **temps partiel** prévoit une durée inférieure à la durée légale ou conventionnelle. Il doit être écrit et préciser la durée, sa répartition entre les jours de la semaine, et les conditions de modification. Une durée minimale hebdomadaire s'applique en principe, sauf exceptions (demande du salarié, accord de branche).

## L'alternance

- Le **contrat d'apprentissage** associe formation en centre (CFA) et travail en entreprise, pour préparer un diplôme ou un titre professionnel.
- Le **contrat de professionnalisation** vise une qualification professionnelle.

Les apprentis ont un statut de salarié, avec une rémunération qui dépend de leur âge et de leur année de formation. Des aides à l'embauche d'alternants existent ; leurs montants évoluent régulièrement.

## Les mentions et la forme

Le CDI à temps plein peut en théorie être verbal, mais l'employeur doit remettre au salarié des **informations écrites** sur les éléments essentiels de la relation de travail (identité des parties, lieu, poste, date de début, durée de l'essai, rémunération, durée du travail, congés, convention collective…). En pratique, un contrat écrit est toujours recommandé.

## À retenir

- Le CDI est la forme normale ; il peut prévoir une période d'essai encadrée.
- Le CDD est écrit et réservé à des cas précis ; mal utilisé, il peut être requalifié en CDI.
- L'intérim répond aux mêmes cas de recours ; le temps partiel doit être écrit et détaillé.
- L'apprentissage et le contrat de professionnalisation associent travail et formation.

## Exercices

### Exercice 1 — Choisir le contrat

Quel contrat Camille propose-t-elle : (a) remplacer Leïla pendant son congé maternité ; (b) un poste de comptable unique dans l'entreprise ; (c) renforcer l'équipe pendant les trois semaines de pic de Noël ; (d) former un jeune au CAP conducteur livreur ?

```solution-text
(a) Un CDD de remplacement, qui précise le nom et le poste de la salariée remplacée.
(b) Un CDI : le poste correspond à l'activité normale et permanente de l'entreprise.
(c) Un CDD pour accroissement temporaire d'activité ou un recours à l'intérim.
(d) Un contrat d'apprentissage, en lien avec un CFA.
```
"""

M2_L2 = r"""
## Les formalités d'embauche

Avant et lors de l'arrivée d'un salarié, l'employeur doit accomplir plusieurs **formalités obligatoires**. Camille utilise une check-list pour ne rien oublier.

## La déclaration préalable à l'embauche

La **déclaration préalable à l'embauche** (DPAE) doit être effectuée auprès de l'**URSSAF** (ou de la MSA pour le régime agricole) **avant** la prise de poste, au plus tôt huit jours avant. Elle permet notamment l'immatriculation du salarié et la demande de visite d'information et de prévention. L'absence de DPAE est considérée comme du **travail dissimulé**, lourdement sanctionné.

## Le registre unique du personnel

Chaque établissement tient un **registre unique du personnel**, qui recense tous les salariés dans l'ordre des embauches, avec des mentions obligatoires (nom, emploi, qualification, dates d'entrée et de sortie, nature du contrat…). Il peut être tenu sous forme numérique.

## Le suivi médical

Le salarié bénéficie d'une **visite d'information et de prévention** auprès du service de prévention et de santé au travail, dans les délais prévus après la prise de poste. Pour les postes à **risques particuliers** (par exemple certains travaux exposant à des risques spécifiques), un **examen médical d'aptitude** est réalisé avant l'affectation, avec un suivi renforcé.

## La mutuelle et la prévoyance

L'employeur du secteur privé doit proposer une **complémentaire santé collective** à ses salariés et financer au moins la moitié de la cotisation. Des cas de dispense existent (par exemple un salarié déjà couvert par la mutuelle obligatoire de son conjoint). La convention collective peut aussi imposer une **prévoyance** (incapacité, invalidité, décès).

## Les documents remis au salarié

- Le **contrat de travail** signé (ou les informations écrites obligatoires).
- Le **règlement intérieur** et les notes de service (sécurité, hygiène).
- La notice d'information sur la mutuelle et la prévoyance.
- Les informations sur la convention collective applicable.
- Les consignes de sécurité propres au poste.

## Les informations collectées

Camille demande au salarié les informations nécessaires à la paie et à l'administration : pièce d'identité, numéro de sécurité sociale, RIB, éventuellement titre de séjour autorisant à travailler, copies des diplômes ou permis requis. Elle ne demande rien de plus que ce qui est utile.

## Le dossier du salarié

Les documents sont classés dans le **dossier du salarié**, protégé et accessible aux seules personnes habilitées. Certains documents doivent être conservés plusieurs années après le départ (bulletins de paie, registre, documents de fin de contrat), selon des durées légales.

## À retenir

- La DPAE se fait auprès de l'URSSAF avant la prise de poste ; son absence relève du travail dissimulé.
- Registre unique du personnel, suivi médical, mutuelle obligatoire et prévoyance éventuelle.
- On remet au salarié le contrat, le règlement intérieur, les notices et les consignes de sécurité.
- On ne collecte que les informations nécessaires et on protège le dossier du salarié.

## Exercices

### Exercice 1 — Check-list d'embauche

Mehdi, chauffeur-livreur, commence lundi en CDI. Listez dans l'ordre les formalités que Camille doit accomplir.

```solution-text
1. Avant lundi : effectuer la DPAE auprès de l'URSSAF ; vérifier le permis et, le cas échéant,
   l'autorisation de travail ; préparer le contrat de travail.
2. Le jour de l'arrivée : faire signer le contrat, remettre le règlement intérieur, les consignes de
   sécurité et la notice de la mutuelle ; recueillir les informations nécessaires à la paie.
3. Inscrire Mehdi au registre unique du personnel.
4. Organiser la visite d'information et de prévention auprès du service de santé au travail dans les
   délais prévus.
5. Classer les documents dans son dossier protégé.
```
"""

M2_L3 = r"""
## Réussir l'intégration

L'**intégration** (ou onboarding) est la période pendant laquelle le nouveau salarié découvre son poste, son équipe et l'entreprise. Une intégration négligée est une cause fréquente de départs pendant la période d'essai. Chez Fraîcheur Express, plusieurs préparateurs quittaient l'entreprise dans les premières semaines : Camille a construit un parcours d'intégration.

## Avant l'arrivée

- Envoyer un message de bienvenue avec les informations pratiques : horaires, adresse, accès, tenue, personne à demander.
- Préparer le poste : équipements de protection (vêtements isothermes, chaussures de sécurité, gants), badge, accès informatiques, casier.
- Prévenir l'équipe de l'arrivée.
- Désigner un **tuteur** ou un parrain.

## Le premier jour

```text
5 h 00  Accueil par le responsable d'entrepôt et le tuteur
5 h 15  Visite de l'entrepôt : zones, circuits, issues de secours
5 h 45  Formation sécurité : froid, port de charges, chariots, gestes et postures
6 h 30  Présentation à l'équipe
7 h 00  Préparation de commandes en binôme avec le tuteur
11 h 30 Point de fin de journée avec le responsable
```

La **formation à la sécurité** est une obligation de l'employeur, adaptée aux risques du poste.

## Les premières semaines

- **Progression** : commandes simples, puis plus complexes, puis autonomie.
- **Points réguliers** : à la fin de la première semaine, puis du premier mois, avec le manager.
- Un **livret d'accueil** : présentation de l'entreprise, organigramme, règles, contacts utiles, avantages (mutuelle, CSE).

## La période d'essai

La **période d'essai** permet à l'employeur d'évaluer les compétences du salarié, et au salarié de vérifier que le poste lui convient. Elle doit être **prévue dans le contrat** (ou la lettre d'engagement) pour exister. Chacun peut y mettre fin, en respectant un **délai de prévenance** qui dépend de la durée de présence. L'employeur ne peut pas y mettre fin pour un motif sans rapport avec les compétences professionnelles (un motif discriminatoire, par exemple).

Le bilan de fin de période d'essai, mené par le manager, est l'occasion de confirmer l'embauche et de fixer les premiers objectifs.

## Mesurer l'intégration

Camille suit quelques indicateurs : taux de départ pendant la période d'essai, retours des nouveaux arrivants (court questionnaire après un mois), délai pour atteindre l'autonomie. Depuis la mise en place du parcours, les départs précoces ont nettement diminué.

## À retenir

- L'intégration commence avant l'arrivée : message de bienvenue, poste et équipements prêts, tuteur.
- Le premier jour inclut accueil, visite, formation sécurité obligatoire et travail en binôme.
- Progression, points réguliers et livret d'accueil accompagnent les premières semaines.
- La période d'essai doit être prévue au contrat ; sa rupture respecte un délai de prévenance.

## Exercices

### Exercice 1 — Livret d'accueil

Listez six rubriques du livret d'accueil de Fraîcheur Express.

```solution-text
1. Présentation de l'entreprise : histoire, activité, clients, valeurs.
2. Organigramme et contacts utiles (RH, responsable, CSE, sauveteurs secouristes).
3. Horaires, pointage, pauses et procédure en cas d'absence ou de retard.
4. Règles de sécurité et d'hygiène (froid, port de charges, chaîne du froid), équipements de protection.
5. Rémunération et avantages : date de paie, mutuelle, prévoyance, activités du CSE.
6. Règlement intérieur et consignes en cas d'accident ou d'incendie.
```
"""

M3_L1 = r"""
## La durée du travail

En France, la **durée légale** du travail est fixée à **35 heures par semaine** pour un salarié à temps plein. Ce n'est pas un maximum : c'est le seuil au-delà duquel les heures sont des **heures supplémentaires**.

## Les durées maximales et les repos

Le Code du travail fixe notamment, sauf dérogations prévues par la loi ou un accord :

| Règle | Limite générale |
|---|---|
| Durée quotidienne maximale | 10 heures |
| Durée hebdomadaire maximale | 48 heures sur une semaine, 44 heures en moyenne sur 12 semaines |
| Repos quotidien minimal | 11 heures consécutives |
| Repos hebdomadaire minimal | 24 heures, plus les 11 heures de repos quotidien (35 heures consécutives) |
| Pause | 20 minutes dès 6 heures de travail |

Des règles spécifiques s'appliquent à certains secteurs (comme le transport routier, avec des temps de conduite et de repos propres aux conducteurs), aux jeunes travailleurs de moins de 18 ans et au travail de nuit.

## Les heures supplémentaires

Les heures effectuées au-delà de 35 heures par semaine, à la demande ou avec l'accord de l'employeur, sont des heures supplémentaires. Elles donnent lieu à une **majoration** de salaire (en l'absence d'accord : 25 % pour les huit premières heures, 50 % au-delà) ou, si un accord le prévoit, à un **repos compensateur de remplacement**. Un accord peut fixer un taux différent, sans descendre sous 10 %.

Un **contingent annuel** d'heures supplémentaires s'applique ; au-delà, une contrepartie obligatoire en repos est due.

```text
Mehdi travaille 41 heures cette semaine, taux horaire brut : 13 €
35 heures normales : 35 x 13 = 455 €
6 heures supplémentaires majorées à 25 % : 6 x 13 x 1,25 = 97,50 €
Salaire brut de la semaine : 552,50 €
```

## L'aménagement du temps de travail

Un accord d'entreprise ou de branche peut organiser la durée du travail sur une période **supérieure à la semaine** (jusqu'à l'année) : les semaines hautes compensent les semaines basses, et les heures supplémentaires se calculent sur la période. Fraîcheur Express utilise ce dispositif pour absorber les variations d'activité saisonnières.

## Le forfait jours

Certains cadres autonomes peuvent être soumis à un **forfait annuel en jours** (dans une limite fixée par la loi), prévu par un accord collectif et une convention individuelle écrite. L'employeur doit alors veiller à la charge de travail et au respect des repos.

## Le décompte du temps de travail

L'employeur doit pouvoir **justifier** des heures effectuées par chaque salarié : pointage, plannings, relevés. Ce décompte est indispensable pour calculer les heures supplémentaires et respecter les durées maximales. Le **temps de travail effectif** est le temps pendant lequel le salarié est à la disposition de l'employeur et se conforme à ses directives.

## À retenir

- La durée légale est de 35 heures par semaine ; au-delà, ce sont des heures supplémentaires.
- Durées maximales, repos quotidien de 11 heures, repos hebdomadaire et pauses s'imposent.
- Les heures supplémentaires sont majorées (25 % puis 50 % à défaut d'accord) ou compensées en repos.
- L'aménagement sur l'année et le forfait jours supposent un accord ; l'employeur décompte les heures.

## Exercices

### Exercice 1 — Calculer des heures supplémentaires

Une préparatrice payée 12,50 € brut de l'heure travaille 46 heures une semaine (sans accord particulier). Calculez son salaire brut de la semaine.

```solution-text
35 heures normales : 35 x 12,50 = 437,50 €.
8 premières heures supplémentaires (de la 36e à la 43e) à 25 % : 8 x 12,50 x 1,25 = 125 €.
3 heures suivantes (44e à 46e) à 50 % : 3 x 12,50 x 1,5 = 56,25 €.
Total : 437,50 + 125 + 56,25 = 618,75 € brut.
Camille vérifie aussi que la durée maximale hebdomadaire de 48 heures est respectée.
```
"""

M3_L2 = r"""
## Les congés payés

Tout salarié acquiert des **congés payés**, quel que soit son contrat (CDI, CDD, temps plein ou partiel). Le principe général : **2,5 jours ouvrables par mois** de travail effectif, soit **30 jours ouvrables** (cinq semaines) pour une année complète.

## La période de référence et la prise des congés

- La **période d'acquisition** court en général du 1er juin de l'année précédente au 31 mai de l'année en cours, sauf accord prévoyant une autre période.
- La **période de prise** inclut obligatoirement la période du 1er mai au 31 octobre. Le salarié doit pouvoir prendre un congé principal d'au moins 12 jours ouvrables continus pendant cette période.
- L'employeur fixe l'**ordre des départs**, en tenant compte de critères comme la situation de famille, l'ancienneté, l'activité chez un autre employeur.

Depuis une évolution législative récente, les salariés acquièrent aussi des congés pendant leurs **arrêts maladie**, selon des règles spécifiques : Camille vérifie les règles en vigueur sur code.travail.gouv.fr.

## Jours ouvrables et jours ouvrés

- Les **jours ouvrables** : tous les jours sauf le jour de repos hebdomadaire (souvent le dimanche) et les jours fériés chômés, soit six jours par semaine.
- Les **jours ouvrés** : les jours habituellement travaillés dans l'entreprise, souvent cinq par semaine.

Cinq semaines de congés correspondent à 30 jours ouvrables ou 25 jours ouvrés.

## L'indemnité de congés payés

Pendant ses congés, le salarié perçoit une **indemnité** calculée selon la méthode la plus favorable entre :

- le **maintien de salaire** (ce qu'il aurait gagné s'il avait travaillé) ;
- la règle du **dixième** (un dixième de la rémunération brute perçue pendant la période de référence).

## Les jours fériés

La France compte onze jours fériés légaux. Seul le **1er mai** est obligatoirement chômé et payé pour tous les salariés (avec des exceptions pour les activités qui ne peuvent pas s'interrompre, où il est alors payé double). Pour les autres jours fériés, la convention collective ou l'usage de l'entreprise détermine s'ils sont chômés.

## Les autres congés

- **Congés pour événements familiaux** : mariage ou PACS, naissance, décès d'un proche, annonce d'un handicap chez un enfant, avec des durées minimales légales souvent améliorées par la convention collective.
- **Congé de maternité, de paternité et d'accueil de l'enfant, d'adoption** : durées légales indemnisées par la Sécurité sociale.
- **Congé parental d'éducation**, **congé de proche aidant**, **congé sabbatique**, **congé pour création d'entreprise** : sous conditions.

## Les absences

En cas d'**arrêt maladie**, le salarié doit prévenir l'employeur et transmettre l'arrêt de travail dans les délais. Il perçoit des **indemnités journalières** de la Sécurité sociale (après un délai de carence), éventuellement complétées par l'employeur (maintien de salaire légal ou conventionnel, sous conditions d'ancienneté). L'employeur effectue une **déclaration** pour permettre le versement des indemnités. Les **accidents du travail** obéissent à des règles particulières : déclaration par l'employeur dans des délais courts, indemnisation plus favorable.

## À retenir

- Les congés payés s'acquièrent à raison de 2,5 jours ouvrables par mois, soit cinq semaines par an.
- La période de prise inclut le 1er mai – 31 octobre ; l'employeur fixe l'ordre des départs.
- L'indemnité de congés suit la méthode la plus favorable : maintien de salaire ou dixième.
- Le 1er mai est chômé ; congés familiaux, maternité, paternité ; arrêts maladie et accidents du travail obéissent à des règles précises.

## Exercices

### Exercice 1 — Calculer des congés acquis

Inès est entrée chez Fraîcheur Express le 1er décembre. Combien de jours ouvrables de congés a-t-elle acquis au 31 mai suivant ? Et en jours ouvrés (semaine de cinq jours) ?

```solution-text
De décembre à mai : 6 mois x 2,5 jours = 15 jours ouvrables.
En jours ouvrés : 15 x 5 / 6 = 12,5 jours ouvrés (souvent arrondis à 13 selon les règles de l'entreprise,
l'arrondi se faisant toujours en faveur du salarié).
```
"""

M3_L3 = r"""
## Santé et sécurité au travail

L'employeur a une **obligation de sécurité** : il doit prendre les mesures nécessaires pour assurer la sécurité et protéger la santé physique et mentale des salariés. Dans une entreprise de logistique du froid, les risques sont nombreux : manutention, chariots élévateurs, froid, circulation des camions, horaires matinaux, risques routiers pour les livreurs.

## Les principes de prévention

La démarche de prévention suit des principes définis par le Code du travail, parmi lesquels :

1. **Éviter** les risques.
2. **Évaluer** les risques qui ne peuvent pas être évités.
3. **Combattre les risques à la source** (un quai de chargement à la bonne hauteur plutôt que du port de charges).
4. **Adapter le travail à l'homme** (postes, équipements, rythmes).
5. Tenir compte de l'évolution de la technique.
6. Remplacer ce qui est dangereux par ce qui l'est moins.
7. **Planifier** la prévention.
8. Privilégier les **protections collectives** sur les protections individuelles.
9. Donner les **instructions** appropriées aux salariés.

## Le document unique d'évaluation des risques

Toute entreprise doit établir un **document unique d'évaluation des risques professionnels** (DUERP), qui recense les risques de chaque unité de travail et les actions de prévention. Il est mis à jour régulièrement (au moins une fois par an dans les entreprises d'au moins onze salariés) et lors de tout changement important.

```text
Unité : préparation des commandes
Risque : troubles musculo-squelettiques liés au port de charges
Évaluation : fréquent, gravité moyenne
Actions : tables élévatrices, limitation du poids des colis, formation gestes et postures,
rotation des tâches
```

## Les équipements de protection

L'employeur fournit gratuitement les **équipements de protection individuelle** (EPI) nécessaires : vêtements isothermes, chaussures de sécurité, gants, gilets haute visibilité. Il veille à leur bon état et à leur utilisation. Le salarié doit les porter, conformément aux instructions et au règlement intérieur.

## Les risques psychosociaux

Les **risques psychosociaux** (stress, épuisement professionnel, harcèlement moral ou sexuel, violences) font partie de l'obligation de sécurité. L'employeur doit les prévenir (charge de travail, organisation, relations) et réagir à tout signalement. Un **référent harcèlement sexuel et agissements sexistes** doit être désigné dans les entreprises d'au moins 250 salariés, et par le CSE dans toutes les entreprises qui en ont un.

## Les acteurs de la prévention

- L'**employeur**, responsable de la sécurité.
- Le **service de prévention et de santé au travail** (médecin du travail, infirmiers, préventeurs).
- Le **CSE**, qui dispose de prérogatives en matière de santé, sécurité et conditions de travail.
- Les **sauveteurs secouristes du travail**.
- L'**inspection du travail**, qui contrôle l'application de la réglementation.

## L'accident du travail

En cas d'accident du travail, le salarié prévient l'employeur, qui doit le **déclarer** à la caisse d'assurance maladie dans un délai court (48 heures, hors dimanches et jours fériés). Camille analyse ensuite chaque accident avec le manager pour éviter qu'il se reproduise.

## À retenir

- L'employeur a une obligation de sécurité pour la santé physique et mentale des salariés.
- La prévention suit des principes : éviter, évaluer, combattre à la source, protections collectives d'abord.
- Le document unique recense les risques et les actions de prévention ; il est mis à jour régulièrement.
- EPI fournis gratuitement, prévention des risques psychosociaux, déclaration des accidents du travail.

## Exercices

### Exercice 1 — Compléter le document unique

Pour l'unité « livraison », identifiez deux risques et proposez deux actions de prévention pour chacun.

```solution-text
Risque routier (accidents de la circulation) : formation à l'écoconduite et à la conduite préventive ;
planification des tournées réaliste qui évite la précipitation et interdit le téléphone au volant.
Risque de manutention (chutes, troubles musculo-squelettiques lors des livraisons) : équipement des
véhicules de hayons élévateurs et de diables ; limitation du poids des colis et formation gestes et
postures.
```
"""

M4_L1 = r"""
## Le bulletin de paie

Le **bulletin de paie** (ou fiche de paie) est remis au salarié à chaque versement de salaire. Il détaille le calcul de la rémunération, des cotisations et du net à payer. L'employeur peut le remettre sous **format électronique**, sauf opposition du salarié. Le salarié doit pouvoir le consulter pendant de nombreuses années ; il est utile pour ses droits (retraite, chômage).

## La structure d'un bulletin

Le bulletin de paie suit une présentation **simplifiée et harmonisée**, organisée en grands blocs :

```text
1. En-tête : employeur (raison sociale, SIRET, code APE), salarié (nom, emploi, classification),
   convention collective, période de paie
2. Rémunération brute : salaire de base, heures supplémentaires, primes, absences
3. Cotisations et contributions sociales, regroupées par risque :
   santé, accidents du travail, retraite, famille, assurance chômage, CSG/CRDS...
4. Net social et net à payer avant impôt
5. Impôt sur le revenu prélevé à la source (taux, montant)
6. Net à payer, date de paiement
7. Informations complémentaires : congés payés acquis et pris, coût total pour l'employeur,
   allègements de cotisations
```

## Le salaire brut

Le **salaire brut** comprend :

- le **salaire de base** (salaire mensuel convenu) ;
- les **heures supplémentaires** majorées ;
- les **primes** (prime d'ancienneté, prime de froid, prime de nuit, selon la convention collective et le contrat) ;
- les **avantages en nature** (véhicule de fonction utilisé à titre privé, logement) ;
- moins les **retenues pour absence** non rémunérée.

## La mensualisation

Pour un salarié à temps plein, le salaire de base est **mensualisé** : il est identique chaque mois, quel que soit le nombre de jours du mois. 35 heures par semaine correspondent à **151,67 heures** par mois (35 x 52 / 12).

```text
Taux horaire brut : 13 € → salaire mensuel de base = 151,67 x 13 = 1 971,71 €
```

## Le SMIC et les minima conventionnels

Le salaire ne peut pas être inférieur au **SMIC** (salaire minimum interprofessionnel de croissance), revalorisé au moins une fois par an, ni aux **minima** prévus par la convention collective pour la classification du salarié. Camille vérifie les montants à jour sur service-public.fr et dans la grille de la convention collective.

## Le net à payer

Le salarié ne perçoit pas son salaire brut. Le passage du brut au net comporte deux étapes :

1. Le **brut** moins les **cotisations salariales** donne le **net à payer avant impôt**.
2. Ce net moins le **prélèvement à la source** de l'impôt sur le revenu donne le **net à payer**, versé sur le compte du salarié.

## Le net social

Le bulletin mentionne aussi un **montant net social**, utilisé notamment pour le calcul de certaines prestations sociales (comme la prime d'activité ou le RSA), afin de simplifier les démarches des salariés.

## À retenir

- Le bulletin de paie, remis à chaque paie, peut être électronique sauf opposition du salarié.
- Il présente l'en-tête, le brut, les cotisations par risque, le net, l'impôt prélevé à la source et les congés.
- Le brut comprend salaire de base, heures supplémentaires, primes, avantages, moins les absences.
- Temps plein mensualisé = 151,67 heures ; le salaire respecte le SMIC et les minima conventionnels.

## Exercices

### Exercice 1 — Calculer un salaire brut

Mehdi a un taux horaire brut de 13 €, à temps plein. Ce mois-ci, il a effectué 8 heures supplémentaires majorées à 25 % et perçoit une prime de froid de 60 €. Calculez son salaire brut.

```solution-text
Salaire de base : 151,67 x 13 = 1 971,71 €.
Heures supplémentaires : 8 x 13 x 1,25 = 130 €.
Prime de froid : 60 €.
Salaire brut = 1 971,71 + 130 + 60 = 2 161,71 €.
```
"""

M4_L2 = r"""
## Les cotisations sociales

Les **cotisations sociales** financent la protection sociale : santé, retraite, famille, chômage, accidents du travail. Elles sont calculées sur le salaire brut, avec une part à la charge du **salarié** (déduite de son brut) et une part à la charge de l'**employeur** (qui s'ajoute au brut).

## Les principales cotisations

| Risque | Ce qu'elle finance | Part salariale | Part patronale |
|---|---|---|---|
| Santé (maladie, maternité) | Remboursements de soins, indemnités | Non (en général) | Oui |
| Accidents du travail | Soins et indemnités des accidents | Non | Oui, taux propre à l'entreprise |
| Retraite de base et complémentaire | Pensions de retraite | Oui | Oui |
| Famille | Allocations familiales | Non | Oui |
| Assurance chômage | Allocations des demandeurs d'emploi | Non (en général) | Oui |
| CSG / CRDS | Financement de la protection sociale et de la dette sociale | Oui | Non |
| Complémentaire santé, prévoyance | Mutuelle et prévoyance collectives | Oui | Oui (au moins 50 % pour la mutuelle) |

Les taux évoluent régulièrement et certains dépendent de **plafonds** (le plafond de la Sécurité sociale) ou de la taille de l'entreprise. Les logiciels de paie appliquent les taux à jour ; Camille ne les calcule pas à la main mais sait les vérifier.

## La CSG et la CRDS

La **CSG** (contribution sociale généralisée) et la **CRDS** (contribution au remboursement de la dette sociale) sont calculées sur une base légèrement différente du brut (98,25 % du salaire dans la plupart des cas). Une partie de la CSG est **déductible** du revenu imposable, l'autre non.

## Les allègements de cotisations

Des **réductions de cotisations patronales** s'appliquent sur les bas salaires, notamment autour du SMIC. Elles diminuent le coût du travail pour l'employeur. Leur mode de calcul a été réformé à plusieurs reprises ; le logiciel de paie les intègre.

## Du brut au net : ordre de grandeur

Pour un salarié non-cadre du secteur privé, les cotisations salariales représentent en général **environ 20 à 25 %** du salaire brut. Le net avant impôt correspond donc à environ **75 à 80 %** du brut.

```text
Salaire brut : 2 000 €
Cotisations salariales (environ 22 %) : -440 €
Net à payer avant impôt : environ 1 560 €
Prélèvement à la source (taux personnalisé 3 %) : -47 €
Net versé : environ 1 513 €
```

## Le coût employeur

Le **coût total** pour l'employeur comprend le salaire brut et les cotisations patronales, diminuées des allègements. Ce montant figure sur le bulletin.

```text
Coût employeur = salaire brut + cotisations patronales - allègements
```

## La déclaration sociale nominative

Chaque mois, l'employeur transmet la **déclaration sociale nominative** (DSN), générée par le logiciel de paie. Elle remplace la plupart des déclarations sociales : elle communique aux organismes (URSSAF, caisses de retraite, assurance maladie, administration fiscale, France Travail) les rémunérations, les cotisations et les événements (arrêts maladie, fins de contrat). L'employeur verse ensuite les cotisations aux échéances.

## À retenir

- Les cotisations financent santé, retraite, famille, chômage et accidents du travail.
- Elles ont une part salariale (déduite du brut) et une part patronale (ajoutée au coût).
- Le net avant impôt représente environ 75 à 80 % du brut pour un non-cadre ; les taux évoluent.
- Coût employeur = brut + cotisations patronales - allègements ; la DSN est transmise chaque mois.

## Exercices

### Exercice 1 — Brut, net et coût

Un salarié a un salaire brut de 2 400 €. En retenant des cotisations salariales de 22 %, des cotisations patronales de 30 % et des allègements de 100 €, estimez son net avant impôt et le coût employeur.

```solution-text
Cotisations salariales : 2 400 x 0,22 = 528 € ; net avant impôt = 2 400 - 528 = 1 872 €.
Cotisations patronales : 2 400 x 0,30 = 720 € ; coût employeur = 2 400 + 720 - 100 = 3 020 €.
Ces taux sont des ordres de grandeur : le logiciel de paie applique les taux réels en vigueur.
```
"""

M4_L3 = r"""
## Préparer et contrôler la paie

La paie est une activité **régulière**, **sensible** et **contrôlée** : une erreur touche directement le salarié et peut entraîner des redressements. Chez Fraîcheur Express, la paie est réalisée avec un logiciel ; Camille prépare les éléments variables et vérifie les bulletins avant leur validation par Sophie.

## Le calendrier de paie

```text
J-10 : collecte des éléments variables (heures supplémentaires, absences, primes, entrées et sorties)
J-7  : saisie dans le logiciel
J-5  : contrôle des bulletins
J-3  : validation par la responsable, ordre de virement
J    : versement des salaires
Puis : transmission de la DSN et paiement des cotisations aux échéances
```

Les salaires doivent être versés au moins **une fois par mois** pour les salariés mensualisés, à date fixe.

## Les éléments variables

Chaque mois, Camille collecte auprès des managers et des outils de pointage :

- les **heures supplémentaires** et les heures de nuit ;
- les **absences** : congés payés, maladie, accidents du travail, absences injustifiées ;
- les **primes** et indemnités du mois ;
- les **entrées et sorties** de salariés ;
- les changements de situation (nouveau taux, changement de poste, temps partiel).

## Les retenues pour absence

Une absence non rémunérée réduit le salaire. Plusieurs méthodes de calcul existent (heures réelles du mois, jours ouvrés, jours ouvrables, jours calendaires) ; la jurisprudence impose une méthode qui ne pénalise pas le salarié de manière disproportionnée. La méthode des **heures réelles** est fréquemment utilisée :

```text
Salaire mensuel : 1 971,71 € ; horaire réel du mois : 161 heures (23 jours x 7 heures)
Absence injustifiée d'un jour (7 heures)
Retenue = 1 971,71 x 7 / 161 ≈ 85,73 €
```

## Les points de contrôle

Avant validation, Camille vérifie systématiquement :

- les **informations du salarié** : nom, poste, classification, date d'entrée ;
- le **salaire de base**, comparé au SMIC et aux minima conventionnels ;
- les **heures supplémentaires** et leur majoration ;
- les **absences** et leur traitement (indemnités journalières, maintien de salaire) ;
- le **taux du prélèvement à la source** transmis par l'administration ;
- les **congés payés** acquis et pris ;
- la cohérence avec le **mois précédent** : un écart important doit avoir une explication.

## Les erreurs fréquentes

- Une prime oubliée ou versée deux fois.
- Une absence non déduite, ou déduite deux fois.
- Un changement de taux horaire non saisi.
- Un salarié sorti qui reçoit encore un salaire.
- Une heure supplémentaire non majorée.

En cas d'erreur, l'employeur régularise sur le bulletin suivant. Le salarié dispose d'un délai pour réclamer un rappel de salaire (trois ans en règle générale).

## La confidentialité

La paie contient des informations très personnelles. Les bulletins sont remis individuellement, les fichiers sont protégés, et seules les personnes habilitées y ont accès. Camille ne communique jamais d'information sur le salaire d'un collègue.

## À retenir

- La paie suit un calendrier : collecte des variables, saisie, contrôle, validation, versement, DSN.
- Les éléments variables (heures, absences, primes, entrées et sorties) sont collectés chaque mois.
- Les retenues pour absence suivent une méthode qui ne pénalise pas excessivement le salarié.
- Contrôles systématiques, régularisation des erreurs et stricte confidentialité.

## Exercices

### Exercice 1 — Contrôler un bulletin

En comparant le bulletin de Léa à celui du mois précédent, Camille constate que son net a augmenté de 400 € sans raison apparente. Quelles vérifications fait-elle ?

```solution-text
Elle vérifie les éléments variables du mois : heures supplémentaires saisies, primes exceptionnelles
(une prime versée deux fois ?), absences non déduites, changement de taux horaire ou de classification,
régularisation d'un mois précédent, taux de prélèvement à la source modifié. Elle compare avec les
relevés de pointage et les informations transmises par le manager. Si c'est une erreur, elle la corrige
avant validation ; sinon, elle note l'explication.
```
"""

M5_L1 = r"""
## La formation et le développement des compétences

La formation permet aux salariés de **s'adapter** à leur poste, de **développer** leurs compétences et d'**évoluer**. L'employeur a une obligation d'**adaptation** des salariés à leur poste de travail et de maintien de leur **capacité à occuper un emploi**.

## Le plan de développement des compétences

Le **plan de développement des compétences** rassemble les actions de formation organisées à l'initiative de l'employeur. Chez Fraîcheur Express, il comprend notamment :

- les formations **obligatoires** liées à la sécurité : conduite de chariots élévateurs (avec autorisation de conduite délivrée par l'employeur, souvent après un CACES), sauveteur secouriste du travail, formations réglementaires des conducteurs routiers ;
- les formations d'**adaptation** : nouveau logiciel de gestion d'entrepôt ;
- les formations de **développement** : management pour les chefs d'équipe.

Les formations obligatoires suivies sur le temps de travail constituent du temps de travail effectif et sont rémunérées.

## Le compte personnel de formation

Chaque salarié dispose d'un **compte personnel de formation** (CPF), alimenté en euros chaque année, qu'il peut utiliser pour suivre une formation **certifiante** de son choix (diplôme, titre professionnel, certification, permis de conduire, bilan de compétences, VAE…). Il gère son compte sur le site **moncompteformation.gouv.fr**. Une participation financière du titulaire peut être demandée selon les règles en vigueur. Si la formation a lieu sur le temps de travail, l'accord de l'employeur est nécessaire.

## L'entretien professionnel

L'**entretien professionnel** est obligatoire. Il est consacré aux **perspectives d'évolution** du salarié (qualifications, emploi, formation) et non à l'évaluation de son travail. Il a lieu à une périodicité fixée par la loi (et pouvant être aménagée par accord), et à la reprise après certaines absences longues (congé maternité, congé parental, arrêt de longue maladie…). Tous les six ans, un **état des lieux récapitulatif** du parcours du salarié est réalisé. Le cadre de cet entretien a fait l'objet de réformes récentes : Camille vérifie le calendrier applicable.

## Les autres dispositifs

- La **validation des acquis de l'expérience** (VAE) : obtenir tout ou partie d'un diplôme grâce à son expérience.
- Le **bilan de compétences** : faire le point sur ses compétences et construire un projet professionnel.
- La **reconversion** ou promotion par alternance (Pro-A) et les **projets de transition professionnelle**, pour changer de métier.

## Les opérateurs

Les **opérateurs de compétences** (OPCO) accompagnent les entreprises, notamment les plus petites, dans leurs besoins de formation et financent certaines actions (alternance, formations dans les entreprises de moins de 50 salariés). Les entreprises versent une contribution à la formation professionnelle.

## Construire le plan

Camille recense les besoins à partir des entretiens professionnels, des obligations réglementaires, des projets de l'entreprise (nouvel entrepôt, nouveaux véhicules) et des demandes des managers. Elle priorise, établit un calendrier et un budget, et consulte le CSE comme le prévoit la loi.

## À retenir

- L'employeur doit adapter les salariés à leur poste et maintenir leur employabilité.
- Le plan de développement des compétences inclut formations obligatoires, d'adaptation et de développement.
- Le CPF finance des formations certifiantes choisies par le salarié.
- L'entretien professionnel, obligatoire, porte sur les perspectives d'évolution ; VAE, bilan de compétences et OPCO complètent le dispositif.

## Exercices

### Exercice 1 — Orienter un salarié

Karim, préparateur depuis quatre ans, souhaite devenir chef d'équipe et, à terme, passer le permis poids lourd. Quels dispositifs Camille peut-elle lui présenter ?

```solution-text
Pour devenir chef d'équipe : une formation au management d'équipe dans le plan de développement des
compétences, à l'initiative de l'employeur, en lien avec un projet d'évolution discuté lors de
l'entretien professionnel.
Pour le permis poids lourd : son CPF, qui peut financer des formations au permis, éventuellement
complété par l'entreprise si ce permis répond à un besoin (chauffeurs) ; ou une formation prise en
charge dans le plan si l'entreprise souhaite le faire évoluer vers un poste de chauffeur.
```
"""

M5_L2 = r"""
## La vie du contrat et le dialogue social

Au fil du temps, la relation de travail évolue : changements de poste, de lieu, d'horaires, discipline. La fonction RH accompagne ces évolutions dans le respect des règles et du dialogue social.

## Modifier le contrat ou les conditions de travail

On distingue :

- la **modification du contrat de travail** (rémunération, qualification, durée du travail, changement important de lieu hors clause de mobilité valable) : elle nécessite l'**accord** du salarié, en principe formalisé par un avenant ;
- le **changement des conditions de travail** (horaires dans la même amplitude, tâches correspondant à la qualification, déménagement dans le même secteur géographique) : il relève du pouvoir de direction de l'employeur.

La frontière entre les deux est parfois délicate : Camille s'appuie sur la jurisprudence et, en cas de doute, sur un conseil juridique.

## Le pouvoir disciplinaire

L'employeur peut sanctionner un **comportement fautif** (non-respect des règles de sécurité, retards répétés, insubordination). Les sanctions possibles figurent dans le **règlement intérieur** : avertissement, blâme, mise à pied disciplinaire, mutation, rétrogradation, licenciement.

La procédure est encadrée :

- l'employeur dispose d'un **délai de deux mois** à partir du jour où il a connaissance des faits pour engager une procédure ;
- pour les sanctions autres qu'un simple avertissement, il convoque le salarié à un **entretien préalable**, où celui-ci peut se faire assister ;
- la sanction est **notifiée par écrit** et motivée, dans les délais légaux ;
- la sanction doit être **proportionnée** à la faute ; les sanctions pécuniaires (amendes) sont interdites.

## Le comité social et économique

Dans les entreprises d'au moins **11 salariés**, des représentants du personnel sont élus au **comité social et économique** (CSE). Ses attributions dépendent de l'effectif :

- de 11 à 49 salariés : présenter les réclamations individuelles et collectives, contribuer à la santé et à la sécurité ;
- à partir de 50 salariés : attributions plus larges, avec la personnalité civile, l'information et la consultation sur la marche de l'entreprise (organisation, formation, conditions de travail…), un budget de fonctionnement et un budget des activités sociales et culturelles.

Fraîcheur Express, avec 45 salariés, a un CSE dont les membres présentent les réclamations des salariés et participent à la prévention des risques. Camille prépare les réunions avec la direction.

## La négociation collective

Les **accords d'entreprise** sont négociés avec les **délégués syndicaux** ou, à défaut, selon des modalités adaptées à la taille de l'entreprise (élus du CSE, salariés mandatés, consultation des salariés dans les plus petites entreprises). Ils portent sur des sujets comme le temps de travail, la rémunération, l'égalité professionnelle, la qualité de vie au travail.

## L'égalité professionnelle

L'employeur doit assurer l'**égalité de rémunération** entre les femmes et les hommes pour un même travail ou un travail de valeur égale. Les entreprises d'au moins 50 salariés calculent et publient chaque année un **index de l'égalité professionnelle**. Les règles européennes de **transparence salariale** renforcent progressivement ces obligations.

## À retenir

- Modifier un élément du contrat exige l'accord du salarié ; changer les conditions de travail relève du pouvoir de direction.
- La sanction disciplinaire suit une procédure : délai de deux mois, entretien préalable, notification écrite, proportionnalité.
- Le CSE existe dès 11 salariés ; ses attributions s'élargissent à partir de 50.
- Les accords d'entreprise se négocient selon la taille de l'entreprise ; l'égalité professionnelle est une obligation.

## Exercices

### Exercice 1 — Modification ou changement ?

Pour chaque situation, indiquez s'il s'agit d'une modification du contrat (accord nécessaire) ou d'un changement des conditions de travail : (a) passer Mehdi de 35 à 28 heures par semaine ; (b) décaler l'horaire d'une équipe de 5 h – 12 h à 5 h 30 – 12 h 30 ; (c) réduire le salaire de base de Léa.

```solution-text
(a) Modification du contrat : la durée du travail est un élément du contrat ; l'accord de Mehdi est
nécessaire, formalisé par un avenant.
(b) En principe un changement des conditions de travail, relevant du pouvoir de direction, si cela reste
dans une amplitude comparable et sans bouleverser la vie personnelle (sous réserve des stipulations du
contrat).
(c) Modification du contrat : la rémunération ne peut pas être réduite sans l'accord de la salariée.
```
"""

M5_L3 = r"""
## La fin du contrat de travail

Le contrat de travail peut prendre fin de plusieurs façons, chacune avec ses règles. La fonction RH doit les connaître pour sécuriser chaque départ.

## Les principaux modes de rupture

| Mode | Initiative | Points clés |
|---|---|---|
| **Démission** | Salarié | Volonté claire et non équivoque ; préavis selon la convention collective |
| **Rupture conventionnelle** | Commune (CDI) | Entretien(s), convention signée, délai de rétractation, homologation par l'administration, indemnité au moins égale à l'indemnité légale de licenciement |
| **Licenciement pour motif personnel** | Employeur | Cause réelle et sérieuse (insuffisance professionnelle, faute), procédure : convocation, entretien préalable, notification motivée |
| **Licenciement pour motif économique** | Employeur | Difficultés économiques, mutations technologiques, réorganisation, cessation d'activité ; obligations de reclassement et procédures spécifiques |
| **Fin de CDD** | Automatique | À l'échéance du terme ; indemnité de fin de contrat sauf exceptions |
| **Départ ou mise à la retraite** | Salarié ou employeur | Conditions d'âge et indemnités propres |

## Le préavis

Sauf faute grave ou lourde, ou dispense, un **préavis** s'applique en cas de démission ou de licenciement. Sa durée dépend de l'ancienneté, de la loi, de la convention collective et du contrat. Si l'employeur dispense le salarié de préavis, il doit lui verser une **indemnité compensatrice**.

## Les indemnités

Selon le mode de rupture, le salarié peut percevoir :

- l'**indemnité légale (ou conventionnelle) de licenciement**, à partir d'une certaine ancienneté, sauf faute grave ou lourde ;
- l'**indemnité compensatrice de congés payés** pour les congés acquis et non pris ;
- l'**indemnité compensatrice de préavis** si le préavis n'est pas effectué à la demande de l'employeur ;
- l'**indemnité de fin de contrat** pour un CDD, sauf exceptions ;
- l'**indemnité spécifique de rupture conventionnelle**.

## Les documents de fin de contrat

À la fin du contrat, l'employeur remet au salarié :

- le **certificat de travail** (dates d'entrée et de sortie, emplois occupés) ;
- l'**attestation destinée à France Travail**, transmise de manière dématérialisée, qui permet l'étude des droits à l'allocation chômage ;
- le **reçu pour solde de tout compte**, qui récapitule les sommes versées.

Il effectue aussi les démarches liées à la **portabilité** de la mutuelle et de la prévoyance : le salarié qui bénéficie de l'assurance chômage peut conserver ces garanties pendant une durée limitée.

## L'entretien de départ

Camille propose un **entretien de départ** aux salariés qui démissionnent : pourquoi partent-ils ? Qu'auraient-ils aimé voir changer ? Ces retours aident à améliorer l'organisation, l'intégration et la fidélisation. Elle suit le **taux de rotation** (turnover) et ses causes.

## Le contentieux

Un salarié qui conteste la rupture de son contrat peut saisir le **conseil de prud'hommes**, dans des délais de prescription fixés par la loi. Une procédure respectée, des motifs réels et des écrits précis sont la meilleure protection de l'employeur. Pour les licenciements, Camille s'appuie systématiquement sur la direction et, si besoin, sur un conseil juridique.

## À retenir

- Démission, rupture conventionnelle, licenciement personnel ou économique, fin de CDD, retraite : chaque mode a ses règles.
- Préavis, indemnités de licenciement, de congés payés et de fin de contrat selon les cas.
- Certificat de travail, attestation France Travail et reçu pour solde de tout compte sont remis au salarié.
- L'entretien de départ aide à fidéliser ; une procédure respectée protège en cas de contentieux.

## Exercices

### Exercice 1 — Les documents de fin de contrat

Le CDD de Yanis se termine vendredi, sans proposition de CDI. Listez ce que Camille doit préparer.

```solution-text
1. Le dernier bulletin de paie, avec l'indemnité de fin de contrat (si aucune exception ne s'applique)
   et l'indemnité compensatrice des congés payés acquis et non pris.
2. Le certificat de travail.
3. L'attestation destinée à France Travail, transmise de façon dématérialisée.
4. Le reçu pour solde de tout compte.
5. L'information sur la portabilité de la mutuelle et de la prévoyance.
6. La mise à jour du registre unique du personnel (date de sortie) et la DSN.
```

## Mini-projet de synthèse

Préparez le **parcours RH complet** d'un nouveau chauffeur-livreur chez Fraîcheur Express : fiche de poste et annonce non discriminatoire, grille d'entretien, choix du contrat, check-list des formalités d'embauche, programme du premier jour, calcul de son salaire brut un mois avec heures supplémentaires, deux risques du document unique pour son poste, et un plan de formation pour sa première année.

```solution-text
Un parcours réussi comprend : une fiche de poste précise et une annonce « H/F » sans critère
discriminatoire ; une grille d'entretien identique pour tous, fondée sur des exemples concrets et une mise
en situation ; un CDI (besoin permanent) avec période d'essai prévue au contrat ; la DPAE avant l'arrivée,
le registre, la visite d'information et de prévention, la mutuelle ; un premier jour avec formation
sécurité ; un calcul de paie correct (151,67 h, majoration des heures supplémentaires) ; les risques routier
et de manutention avec leurs actions ; un plan de formation (conduite préventive, gestes et postures,
sauveteur secouriste).
```
"""

QUIZ_M1 = [
    ("multiple", "Quelles sont des missions de la fonction RH ?", None,
     ["Le recrutement", "La paie", "La santé et la sécurité", "La fixation des prix de vente"], [0, 1, 2],
     "La fonction RH accompagne les salariés du recrutement au départ."),
    ("single", "Quel document complète ou adapte la loi pour un secteur d'activité ?", None,
     ["Le contrat de travail", "La convention collective", "Le bulletin de paie", "La DPAE"], [1],
     "La convention collective de branche s'applique aux entreprises du secteur."),
    ("single", "À partir de quel effectif le règlement intérieur est-il obligatoire ?", None,
     ["11 salariés", "50 salariés", "250 salariés", "1 salarié"], [1],
     "Il fixe notamment les règles d'hygiène, de sécurité et de discipline."),
    ("single", "Que prévoit le RGPD pour les données RH ?", None,
     ["Les collecter toutes", "Ne collecter que les données nécessaires et les protéger", "Les publier", "Les conserver indéfiniment"], [1],
     "Minimisation, sécurité, accès limité et durée de conservation limitée."),
    ("single", "Que faut-il faire avant de publier une annonce ?", None,
     ["Rien", "Définir le besoin et rédiger la fiche de poste", "Choisir le candidat", "Signer le contrat"], [1],
     "On vérifie s'il faut remplacer, faire évoluer le poste ou recruter en interne."),
    ("single", "Laquelle de ces mentions est interdite dans une annonce ?", None,
     ["« H/F »", "« 25-35 ans »", "« Permis B exigé »", "« CDI à Lyon »"], [1],
     "L'âge est un critère discriminatoire."),
    ("single", "Pourquoi distinguer compétences indispensables et souhaitées ?", None,
     ["Pour compliquer", "Pour ne pas exclure inutilement des candidats capables d'apprendre", "Par obligation légale", "Pour payer moins"], [1],
     "Trop de critères non nécessaires réduisent le vivier de candidats."),
    ("single", "Quelle est la règle pour les questions en entretien ?", None,
     ["Toutes sont permises", "Elles doivent avoir un lien direct et nécessaire avec le poste", "Elles portent sur la vie privée", "Elles sont libres"], [1],
     "Les questions sur la famille, la santé, l'origine ou les opinions sont interdites."),
    ("single", "Que doit vérifier l'employeur pour un candidat étranger hors Union européenne ?", None,
     ["Sa religion", "Son autorisation de travail auprès de l'administration", "Sa situation familiale", "Rien"], [1],
     "Cette vérification est obligatoire avant l'embauche."),
    ("true_false", "Il est recommandé de répondre aussi aux candidats non retenus.", None,
     ["Vrai", "Faux"], [0],
     "Vrai : c'est une marque de respect qui protège l'image de l'employeur."),
]

QUIZ_M2 = [
    ("single", "Quelle est la forme normale du contrat de travail ?", None,
     ["Le CDD", "Le CDI", "L'intérim", "Le stage"], [1],
     "Le CDI est la forme normale et générale de la relation de travail."),
    ("single", "Dans quel cas peut-on recourir au CDD ?", None,
     ["Pour tout poste permanent", "Dans des cas précis, comme le remplacement d'un salarié absent", "Pour éviter le CDI", "Sans motif"], [1],
     "Le CDD ne peut pas pourvoir durablement un emploi permanent."),
    ("single", "Que risque un CDD sans motif valable ?", None,
     ["Rien", "Une requalification en CDI", "Une amende pour le salarié", "Une prolongation automatique"], [1],
     "Le conseil de prud'hommes peut requalifier un CDD irrégulier."),
    ("single", "La période d'essai existe si :", None,
     ["Elle est toujours automatique", "Elle est prévue dans le contrat ou la lettre d'engagement", "Le salarié la demande", "Le CSE l'accepte"], [1],
     "Sans mention écrite, il n'y a pas de période d'essai."),
    ("single", "Quand doit être faite la DPAE ?", None,
     ["Après la première paie", "Avant la prise de poste", "À la fin de la période d'essai", "Jamais"], [1],
     "Son absence est assimilée à du travail dissimulé."),
    ("single", "Quelle part de la mutuelle collective l'employeur doit-il financer au minimum ?", None,
     ["Aucune", "La moitié", "Le quart", "La totalité"], [1],
     "L'employeur finance au moins 50 % de la complémentaire santé collective."),
    ("multiple", "Que remet-on au salarié à son arrivée ?", None,
     ["Le contrat de travail", "Le règlement intérieur", "Les consignes de sécurité", "Les bulletins de ses collègues"], [0, 1, 2],
     "Les informations salariales des collègues sont strictement confidentielles."),
    ("single", "Pourquoi désigner un tuteur à un nouvel arrivant ?", None,
     ["Pour le surveiller", "Pour l'accompagner et faciliter son intégration", "Par obligation légale", "Pour remplacer le manager"], [1],
     "Le tuteur transmet un savoir-faire concret et rassure le nouvel arrivant."),
    ("single", "La formation à la sécurité au poste est :", None,
     ["Facultative", "Une obligation de l'employeur", "Réservée aux cadres", "Payante pour le salarié"], [1],
     "Elle est adaptée aux risques du poste."),
    ("single", "L'employeur peut-il rompre la période d'essai pour un motif discriminatoire ?", None,
     ["Oui", "Non, la rupture doit être liée aux compétences professionnelles", "Oui, sans délai", "Seulement le lundi"], [1],
     "La rupture respecte aussi un délai de prévenance."),
]

QUIZ_M3 = [
    ("single", "Quelle est la durée légale du travail en France ?", None,
     ["32 heures", "35 heures par semaine", "39 heures", "48 heures"], [1],
     "Au-delà de 35 heures, les heures sont des heures supplémentaires."),
    ("single", "Quel repos quotidien minimal s'impose en règle générale ?", None,
     ["8 heures", "11 heures consécutives", "6 heures", "24 heures"], [1],
     "Le repos hebdomadaire s'y ajoute, pour 35 heures consécutives au total."),
    ("single", "Sans accord, quelle majoration pour les 8 premières heures supplémentaires ?", None,
     ["10 %", "25 %", "50 %", "100 %"], [1],
     "25 % de la 36e à la 43e heure, puis 50 % au-delà."),
    ("single", "Combien de jours ouvrables de congés payés s'acquièrent par mois ?", None,
     ["1,5", "2,5", "3", "5"], [1],
     "Soit 30 jours ouvrables (cinq semaines) pour une année complète."),
    ("single", "Quel jour férié est obligatoirement chômé pour tous ?", None,
     ["Le 14 juillet", "Le 1er mai", "Le 11 novembre", "Le lundi de Pentecôte"], [1],
     "Le 1er mai est chômé et payé, sauf activités qui ne peuvent s'interrompre."),
    ("single", "Comment est calculée l'indemnité de congés payés ?", None,
     ["Toujours au dixième", "Selon la méthode la plus favorable : maintien de salaire ou dixième", "Au SMIC", "Au choix de l'employeur"], [1],
     "On compare les deux méthodes et on retient la plus avantageuse pour le salarié."),
    ("single", "Que doit faire l'employeur en cas d'accident du travail ?", None,
     ["Rien", "Le déclarer à la caisse d'assurance maladie dans un délai court", "Attendre la fin de l'année", "Sanctionner le salarié"], [1],
     "La déclaration intervient dans les 48 heures, hors dimanches et jours fériés."),
    ("single", "Qu'est-ce que le DUERP ?", None,
     ["Un contrat", "Le document unique d'évaluation des risques professionnels", "Un bulletin de paie", "Une déclaration d'embauche"], [1],
     "Il recense les risques et les actions de prévention, et se met à jour régulièrement."),
    ("multiple", "Quels sont des principes de prévention ?", None,
     ["Éviter les risques", "Combattre les risques à la source", "Privilégier les protections collectives", "Compter uniquement sur les EPI"], [0, 1, 2],
     "Les protections collectives passent avant les protections individuelles."),
    ("true_false", "Les équipements de protection individuelle sont fournis gratuitement par l'employeur.", None,
     ["Vrai", "Faux"], [0],
     "Vrai : l'employeur les fournit, veille à leur état, et le salarié doit les porter."),
]

QUIZ_M4 = [
    ("single", "Combien d'heures mensuelles correspondent à 35 heures par semaine ?", None,
     ["140", "151,67", "160", "175"], [1],
     "35 x 52 / 12 = 151,67 heures, base de la mensualisation."),
    ("single", "Le salaire ne peut pas être inférieur :", None,
     ["Au salaire moyen", "Au SMIC et aux minima conventionnels", "Au salaire du manager", "À 1 000 €"], [1],
     "On vérifie les montants à jour et la grille de la convention collective."),
    ("single", "Comment passe-t-on du brut au net avant impôt ?", None,
     ["En ajoutant les cotisations patronales", "En retirant les cotisations salariales", "En retirant l'impôt", "En divisant par deux"], [1],
     "L'impôt prélevé à la source est ensuite déduit pour obtenir le net versé."),
    ("single", "Pour un non-cadre, le net avant impôt représente environ :", None,
     ["50 % du brut", "75 à 80 % du brut", "95 % du brut", "Plus que le brut"], [1],
     "C'est un ordre de grandeur ; les taux réels dépendent de la situation."),
    ("single", "Que comprend le coût employeur ?", None,
     ["Le net", "Le brut + les cotisations patronales - les allègements", "Le brut uniquement", "Le net + l'impôt"], [1],
     "Ce montant figure sur le bulletin de paie."),
    ("single", "Qu'est-ce que la DSN ?", None,
     ["Un contrat", "La déclaration sociale nominative transmise chaque mois", "Une prime", "Un congé"], [1],
     "Elle communique rémunérations, cotisations et événements aux organismes."),
    ("multiple", "Quels éléments variables Camille collecte-t-elle chaque mois ?", None,
     ["Heures supplémentaires", "Absences", "Primes", "Les préférences alimentaires"], [0, 1, 2],
     "S'y ajoutent les entrées et sorties et les changements de situation."),
    ("single", "Que vérifier si le net d'un salarié augmente fortement sans raison ?", None,
     ["Rien", "Les éléments variables : primes, heures, absences, taux", "Uniquement le nom", "Le logo"], [1],
     "Une erreur doit être corrigée avant validation."),
    ("single", "Comment corriger une erreur de paie ?", None,
     ["L'ignorer", "La régulariser sur le bulletin suivant", "Licencier le salarié", "Supprimer le bulletin"], [1],
     "Le salarié dispose en général de trois ans pour réclamer un rappel de salaire."),
    ("single", "Le bulletin de paie peut-il être électronique ?", None,
     ["Non, jamais", "Oui, sauf opposition du salarié", "Seulement pour les cadres", "Seulement en cas d'accord du CSE"], [1],
     "Le salarié doit pouvoir le consulter pendant de longues années."),
]

QUIZ_M5 = [
    ("single", "Quelle obligation l'employeur a-t-il en matière de formation ?", None,
     ["Aucune", "Adapter les salariés à leur poste et maintenir leur employabilité", "Payer toutes les formations demandées", "Former uniquement les cadres"], [1],
     "Le plan de développement des compétences traduit cette obligation."),
    ("single", "Qu'est-ce que le CPF ?", None,
     ["Un contrat", "Un compte en euros pour suivre des formations certifiantes", "Une prime", "Une cotisation"], [1],
     "Le salarié le gère sur moncompteformation.gouv.fr."),
    ("single", "Sur quoi porte l'entretien professionnel ?", None,
     ["L'évaluation des résultats", "Les perspectives d'évolution professionnelle", "Les sanctions", "Le salaire du manager"], [1],
     "Il est distinct de l'entretien d'évaluation."),
    ("single", "Réduire le salaire d'un salarié nécessite :", None,
     ["Une simple note de service", "Son accord, par avenant", "L'accord du CSE", "Rien"], [1],
     "La rémunération est un élément du contrat de travail."),
    ("single", "Dans quel délai l'employeur doit-il engager une procédure disciplinaire ?", None,
     ["Un an", "Deux mois après la connaissance des faits", "Une semaine", "Il n'y a pas de délai"], [1],
     "Au-delà, la faute ne peut plus être sanctionnée en principe."),
    ("single", "Quelle sanction est interdite ?", None,
     ["L'avertissement", "L'amende retenue sur le salaire", "La mise à pied disciplinaire", "Le blâme"], [1],
     "Les sanctions pécuniaires sont interdites."),
    ("single", "À partir de quel effectif un CSE est-il mis en place ?", None,
     ["5 salariés", "11 salariés", "50 salariés", "300 salariés"], [1],
     "Ses attributions s'élargissent à partir de 50 salariés."),
    ("single", "Quelle procédure suppose une homologation par l'administration ?", None,
     ["La démission", "La rupture conventionnelle", "La fin de CDD", "L'avertissement"], [1],
     "Elle comporte aussi un délai de rétractation."),
    ("multiple", "Quels documents sont remis en fin de contrat ?", None,
     ["Le certificat de travail", "L'attestation destinée à France Travail", "Le reçu pour solde de tout compte", "Le document unique"], [0, 1, 2],
     "Le document unique d'évaluation des risques reste dans l'entreprise."),
    ("single", "À quoi sert l'entretien de départ ?", None,
     ["À retenir le salarié de force", "À comprendre les raisons du départ pour améliorer la fidélisation", "À sanctionner", "À rien"], [1],
     "Ces retours aident à améliorer l'organisation et l'intégration."),
]

MODULES = [
    {"position": 1, "title": "Fonction RH et recrutement", "status": "published",
     "description": "Missions RH, sources du droit, besoin et sélection.",
     "lessons": [
         ("fonction-rh", "La fonction ressources humaines", "Missions, sources du droit, RGPD.", M1_L1, 25),
         ("besoin-annonce", "Définir le besoin et l'annonce", "Fiche de poste, annonce, canaux.", M1_L2, 25),
         ("selection", "Sélectionner sans discriminer", "Entretien, questions interdites, vérifications.", M1_L3, 25),
     ], "quiz": ("Quiz — Fonction RH et recrutement", QUIZ_M1)},
    {"position": 2, "title": "Contrats et intégration", "status": "published",
     "description": "Contrats de travail, formalités d'embauche et intégration.",
     "lessons": [
         ("contrats", "Les contrats de travail", "CDI, CDD, intérim, temps partiel, alternance.", M2_L1, 25),
         ("formalites", "Les formalités d'embauche", "DPAE, registre, suivi médical, mutuelle.", M2_L2, 20),
         ("integration", "Réussir l'intégration", "Accueil, tutorat, période d'essai.", M2_L3, 20),
     ], "quiz": ("Quiz — Contrats et intégration", QUIZ_M2)},
    {"position": 3, "title": "Temps de travail et santé", "status": "published",
     "description": "Durée du travail, congés, absences, santé et sécurité.",
     "lessons": [
         ("duree-travail", "La durée du travail", "35 heures, maximales, heures supplémentaires.", M3_L1, 25),
         ("conges", "Congés et absences", "Congés payés, jours fériés, maladie.", M3_L2, 25),
         ("sante-securite", "Santé et sécurité au travail", "Prévention, document unique, EPI.", M3_L3, 20),
     ], "quiz": ("Quiz — Temps de travail et santé", QUIZ_M3)},
    {"position": 4, "title": "La paie", "status": "published",
     "description": "Bulletin de paie, cotisations et contrôle de la paie.",
     "lessons": [
         ("bulletin", "Lire un bulletin de paie", "Structure, brut, SMIC, net.", M4_L1, 25),
         ("cotisations", "Les cotisations sociales", "Risques, brut au net, coût employeur, DSN.", M4_L2, 25),
         ("controle-paie", "Préparer et contrôler la paie", "Calendrier, variables, contrôles.", M4_L3, 25),
     ], "quiz": ("Quiz — La paie", QUIZ_M4)},
    {"position": 5, "title": "Évolution et fin du contrat", "status": "published",
     "description": "Formation, vie du contrat, dialogue social et fin du contrat.",
     "lessons": [
         ("formation", "Formation et compétences", "Plan, CPF, entretien professionnel.", M5_L1, 20),
         ("vie-contrat", "Vie du contrat et dialogue social", "Modification, discipline, CSE.", M5_L2, 25),
         ("fin-contrat", "La fin du contrat et mini-projet", "Ruptures, indemnités, documents.", M5_L3, 35),
     ], "quiz": ("Quiz — Évolution et fin du contrat", QUIZ_M5)},
]
