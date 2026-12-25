"""Contenu de la formation « Comptabilité pour non-comptables » (SMK Academy).

Fil rouge : Julien dirige « Atelier Bois & Co », une menuiserie de quatre salariés à Rennes (SARL,
exercice du 1er janvier au 31 décembre, assujettie à la TVA). Il veut comprendre ses chiffres pour
mieux piloter. Les taux et seuils évoluent : la formation renvoie vers impots.gouv.fr et
entreprendre.service-public.fr.
`scripts/build_seed.py --content comptabilite --json` produit content/build/comptabilite.json.
"""

COURSE = {
    "slug": "comptabilite",
    "title": "Comptabilité pour non-comptables",
    "subtitle": "Lire et piloter ses chiffres.",
    "description": (
        "Comprenez les chiffres de votre entreprise sans devenir comptable : principes de la comptabilité, "
        "bilan, compte de résultat, TVA, trésorerie, marges, coûts, seuil de rentabilité, budget et "
        "tableau de bord. Vous suivez Julien, dirigeant d'une menuiserie. Chaque leçon propose des "
        "exercices corrigés et chaque module se termine par un quiz noté sur 20."
    ),
    "category": "Business et entrepreneuriat",
    "category_slug": "business-entrepreneuriat",
    "topic": "Comptabilité",
    "cover_label": "Compta",
    "level": "debutant",
    "duration_minutes": 480,
    "objectives": [
        "Comprendre les principes et le vocabulaire de la comptabilité",
        "Lire un bilan et un compte de résultat",
        "Comprendre la TVA et suivre sa trésorerie",
        "Calculer ses marges, ses coûts et son seuil de rentabilité",
        "Construire un budget et un tableau de bord",
    ],
    "prerequisites": ["Savoir faire des calculs simples (pourcentages)"],
    "status": "published",
    "is_premium": True,
    "position": 81,
}

M1_L1 = r"""
## À quoi sert la comptabilité ?

La **comptabilité** enregistre, classe et résume toutes les opérations financières d'une entreprise : ventes, achats, salaires, emprunts, investissements. Elle a trois grandes fonctions :

- **une obligation légale** : les entreprises doivent tenir une comptabilité et produire des comptes annuels ;
- **une base pour les impôts** : le bénéfice imposable et la TVA sont calculés à partir de la comptabilité ;
- **un outil de pilotage** : bien lue, elle aide le dirigeant à prendre de meilleures décisions.

Julien confie sa comptabilité à un expert-comptable, comme beaucoup de petites entreprises. Mais il veut comprendre ce que disent ses comptes pour ne plus découvrir les mauvaises surprises en fin d'année.

## Comptabilité générale et comptabilité de gestion

| | Comptabilité générale | Comptabilité de gestion (analytique) |
|---|---|---|
| Objectif | Donner une image fidèle de l'entreprise | Aider à décider |
| Destinataires | État, banques, associés, administration fiscale | Dirigeant, managers |
| Règles | Plan comptable général, obligatoires | Libres, adaptées à l'entreprise |
| Exemple | Bilan et compte de résultat | Coût de revient d'une cuisine sur mesure |

Cette formation couvre les deux : savoir **lire** les documents de la comptabilité générale, puis **utiliser** les outils de gestion.

## Les acteurs

- Le **dirigeant** collecte les pièces (factures, relevés) et prend les décisions.
- L'**expert-comptable** tient ou révise la comptabilité, établit les comptes annuels et les déclarations fiscales, conseille.
- Le **commissaire aux comptes** certifie les comptes dans les entreprises qui dépassent certains seuils ou qui le choisissent.
- L'**administration fiscale** contrôle les déclarations.
- La **banque** et les **associés** lisent les comptes pour évaluer la santé de l'entreprise.

## L'exercice comptable

La comptabilité est organisée par **exercice**, en général une période de douze mois. Pour Atelier Bois & Co, l'exercice va du 1er janvier au 31 décembre. À la fin de chaque exercice, on établit les **comptes annuels** : bilan, compte de résultat et, selon la taille, une annexe.

## Les pièces justificatives

Chaque écriture comptable repose sur une **pièce justificative** : facture d'achat ou de vente, relevé bancaire, bulletin de paie, contrat d'emprunt. Les pièces doivent être conservées (en général dix ans pour les documents comptables en France). Avec la généralisation progressive de la **facturation électronique** entre entreprises, les factures circulent de plus en plus sous forme dématérialisée.

## À retenir

- La comptabilité est une obligation légale, une base fiscale et un outil de pilotage.
- La comptabilité générale donne une image fidèle ; la comptabilité de gestion aide à décider.
- Le dirigeant, l'expert-comptable, l'administration, la banque et les associés sont les principaux acteurs.
- Les comptes s'établissent par exercice et chaque écriture repose sur une pièce justificative.

## Exercices

### Exercice 1 — Générale ou de gestion ?

Classez chaque besoin de Julien : (a) déposer ses comptes annuels ; (b) savoir si les escaliers sur mesure sont rentables ; (c) calculer l'impôt sur les sociétés ; (d) comparer le coût de deux machines.

```solution-text
(a) Comptabilité générale : les comptes annuels suivent des règles obligatoires.
(b) Comptabilité de gestion : calcul de la rentabilité d'une activité pour décider.
(c) Comptabilité générale : le résultat fiscal part du résultat comptable.
(d) Comptabilité de gestion : comparaison de coûts pour une décision d'investissement.
```
"""

M1_L2 = r"""
## La logique de la partie double

La comptabilité repose sur un principe ancien : la **partie double**. Chaque opération a deux faces : d'où vient l'argent (ou la valeur) et où il va. Chaque écriture touche donc au moins **deux comptes**, l'un au **débit**, l'autre au **crédit**, pour le même montant.

Exemple : Julien achète une scie à 6 000 € et la paie par virement.

```text
Compte « Matériel »   : débit  6 000 €  (l'entreprise possède une machine de plus)
Compte « Banque »     : crédit 6 000 €  (l'argent sort du compte bancaire)
```

Le total des débits est toujours égal au total des crédits : c'est ce qui permet de vérifier la cohérence des comptes.

## Débit et crédit : pas de jugement de valeur

« Débit » et « crédit » ne signifient pas « mauvais » et « bon ». Ce sont simplement les deux colonnes d'un compte. Pour un compte de banque dans la comptabilité de l'entreprise, un débit correspond à une entrée d'argent, un crédit à une sortie (c'est l'inverse de ce qu'affiche le relevé de la banque, qui tient les comptes de son point de vue).

## Le plan comptable

Les comptes sont classés selon le **plan comptable général** (PCG), en classes numérotées :

| Classe | Contenu | Exemple |
|---|---|---|
| 1 | Capitaux (capital, emprunts) | 164 Emprunts bancaires |
| 2 | Immobilisations | 2154 Matériel industriel |
| 3 | Stocks | 31 Matières premières (bois) |
| 4 | Tiers (clients, fournisseurs, État) | 411 Clients, 401 Fournisseurs |
| 5 | Financier | 512 Banque |
| 6 | Charges | 601 Achats de matières, 641 Salaires |
| 7 | Produits | 706 Prestations de services, 701 Ventes |

Les classes 1 à 5 alimentent le **bilan** ; les classes 6 et 7 alimentent le **compte de résultat**.

## Le journal, le grand livre et la balance

- Le **journal** enregistre les écritures dans l'ordre chronologique.
- Le **grand livre** regroupe les écritures par compte.
- La **balance** liste tous les comptes avec leur total débit, total crédit et solde ; elle permet de vérifier l'équilibre avant d'établir les comptes annuels.

Les logiciels comptables produisent automatiquement ces documents à partir des écritures saisies ou importées des relevés bancaires.

## Les grands principes

- **Image fidèle** : les comptes doivent refléter la réalité.
- **Prudence** : on enregistre une perte probable dès qu'elle est connue, mais pas un gain incertain.
- **Indépendance des exercices** : chaque charge et chaque produit sont rattachés à l'exercice auquel ils se rapportent, quelle que soit la date de paiement.
- **Permanence des méthodes** : on garde les mêmes méthodes d'un exercice à l'autre pour pouvoir comparer.

## À retenir

- Partie double : chaque opération touche au moins deux comptes, au débit et au crédit, pour le même montant.
- Débit et crédit sont deux colonnes, sans jugement de valeur.
- Le plan comptable classe les comptes : classes 1 à 5 pour le bilan, 6 et 7 pour le compte de résultat.
- Journal, grand livre et balance ; principes d'image fidèle, prudence, indépendance des exercices, permanence.

## Exercices

### Exercice 1 — Identifier les comptes

Pour chaque opération, indiquez les deux comptes touchés : (a) Julien encaisse par virement le paiement d'un client ; (b) il paie une facture de bois à son fournisseur ; (c) la banque lui accorde un emprunt de 30 000 € versé sur son compte.

```solution-text
(a) Banque (débit, l'argent entre) et Clients (crédit, la créance du client disparaît).
(b) Fournisseurs (débit, la dette disparaît) et Banque (crédit, l'argent sort).
(c) Banque (débit, 30 000 € entrent) et Emprunts (crédit, une dette de 30 000 € apparaît).
```
"""

M1_L3 = r"""
## Les opérations courantes

Toutes les opérations d'une petite entreprise se ramènent à quelques familles. Comprendre comment chacune est traitée permet de lire n'importe quel document comptable.

## Les ventes

Quand Julien facture une cuisine sur mesure à un client, deux événements se produisent souvent à des dates différentes :

1. **La facture** : le chiffre d'affaires est enregistré (produit) et une **créance client** apparaît (le client doit de l'argent).
2. **Le paiement** : la créance disparaît et la banque augmente.

```text
15 mars : facture de 12 000 € HT, soit 14 400 € TTC (TVA à 20 %)
  Clients 14 400 € / Ventes 12 000 € / TVA collectée 2 400 €
15 avril : le client paie
  Banque 14 400 € / Clients 14 400 €
```

Le chiffre d'affaires est compté en mars, même si l'argent arrive en avril : c'est le principe d'**indépendance des exercices**. Le chiffre d'affaires est toujours exprimé **hors taxes**.

## Les achats et les charges

De la même manière, un achat de bois crée une **charge** et une **dette fournisseur**, réglée plus tard. Les charges courantes : achats de matières, sous-traitance, loyer, énergie, assurances, honoraires, salaires et cotisations sociales, impôts et taxes, intérêts d'emprunt.

## Les investissements

Un achat de bien durable (une machine, un véhicule, un logiciel) n'est pas une charge de l'année : c'est une **immobilisation**, inscrite au bilan. Son coût est réparti sur sa durée d'utilisation par l'**amortissement**. Une scie à 6 000 € utilisée 5 ans génère une charge d'amortissement de 1 200 € par an.

Certains petits équipements de faible valeur peuvent être directement passés en charges, selon des seuils fixés par l'administration fiscale.

## Les salaires

Le coût d'un salarié comprend le **salaire brut** et les **cotisations patronales**. Le salarié perçoit son salaire **net**, après déduction des cotisations salariales et du prélèvement à la source. Pour l'entreprise, la charge totale est le salaire brut plus les cotisations patronales : c'est le **coût employeur**.

## Les emprunts

Un emprunt n'est pas un produit : c'est une **dette**. À chaque échéance, on distingue :

- le **capital remboursé**, qui réduit la dette (bilan) ;
- les **intérêts**, qui sont une charge (compte de résultat).

## Les opérations de fin d'exercice

À la clôture, l'expert-comptable réalise des écritures d'**inventaire** : comptage du stock, calcul des amortissements, provisions pour risques (un client qui ne paiera probablement pas), rattachement des charges et produits au bon exercice (une facture d'électricité de décembre reçue en janvier).

## À retenir

- Une vente crée un chiffre d'affaires HT et une créance client, soldée au paiement.
- Un achat crée une charge et une dette fournisseur.
- Un investissement est une immobilisation amortie sur sa durée d'utilisation.
- Le coût d'un salarié inclut les cotisations patronales ; seuls les intérêts d'un emprunt sont des charges.

## Exercices

### Exercice 1 — Charge ou immobilisation ?

Classez chaque dépense : (a) une raboteuse à 9 000 € utilisée plusieurs années ; (b) une facture de bois de 3 500 € ; (c) une échéance d'emprunt de 800 € dont 120 € d'intérêts ; (d) l'assurance annuelle de l'atelier.

```solution-text
(a) Immobilisation, amortie sur sa durée d'utilisation (par exemple 1 800 € par an sur 5 ans).
(b) Charge (achat de matières premières).
(c) 680 € de remboursement de capital (réduction de la dette au bilan) et 120 € de charge d'intérêts.
(d) Charge de l'exercice.
```
"""

M2_L1 = r"""
## Le bilan, une photographie

Le **bilan** est une **photographie** du patrimoine de l'entreprise à une date donnée (la clôture de l'exercice). Il présente :

- à gauche, l'**actif** : ce que l'entreprise possède et ce qu'on lui doit ;
- à droite, le **passif** : comment ces biens sont financés (ressources propres et dettes).

L'actif est toujours égal au passif : tout ce que l'entreprise possède a été financé d'une façon ou d'une autre.

## Le bilan simplifié d'Atelier Bois & Co au 31 décembre

| Actif | € | Passif | € |
|---|---|---|---|
| **Actif immobilisé** | | **Capitaux propres** | |
| Machines et outillage (net) | 48 000 | Capital | 20 000 |
| Véhicule utilitaire (net) | 18 000 | Réserves | 25 000 |
| **Actif circulant** | | Résultat de l'exercice | 15 000 |
| Stock de bois | 22 000 | **Dettes** | |
| Créances clients | 35 000 | Emprunts bancaires | 45 000 |
| Disponibilités (banque) | 12 000 | Dettes fournisseurs | 18 000 |
| | | Dettes fiscales et sociales | 12 000 |
| **Total actif** | **135 000** | **Total passif** | **135 000** |

## L'actif

- L'**actif immobilisé** : les biens durables (machines, véhicules, locaux, logiciels), inscrits pour leur **valeur nette** (valeur d'achat moins les amortissements cumulés).
- L'**actif circulant** : les éléments qui tournent au rythme de l'activité : stocks, créances clients, trésorerie.

## Le passif

- Les **capitaux propres** : les ressources apportées par les associés (capital) et les bénéfices conservés dans l'entreprise (réserves, résultat de l'exercice). Ils appartiennent aux associés.
- Les **dettes** : emprunts bancaires (souvent à long terme), dettes fournisseurs, dettes fiscales (TVA à reverser, impôts) et sociales (cotisations, salaires dus), généralement à court terme.

## Ce que le bilan révèle

En lisant le bilan, Julien et son banquier vérifient :

- la **solidité financière** : les capitaux propres (60 000 €) représentent 44 % du total du bilan, une proportion confortable ;
- l'**endettement** : 45 000 € d'emprunts pour 60 000 € de capitaux propres ;
- la **liquidité** : l'actif circulant (69 000 €) couvre largement les dettes à court terme (30 000 €).

Des capitaux propres négatifs, ou des dettes à court terme supérieures à l'actif circulant, sont des signaux d'alerte.

## À retenir

- Le bilan est une photographie du patrimoine à la date de clôture ; actif = passif.
- L'actif comprend l'actif immobilisé (valeur nette) et l'actif circulant (stocks, créances, trésorerie).
- Le passif comprend les capitaux propres (capital, réserves, résultat) et les dettes.
- Le bilan renseigne sur la solidité, l'endettement et la liquidité.

## Exercices

### Exercice 1 — Classer au bilan

Classez à l'actif ou au passif, en précisant la rubrique : (a) une camionnette ; (b) une facture client non encore payée ; (c) la TVA due à l'État ; (d) le capital apporté par Julien ; (e) les planches de chêne en stock.

```solution-text
(a) Actif immobilisé (véhicule, pour sa valeur nette).
(b) Actif circulant (créances clients).
(c) Passif, dettes fiscales et sociales.
(d) Passif, capitaux propres (capital).
(e) Actif circulant (stocks).
```
"""

M2_L2 = r"""
## Le compte de résultat, un film

Si le bilan est une photographie, le **compte de résultat** est un **film** de l'année : il récapitule tous les **produits** (ce que l'entreprise a gagné) et toutes les **charges** (ce qu'elle a consommé) de l'exercice. La différence est le **résultat** : un **bénéfice** si les produits dépassent les charges, une **perte** dans le cas contraire.

## Les trois parties

Le compte de résultat distingue trois natures d'opérations :

| Partie | Produits | Charges |
|---|---|---|
| **Exploitation** (l'activité courante) | Chiffre d'affaires, subventions d'exploitation | Achats, charges externes, salaires, impôts et taxes, amortissements |
| **Financière** | Intérêts reçus | Intérêts d'emprunt |
| **Exceptionnelle** | Vente d'une ancienne machine | Pénalités, charges inhabituelles |

## Le compte de résultat simplifié d'Atelier Bois & Co

```text
Chiffre d'affaires                                 320 000
Achats de bois et fournitures (variation de stock comprise)  -110 000
Charges externes (loyer, énergie, sous-traitance, assurances) -45 000
Impôts et taxes                                     -5 000
Salaires et cotisations                           -130 000
Dotations aux amortissements                       -10 000
= Résultat d'exploitation                           20 000
Charges financières (intérêts)                      -2 000
= Résultat courant avant impôt                      18 000
Résultat exceptionnel                                1 000
Impôt sur les sociétés                              -4 000
= Résultat net (bénéfice)                           15 000
```

Le résultat net de 15 000 € se retrouve au passif du bilan, dans les capitaux propres : c'est le lien entre les deux documents.

## La variation de stock

Si Julien achète 115 000 € de bois mais que son stock augmente de 5 000 € entre le début et la fin de l'année, il n'a **consommé** que 110 000 € : la différence est restée en stock. Le compte de résultat retient la **consommation**, grâce à la variation de stock.

## Résultat et trésorerie : attention

Un bénéfice ne signifie pas que la trésorerie a augmenté d'autant :

- les **amortissements** sont des charges sans sortie d'argent cette année ;
- le **remboursement du capital** d'un emprunt sort de la trésorerie sans être une charge ;
- les clients peuvent ne pas avoir encore payé leurs factures ;
- un **investissement** consomme de la trésorerie sans être une charge de l'année.

C'est pourquoi on suit aussi la trésorerie (module 3).

## Le bénéfice : que devient-il ?

Les associés décident, lors de l'approbation des comptes, de l'**affectation du résultat** : le conserver dans l'entreprise (réserves) pour financer son développement, ou le distribuer en partie sous forme de **dividendes**. Une partie doit parfois obligatoirement être mise en réserve légale.

## À retenir

- Le compte de résultat est le film de l'année : produits moins charges égale résultat.
- Il distingue exploitation, financier et exceptionnel.
- On retient la consommation (achats corrigés de la variation de stock).
- Un bénéfice n'est pas de la trésorerie ; les associés décident de l'affectation du résultat.

## Exercices

### Exercice 1 — Calculer un résultat

Une entreprise a réalisé 200 000 € de chiffre d'affaires, 70 000 € d'achats consommés, 30 000 € de charges externes, 80 000 € de salaires et cotisations, 6 000 € d'amortissements, 1 500 € d'intérêts d'emprunt. Calculez le résultat d'exploitation et le résultat courant avant impôt.

```solution-text
Résultat d'exploitation = 200 000 - 70 000 - 30 000 - 80 000 - 6 000 = 14 000 €.
Résultat courant avant impôt = 14 000 - 1 500 = 12 500 €.
```
"""

M2_L3 = r"""
## Les soldes intermédiaires de gestion

Le résultat net seul ne dit pas tout. Les **soldes intermédiaires de gestion** (SIG) décomposent le compte de résultat en étapes, pour comprendre **où** l'entreprise crée de la valeur et **où** elle la perd.

## Les principaux soldes

```text
Chiffre d'affaires                              320 000
- Consommation de matières et marchandises     -110 000
= Marge brute (ou marge sur consommation)       210 000
- Charges externes                              -45 000
= Valeur ajoutée                                165 000
- Impôts et taxes                                -5 000
- Salaires et cotisations                      -130 000
= Excédent brut d'exploitation (EBE)             30 000
- Dotations aux amortissements                  -10 000
= Résultat d'exploitation                        20 000
```

## La marge brute

C'est ce qui reste après avoir payé les matières consommées. Pour Atelier Bois & Co : 210 000 €, soit **65,6 %** du chiffre d'affaires. Si la marge brute baisse d'une année sur l'autre, Julien doit vérifier ses prix de vente ou le coût de ses achats de bois.

## La valeur ajoutée

C'est la richesse créée par l'entreprise grâce à son travail et à ses moyens, après déduction de tout ce qu'elle a acheté à l'extérieur. Elle sert à rémunérer les salariés, l'État, les prêteurs et les associés, et à renouveler les équipements.

## L'excédent brut d'exploitation (EBE)

L'**EBE** est un indicateur clé : il mesure la performance de l'activité **avant** les amortissements, les intérêts et l'impôt. Il est proche de la trésorerie générée par l'exploitation. Les banquiers le regardent en priorité pour juger si l'entreprise peut rembourser ses emprunts. Un EBE négatif signifie que l'activité courante consomme de l'argent : c'est un signal d'alerte majeur.

## La capacité d'autofinancement

La **capacité d'autofinancement** (CAF) mesure les ressources que l'entreprise dégage par son activité pour financer ses investissements, rembourser ses emprunts et verser des dividendes. En simplifiant : résultat net + dotations aux amortissements et provisions (charges sans sortie d'argent).

```text
CAF simplifiée = 15 000 + 10 000 = 25 000 €
Remboursement annuel du capital des emprunts : 9 000 €
Reste pour investir ou distribuer : 16 000 €
```

## Les ratios utiles

| Ratio | Calcul | Atelier Bois & Co |
|---|---|---|
| Taux de marge brute | Marge brute / CA | 65,6 % |
| Taux d'EBE | EBE / CA | 9,4 % |
| Rentabilité nette | Résultat net / CA | 4,7 % |
| Poids des salaires | Salaires et cotisations / CA | 40,6 % |

Ces ratios prennent tout leur sens quand on les **compare** : d'une année sur l'autre, ou avec des entreprises du même secteur (les experts-comptables et organisations professionnelles publient des moyennes sectorielles).

## À retenir

- Les SIG décomposent le compte de résultat : marge brute, valeur ajoutée, EBE, résultat d'exploitation.
- La marge brute mesure ce qui reste après les matières ; la valeur ajoutée, la richesse créée.
- L'EBE, avant amortissements, intérêts et impôt, est l'indicateur clé des banquiers.
- La CAF finance investissements et remboursements ; les ratios se comparent dans le temps et au secteur.

## Exercices

### Exercice 1 — Calculer les SIG

Chiffre d'affaires 150 000 €, consommations 45 000 €, charges externes 25 000 €, impôts et taxes 3 000 €, salaires et cotisations 60 000 €, amortissements 7 000 €. Calculez la marge brute, la valeur ajoutée, l'EBE et le résultat d'exploitation, puis le taux d'EBE.

```solution-text
Marge brute = 150 000 - 45 000 = 105 000 €.
Valeur ajoutée = 105 000 - 25 000 = 80 000 €.
EBE = 80 000 - 3 000 - 60 000 = 17 000 €.
Résultat d'exploitation = 17 000 - 7 000 = 10 000 €.
Taux d'EBE = 17 000 / 150 000 ≈ 11,3 %.
```
"""

M3_L1 = r"""
## La TVA, un impôt collecté pour l'État

La **taxe sur la valeur ajoutée** (TVA) est un impôt sur la consommation, payé au final par le **consommateur**. L'entreprise assujettie ne fait que la **collecter** pour le compte de l'État : elle n'est pas une charge pour elle (sauf exceptions).

## Les taux en France

Plusieurs taux existent en France métropolitaine, notamment :

| Taux | Exemples d'application |
|---|---|
| 20 % (taux normal) | La plupart des biens et services, dont les meubles neufs |
| 10 % (taux intermédiaire) | Restauration sur place, certains travaux de rénovation dans les logements de plus de deux ans |
| 5,5 % (taux réduit) | Produits alimentaires de base, certains travaux d'amélioration énergétique |
| 2,1 % (taux particulier) | Certains médicaments, presse |

Les règles d'application sont précises et évoluent : on vérifie sur **impots.gouv.fr**. Pour Atelier Bois & Co, la fabrication de meubles est au taux normal ; certains travaux de pose dans un logement ancien peuvent relever du taux de 10 %, sous conditions.

## Le mécanisme : TVA collectée et TVA déductible

- Sur ses **ventes**, l'entreprise facture la TVA à ses clients : c'est la **TVA collectée**.
- Sur ses **achats**, elle paie la TVA à ses fournisseurs : c'est la **TVA déductible**, qu'elle récupère.
- Elle reverse à l'État la différence : **TVA à payer = TVA collectée - TVA déductible**.

```text
Mars :
Ventes : 25 000 € HT → TVA collectée (20 %) : 5 000 €
Achats de bois et fournitures : 9 000 € HT → TVA déductible : 1 800 €
Achat d'une machine : 4 000 € HT → TVA déductible : 800 €
TVA à reverser : 5 000 - 1 800 - 800 = 2 400 €
```

Si la TVA déductible dépasse la TVA collectée (lors d'un gros investissement), l'entreprise dispose d'un **crédit de TVA**, qu'elle peut reporter ou dont elle peut demander le remboursement.

## HT, TVA, TTC

```text
TTC = HT x (1 + taux)       HT = TTC / (1 + taux)       TVA = HT x taux
Exemple : 14 400 € TTC à 20 % → HT = 14 400 / 1,2 = 12 000 € ; TVA = 2 400 €
```

## Les régimes et les déclarations

Selon son chiffre d'affaires et ses choix, l'entreprise déclare la TVA **mensuellement**, **trimestriellement** ou selon un **régime simplifié** (acomptes et déclaration annuelle). Les petites entreprises peuvent bénéficier de la **franchise en base** : elles ne facturent pas de TVA et ne la récupèrent pas, tant qu'elles restent sous certains seuils, fixés par la loi et régulièrement révisés.

## Le piège de trésorerie

La TVA collectée n'appartient pas à l'entreprise : c'est de l'argent dû à l'État. Un dirigeant qui considère son solde bancaire sans tenir compte de la TVA à reverser risque une mauvaise surprise à l'échéance. Julien met de côté, chaque mois, la TVA qu'il devra reverser.

## À retenir

- La TVA est payée par le consommateur final ; l'entreprise la collecte pour l'État.
- TVA à payer = TVA collectée sur les ventes - TVA déductible sur les achats.
- TTC = HT x (1 + taux) ; HT = TTC / (1 + taux).
- Déclarations mensuelles, trimestrielles ou régime simplifié ; la TVA collectée n'appartient pas à l'entreprise.

## Exercices

### Exercice 1 — Calculer la TVA à payer

Au trimestre, Julien a vendu pour 84 000 € TTC (TVA à 20 %) et acheté pour 30 000 € HT de bois et fournitures (TVA à 20 %). Calculez le chiffre d'affaires HT, la TVA collectée, la TVA déductible et la TVA à reverser.

```solution-text
CA HT = 84 000 / 1,2 = 70 000 € ; TVA collectée = 14 000 €.
TVA déductible = 30 000 x 0,20 = 6 000 €.
TVA à reverser = 14 000 - 6 000 = 8 000 €.
```
"""

M3_L2 = r"""
## La trésorerie, nerf de la guerre

Une entreprise peut être rentable et pourtant manquer d'argent pour payer ses fournisseurs ou ses salaires. Beaucoup d'entreprises en difficulté le sont d'abord par **manque de trésorerie**. Suivre sa trésorerie est donc vital.

## Le besoin en fonds de roulement

L'activité crée des **décalages** entre les décaissements et les encaissements :

- Julien achète le bois et paie ses salariés **avant** de livrer les meubles ;
- ses clients le paient **après** la livraison (souvent à 30 jours) ;
- son stock de bois immobilise de l'argent.

Ce décalage crée un **besoin en fonds de roulement** (BFR) :

```text
BFR = stocks + créances clients - dettes fournisseurs - dettes fiscales et sociales
BFR d'Atelier Bois & Co = 22 000 + 35 000 - 18 000 - 12 000 = 27 000 €
```

Ce montant doit être financé en permanence. Quand l'activité augmente, le BFR augmente aussi : une croissance rapide peut provoquer des tensions de trésorerie.

## Le fonds de roulement

Le **fonds de roulement** (FR) correspond aux ressources stables (capitaux propres et emprunts à long terme) qui restent disponibles après avoir financé les immobilisations :

```text
FR = (capitaux propres + emprunts à long terme) - actif immobilisé
FR = (60 000 + 45 000) - 66 000 = 39 000 €
```

## La relation fondamentale

```text
Trésorerie nette = fonds de roulement - besoin en fonds de roulement
Trésorerie = 39 000 - 27 000 = 12 000 €
```

On retrouve bien les 12 000 € du compte bancaire au bilan. Si le BFR dépasse le fonds de roulement, la trésorerie devient négative : l'entreprise vit à découvert.

## Réduire le BFR

- **Accélérer les encaissements** : demander un acompte à la commande (Julien demande 30 % à la signature d'une cuisine), facturer rapidement, relancer les retards.
- **Négocier les délais fournisseurs**, dans les limites légales des délais de paiement.
- **Réduire les stocks** : acheter le bois au plus près des besoins, sans risquer les ruptures.

## Les délais de paiement

En France, les délais de paiement entre entreprises sont encadrés par la loi (en règle générale, pas plus de 60 jours à compter de la date de la facture, ou 45 jours fin de mois si c'est convenu). En cas de retard, des **pénalités** et une **indemnité forfaitaire** de recouvrement sont dues. Les factures doivent mentionner les conditions de paiement.

## Les indicateurs de délai

```text
Délai moyen de paiement des clients = créances clients / CA TTC x 365
= 35 000 / 384 000 x 365 ≈ 33 jours
```

Si ce délai s'allonge, les clients paient plus tard et la trésorerie se tend.

## À retenir

- Une entreprise rentable peut manquer de trésorerie à cause des décalages de paiement.
- BFR = stocks + créances clients - dettes d'exploitation ; il augmente avec l'activité.
- Trésorerie = fonds de roulement - BFR.
- Acomptes, relances, négociation des délais et maîtrise des stocks réduisent le BFR.

## Exercices

### Exercice 1 — Calculer BFR et trésorerie

Stocks 15 000 €, créances clients 28 000 €, dettes fournisseurs 12 000 €, dettes fiscales et sociales 9 000 €. Capitaux propres 40 000 €, emprunts à long terme 30 000 €, actif immobilisé 55 000 €. Calculez le BFR, le fonds de roulement et la trésorerie.

```solution-text
BFR = 15 000 + 28 000 - 12 000 - 9 000 = 22 000 €.
FR = (40 000 + 30 000) - 55 000 = 15 000 €.
Trésorerie = 15 000 - 22 000 = -7 000 € : l'entreprise est à découvert. Elle doit réduire son BFR
(acomptes, relances, stocks) ou renforcer ses ressources stables.
```
"""

M3_L3 = r"""
## Le plan de trésorerie

Le **plan de trésorerie** prévoit, mois par mois, les **encaissements** et les **décaissements** réels, pour anticiper les périodes tendues. C'est l'outil de pilotage le plus utile au quotidien pour un dirigeant de petite entreprise.

## Construire le plan

On raisonne en **flux d'argent réels**, TTC, à la date où l'argent entre ou sort :

```text
                              Janvier   Février   Mars
Trésorerie de début de mois    12 000     6 500    3 200
Encaissements
  Paiements clients (TTC)      28 000    24 000   36 000
  Acomptes reçus                4 000     6 000    5 000
Décaissements
  Fournisseurs (TTC)          -12 000   -10 000  -14 000
  Salaires nets               -8 500    -8 500   -8 500
  Cotisations sociales         -4 000    -4 000   -4 000
  Loyer et charges             -2 500    -2 500   -2 500
  TVA à reverser               -6 000    -5 800   -4 900
  Échéance d'emprunt (capital et intérêts)  -900   -900  -900
  Achat d'une machine (TTC)        -       -       -7 200
  Autres (assurances, énergie) -3 600    -1 600   -1 800
Trésorerie de fin de mois       6 500     3 200      400
```

## Lire le plan

Le plan montre que la trésorerie de Julien chute à 400 € fin mars à cause de l'achat de la machine. Il peut anticiper :

- **décaler** l'achat de la machine à avril ;
- **financer** la machine par un emprunt ou un crédit-bail plutôt que sur la trésorerie ;
- **relancer** les clients en retard pour avancer des encaissements ;
- négocier une **facilité de caisse** avec sa banque, à l'avance, plutôt qu'en urgence.

## La saisonnalité

Beaucoup d'activités sont **saisonnières**. Atelier Bois & Co a plus de commandes au printemps et à l'automne. Le plan de trésorerie, construit sur douze mois, révèle les mois creux et permet de constituer des réserves.

## Les échéances à ne pas oublier

Certaines sorties d'argent sont **irrégulières** et souvent oubliées :

- les acomptes et le solde d'**impôt sur les sociétés** ;
- la **cotisation foncière des entreprises** ;
- les **primes d'assurance** annuelles ;
- le treizième mois ou les primes des salariés ;
- les congés payés.

## Suivre et ajuster

Le plan de trésorerie se met à jour **chaque mois** (ou chaque semaine en période tendue) : on remplace les prévisions par les montants réels et on réajuste les mois suivants. Un simple tableur suffit ; de nombreux logiciels de gestion se connectent aussi au compte bancaire.

## À retenir

- Le plan de trésorerie prévoit mois par mois les encaissements et décaissements réels, en TTC.
- Il révèle les mois tendus et permet d'agir à l'avance : décaler, financer, relancer, négocier.
- Il intègre la saisonnalité et les échéances irrégulières (impôts, assurances, primes).
- Il se met à jour chaque mois en remplaçant les prévisions par le réel.

## Exercices

### Exercice 1 — Compléter un plan

Trésorerie début avril : 400 €. Encaissements clients : 30 000 €. Décaissements : fournisseurs 11 000 €, salaires 8 500 €, cotisations 4 000 €, loyer 2 500 €, TVA 5 200 €, emprunt 900 €, acompte d'impôt sur les sociétés 1 000 €. Calculez la trésorerie fin avril et commentez.

```solution-text
Total des décaissements : 11 000 + 8 500 + 4 000 + 2 500 + 5 200 + 900 + 1 000 = 33 100 €.
Trésorerie fin avril = 400 + 30 000 - 33 100 = -2 700 €.
La trésorerie devient négative : Julien doit agir dès maintenant (relancer les clients, demander des
acomptes, décaler une dépense non urgente ou négocier une facilité de caisse avec sa banque).
```
"""

M4_L1 = r"""
## Coûts fixes et coûts variables

Pour prendre de bonnes décisions (fixer un prix, accepter une commande, embaucher), il faut comprendre comment les **coûts** réagissent au niveau d'activité.

- Les **coûts variables** évoluent avec l'activité : bois, quincaillerie, vernis, sous-traitance, commissions.
- Les **coûts fixes** restent stables quel que soit le volume, dans une certaine limite : loyer, salaires permanents, assurances, amortissements, abonnements.

Certains coûts sont **semi-variables** : l'électricité a une part fixe (abonnement) et une part variable (consommation des machines).

## La marge sur coûts variables

La **marge sur coûts variables** (MCV) est ce qui reste du chiffre d'affaires après déduction des coûts variables. Elle sert à couvrir les coûts fixes, puis à dégager un bénéfice.

```text
Chiffre d'affaires                    320 000
- Coûts variables                    -128 000   (40 % du CA)
= Marge sur coûts variables           192 000   (60 % du CA)
- Coûts fixes                        -172 000
= Résultat                             20 000
```

Le **taux de marge sur coûts variables** est ici de 60 % : chaque euro de chiffre d'affaires supplémentaire rapporte 0,60 € pour couvrir les coûts fixes.

## Le seuil de rentabilité

Le **seuil de rentabilité** est le chiffre d'affaires pour lequel le résultat est nul : la marge sur coûts variables couvre exactement les coûts fixes.

```text
Seuil de rentabilité = coûts fixes / taux de marge sur coûts variables
                     = 172 000 / 0,60 ≈ 286 700 €
```

En dessous de 286 700 € de chiffre d'affaires, Atelier Bois & Co perd de l'argent ; au-dessus, elle en gagne.

## Le point mort et la marge de sécurité

- Le **point mort** est la date à laquelle le seuil est atteint. Avec un chiffre d'affaires régulier, 286 700 / 320 000 x 12 ≈ 10,75 mois, soit vers le 22 novembre.
- La **marge de sécurité** est l'écart entre le chiffre d'affaires réel et le seuil : 320 000 - 286 700 = 33 300 €, soit environ 10 % du chiffre d'affaires. Le chiffre d'affaires peut baisser de 10 % avant que l'entreprise ne devienne déficitaire.

## Utiliser ces outils pour décider

Un client propose à Julien une commande de 20 000 € de bibliothèques, avec une remise importante. Les coûts variables de cette commande sont de 9 000 €, et l'atelier a de la capacité disponible (pas de coût fixe supplémentaire).

```text
Marge sur coûts variables de la commande = 20 000 - 9 000 = 11 000 €
```

La commande améliore le résultat de 11 000 € : elle est intéressante, à condition de ne pas créer un précédent sur les prix pour les autres clients et de bien disposer de la capacité de production.

## À retenir

- Les coûts variables suivent l'activité ; les coûts fixes restent stables.
- La marge sur coûts variables couvre les coûts fixes puis dégage le bénéfice.
- Seuil de rentabilité = coûts fixes / taux de marge sur coûts variables.
- Point mort, marge de sécurité et raisonnement à la marge aident à décider.

## Exercices

### Exercice 1 — Seuil et marge de sécurité

Une entreprise réalise 500 000 € de chiffre d'affaires, avec des coûts variables de 300 000 € et des coûts fixes de 160 000 €. Calculez le taux de marge sur coûts variables, le seuil de rentabilité, la marge de sécurité et le point mort (activité régulière).

```solution-text
MCV = 500 000 - 300 000 = 200 000 € ; taux = 200 000 / 500 000 = 40 %.
Seuil = 160 000 / 0,40 = 400 000 €.
Marge de sécurité = 500 000 - 400 000 = 100 000 €, soit 20 % du chiffre d'affaires.
Point mort = 400 000 / 500 000 x 12 = 9,6 mois, soit vers le 18 octobre.
```
"""

M4_L2 = r"""
## Calculer un coût de revient

Le **coût de revient** est l'ensemble des coûts nécessaires pour produire un bien ou réaliser une prestation. Le connaître permet de fixer des prix rentables et de savoir quels produits rapportent vraiment.

## Coûts directs et coûts indirects

- Les **coûts directs** peuvent être affectés sans ambiguïté à un produit : le bois et la quincaillerie d'une cuisine, les heures des menuisiers passées dessus.
- Les **coûts indirects** concernent plusieurs produits : loyer de l'atelier, électricité, amortissement des machines, temps administratif de Julien. On les **répartit** entre les produits selon une clé de répartition (heures de main-d'œuvre, heures machine, chiffre d'affaires).

## Le coût horaire de l'atelier

Julien calcule un **coût horaire complet** de ses menuisiers, qui intègre les coûts indirects :

```text
Coûts annuels de l'atelier hors matières : 172 000 € (coûts fixes)
Heures productives facturables : 4 menuisiers x 1 400 heures = 5 600 heures
Coût horaire complet = 172 000 / 5 600 ≈ 30,70 €
```

Les heures productives sont inférieures aux heures payées : congés, formation, déplacements, rangement, temps commercial. Les surestimer conduit à sous-estimer le coût horaire.

## Le coût de revient d'une cuisine

```text
Bois et panneaux                         2 800 €
Quincaillerie, électroménager fourni     1 900 €
Main-d'œuvre : 60 heures x 30,70 €       1 842 €
Livraison et pose (sous-traitance)         400 €
Coût de revient                          6 942 €
Prix de vente HT                         9 500 €
Marge                                    2 558 €  (27 % du prix)
```

## Analyser la rentabilité par produit

Julien compare ses trois familles de produits :

| Famille | CA | Coût de revient | Marge | Taux de marge |
|---|---|---|---|---|
| Cuisines | 160 000 € | 118 000 € | 42 000 € | 26 % |
| Escaliers | 90 000 € | 79 000 € | 11 000 € | 12 % |
| Petits meubles | 70 000 € | 69 000 € | 1 000 € | 1 % |

Les petits meubles rapportent presque rien. Julien peut **augmenter leurs prix**, **réduire leur temps de fabrication** (gabarits, séries), ou les **réserver** à des clients qui commandent aussi une cuisine. Attention : supprimer une activité ne supprime pas forcément ses coûts indirects, qui seraient alors répartis sur les autres produits.

## Fixer un prix

Le prix se fixe en croisant :

- le **coût de revient** (prix plancher) ;
- les **prix de la concurrence** ;
- la **valeur perçue** par le client (une cuisine sur mesure en chêne massif).

## À retenir

- Le coût de revient regroupe coûts directs et coûts indirects répartis.
- Le coût horaire complet se calcule sur les heures réellement productives.
- L'analyse par produit révèle les activités peu rentables.
- Le prix croise coût de revient, concurrence et valeur perçue.

## Exercices

### Exercice 1 — Coût de revient d'un escalier

Un escalier demande 1 100 € de bois, 150 € de fournitures et 35 heures de main-d'œuvre, avec un coût horaire complet de 30,70 €. Calculez le coût de revient, puis le prix HT pour obtenir une marge de 25 % du prix de vente.

```solution-text
Main-d'œuvre : 35 x 30,70 = 1 074,50 €.
Coût de revient = 1 100 + 150 + 1 074,50 = 2 324,50 €.
Prix HT = 2 324,50 / (1 - 0,25) = 2 324,50 / 0,75 ≈ 3 099 €.
```
"""

M4_L3 = r"""
## Marges et taux

Les notions de marge reviennent sans cesse dans la gestion d'une entreprise. Il faut les manier sans confusion.

## Marge, taux de marge et taux de marque

Pour un produit acheté 60 € HT et revendu 100 € HT :

```text
Marge = prix de vente HT - coût d'achat HT = 100 - 60 = 40 €
Taux de marge = marge / coût d'achat = 40 / 60 ≈ 66,7 %
Taux de marque = marge / prix de vente = 40 / 100 = 40 %
```

Le **taux de marque** (rapporté au prix de vente) est souvent plus parlant pour le dirigeant : sur 100 € vendus, il reste 40 € pour couvrir les autres charges. Le **taux de marge** (rapporté au coût) est utile pour calculer un prix à partir d'un coût.

## Le coefficient multiplicateur

Le **coefficient multiplicateur** permet de passer directement du coût d'achat HT au prix de vente HT (ou TTC) :

```text
Prix de vente HT = coût d'achat HT x coefficient
Coefficient pour un taux de marque de 40 % = 1 / (1 - 0,40) ≈ 1,667
Prix TTC = prix HT x 1,2 (TVA 20 %) → coefficient TTC = 1,667 x 1,2 = 2
```

Les commerçants utilisent souvent un coefficient : « je multiplie mon prix d'achat par 2 pour obtenir mon prix TTC ».

## L'effet d'une remise

Une remise réduit le prix, mais pas le coût : elle réduit donc la marge **beaucoup plus** que le prix.

```text
Prix 100 €, coût 60 €, marge 40 €.
Remise de 10 % : prix 90 €, marge 30 € → la marge baisse de 25 %.
Pour garder la même marge totale, il faut vendre 40 / 30 = 1,33 fois plus, soit +33 % de volume.
```

Julien se méfie donc des remises systématiques : une remise de 10 % sur une cuisine à 27 % de taux de marque fait perdre plus d'un tiers de la marge.

## L'effet d'une hausse des coûts

Si le prix du chêne augmente de 15 % et que Julien ne revoit pas ses prix, sa marge diminue d'autant. Il surveille donc l'évolution de ses coûts d'achat et révise ses **devis** (en précisant une durée de validité) et ses tarifs régulièrement.

## Marge et volume

Augmenter le chiffre d'affaires n'augmente le bénéfice que si la marge est positive et que les coûts fixes ne s'envolent pas. Vendre plus à perte, ou au prix d'embauches supplémentaires mal anticipées, détériore le résultat.

## À retenir

- Marge = prix de vente HT - coût d'achat HT.
- Taux de marge = marge / coût ; taux de marque = marge / prix de vente.
- Le coefficient multiplicateur passe du coût au prix de vente.
- Une remise réduit la marge bien plus que le prix ; les hausses de coûts doivent être répercutées.

## Exercices

### Exercice 1 — Calculer marges et remises

Un plan de travail est acheté 200 € HT et revendu 320 € HT. Calculez la marge, le taux de marge et le taux de marque. Puis calculez la marge après une remise de 15 % sur le prix de vente.

```solution-text
Marge = 320 - 200 = 120 € ; taux de marge = 120 / 200 = 60 % ; taux de marque = 120 / 320 = 37,5 %.
Après remise : prix = 320 x 0,85 = 272 € ; marge = 272 - 200 = 72 €.
La marge baisse de 40 % (de 120 € à 72 €) pour une remise de seulement 15 %.
```
"""

M5_L1 = r"""
## Construire un budget

Le **budget** traduit en chiffres les objectifs de l'année à venir : chiffre d'affaires attendu, charges prévues, investissements, résultat visé. Il sert de **référence** pour suivre l'activité et réagir rapidement aux écarts.

## Les étapes

1. **Partir du réel** : les comptes de l'année écoulée, analysés poste par poste.
2. **Fixer les hypothèses** : évolution des ventes (carnet de commandes, tendances), hausses de prix prévues, embauches, évolution du coût du bois, investissements.
3. **Construire le budget des ventes**, base de tout le reste.
4. **Construire les budgets de charges** : achats (proportionnels aux ventes), salaires, charges externes, amortissements.
5. **En déduire le résultat prévisionnel** et le **plan de trésorerie** associé.
6. **Mensualiser** : répartir chaque poste sur les douze mois, en tenant compte de la saisonnalité.

## Le budget 2027 d'Atelier Bois & Co

```text
Hypothèses :
- Chiffre d'affaires : +8 % (hausse de prix de 4 % et +4 % de volume grâce au carnet de commandes)
- Coûts variables : 40 % du CA, comme en 2026
- Embauche d'un apprenti en septembre
- Hausse du loyer de 3 %

                          Réel 2026    Budget 2027
Chiffre d'affaires         320 000       345 600
Coûts variables (40 %)    -128 000      -138 240
Marge sur coûts variables  192 000       207 360
Coûts fixes               -172 000      -180 000
Résultat d'exploitation     20 000        27 360
```

## Les qualités d'un bon budget

- **Réaliste** : fondé sur des hypothèses argumentées, ni trop optimiste ni trop prudent.
- **Complet** : aucun poste oublié (formation, renouvellement de matériel, hausse des cotisations).
- **Mensualisé** : pour pouvoir le comparer au réel chaque mois.
- **Partagé** : les personnes concernées (chef d'atelier, commercial) participent à son élaboration et s'y engagent.

## Le budget d'investissement

À côté du budget d'exploitation, Julien prévoit ses **investissements** : une nouvelle machine à commande numérique de 45 000 €. Il étudie son financement (emprunt, crédit-bail, autofinancement) et son impact sur la trésorerie et les amortissements.

## Évaluer un investissement

Pour décider, Julien estime les **gains** de la machine (heures de main-d'œuvre économisées, nouvelles commandes possibles) et calcule le **délai de récupération** :

```text
Investissement : 45 000 €
Gain net annuel estimé (économies et marge supplémentaire) : 15 000 €
Délai de récupération = 45 000 / 15 000 = 3 ans
```

Un délai court par rapport à la durée de vie de la machine (8 à 10 ans) rend l'investissement intéressant, sous réserve que les hypothèses de gain soient réalistes.

## À retenir

- Le budget traduit les objectifs de l'année en chiffres et sert de référence.
- On part du réel, on fixe des hypothèses, on construit ventes puis charges, résultat et trésorerie.
- Un bon budget est réaliste, complet, mensualisé et partagé.
- Le budget d'investissement s'accompagne d'une étude du financement et du délai de récupération.

## Exercices

### Exercice 1 — Construire un budget simple

Un artisan a réalisé 180 000 € de chiffre d'affaires, avec des coûts variables de 45 % et 85 000 € de coûts fixes. Il prévoit +10 % de chiffre d'affaires et 6 000 € de coûts fixes supplémentaires. Calculez le résultat réel et le résultat budgété.

```solution-text
Réel : MCV = 180 000 x 0,55 = 99 000 € ; résultat = 99 000 - 85 000 = 14 000 €.
Budget : CA = 198 000 € ; MCV = 198 000 x 0,55 = 108 900 € ; coûts fixes = 91 000 € ;
résultat = 108 900 - 91 000 = 17 900 €.
```
"""

M5_L2 = r"""
## Le tableau de bord

Le **tableau de bord** rassemble chaque mois quelques **indicateurs clés** qui permettent au dirigeant de piloter son entreprise sans attendre les comptes annuels. Il doit tenir sur une page et se lire en quelques minutes.

## Choisir ses indicateurs

Un bon indicateur est **utile** (il conduit à une décision), **simple** à calculer, **disponible rapidement** et **fiable**. Cinq à dix indicateurs suffisent. Julien retient :

| Domaine | Indicateur |
|---|---|
| Activité | Chiffre d'affaires du mois et cumulé, carnet de commandes (en semaines de travail) |
| Rentabilité | Taux de marge sur les chantiers terminés |
| Trésorerie | Solde bancaire, prévision à trois mois |
| Clients | Créances en retard de plus de 30 jours |
| Production | Taux d'occupation de l'atelier (heures facturées / heures disponibles) |

## Comparer : réel, budget, année précédente

Un chiffre seul ne dit rien. Le tableau de bord compare le **réel** au **budget** et à la même période de l'année précédente :

```text
Avril 2027               Réel     Budget    Écart    Avril 2026
Chiffre d'affaires      26 500    28 800    -8 %      25 100
Carnet de commandes     9 sem.    8 sem.    +1 sem.   7 sem.
Taux de marge chantiers  24 %      27 %     -3 pts     26 %
Trésorerie fin de mois  14 200    11 000   +3 200     9 800
Créances > 30 jours      6 800     3 000   +3 800     4 100
Taux d'occupation        82 %      88 %     -6 pts     85 %
```

## Analyser les écarts

Julien cherche l'explication de chaque écart significatif :

- **Chiffre d'affaires en baisse de 8 %** et **taux d'occupation en baisse** : un chantier a été reporté par un client ; le carnet de commandes est bon, le chiffre d'affaires devrait se rattraper en mai.
- **Taux de marge en baisse de 3 points** : le prix du chêne a augmenté et deux devis signés en janvier ne l'intégraient pas. Action : réviser le tarif et réduire la durée de validité des devis.
- **Créances en retard en hausse** : un gros client paie avec retard. Action : relance téléphonique puis lettre de rappel avec mention des pénalités.

## Visualiser

Des graphiques simples aident à repérer les tendances : courbe du chiffre d'affaires cumulé comparée au budget, histogramme de la trésorerie mois par mois. Un code couleur (vert, orange, rouge) attire l'attention sur les écarts importants.

## Le rôle de l'expert-comptable

L'expert-comptable peut fournir des **situations intermédiaires** (trimestrielles ou semestrielles) et aider à construire le tableau de bord. De nombreux logiciels de gestion et de comptabilité produisent automatiquement une partie des indicateurs.

## À retenir

- Le tableau de bord rassemble chaque mois cinq à dix indicateurs clés, sur une page.
- Un bon indicateur est utile, simple, rapide et fiable.
- On compare le réel au budget et à l'année précédente, et on analyse chaque écart significatif.
- Chaque écart conduit à une explication et, si nécessaire, à une action.

## Exercices

### Exercice 1 — Analyser un tableau de bord

En juin, le chiffre d'affaires d'une boulangerie est conforme au budget, mais la trésorerie est inférieure de 5 000 € à la prévision et le taux de marge a baissé de 4 points. Proposez une explication et une action pour chaque écart.

```solution-text
Trésorerie : une échéance non prévue (impôt, assurance annuelle) ou un achat de stock plus important.
Action : vérifier les décaissements du mois et mettre à jour le plan de trésorerie.
Taux de marge : hausse du prix de la farine ou du beurre non répercutée, ou pertes (invendus) en
hausse. Action : analyser les coûts matières, revoir les prix et ajuster les quantités produites.
```
"""

M5_L3 = r"""
## Le mini-projet

Vous allez réaliser le **diagnostic financier** d'une petite entreprise et construire son tableau de bord. Utilisez les données ci-dessous (une entreprise de plomberie de trois salariés) ou les comptes d'une entreprise que vous connaissez. Comptez environ deux heures.

## Les données

```text
Compte de résultat (en euros)            N-1        N
Chiffre d'affaires                     240 000   260 000
Achats consommés                       -84 000   -98 000
Charges externes                       -30 000   -32 000
Impôts et taxes                         -4 000    -4 000
Salaires et cotisations               -100 000  -104 000
Amortissements                          -8 000    -9 000
Charges financières                     -2 000    -1 800
Impôt sur les sociétés                  -2 000    -1 900

Bilan au 31 décembre N
Actif immobilisé net 40 000 ; stocks 12 000 ; créances clients 48 000 ; banque 5 000
Capitaux propres 45 000 ; emprunts à long terme 25 000 ; fournisseurs 20 000 ;
dettes fiscales et sociales 15 000
```

## Étape 1 : les soldes intermédiaires de gestion

Calculez, pour les deux années, la marge brute, la valeur ajoutée, l'EBE, le résultat d'exploitation et le résultat net, ainsi que les taux correspondants rapportés au chiffre d'affaires.

## Étape 2 : l'analyse de la rentabilité

Comparez les deux années : le chiffre d'affaires progresse, mais qu'en est-il des marges ? Identifiez la cause principale de l'évolution.

## Étape 3 : l'analyse du bilan

Calculez le fonds de roulement, le BFR et la trésorerie. Calculez le délai moyen de paiement des clients (chiffre d'affaires TTC, TVA à 20 %).

## Étape 4 : les recommandations

Formulez trois recommandations concrètes au dirigeant.

## Étape 5 : le tableau de bord

Proposez un tableau de bord mensuel de six indicateurs pour cette entreprise.

## À retenir

- Un diagnostic financier combine l'analyse de la rentabilité (SIG) et de l'équilibre financier (bilan).
- Les comparaisons dans le temps révèlent les tendances.
- Les recommandations doivent être concrètes et liées aux constats.

## Corrigé indicatif

```solution-text
SIG N-1 : marge brute 156 000 (65 %) ; VA 126 000 ; EBE 22 000 (9,2 %) ; résultat d'exploitation 14 000 ;
résultat net 10 000.
SIG N : marge brute 162 000 (62,3 %) ; VA 130 000 ; EBE 22 000 (8,5 %) ; résultat d'exploitation 13 000 ;
résultat net 9 300.
Analyse : le CA progresse de 8,3 %, mais le taux de marge brute recule de 2,7 points (hausse du coût des
achats non répercutée), si bien que l'EBE stagne et que le résultat net baisse.
Bilan : FR = 70 000 - 40 000 = 30 000 ; BFR = 12 000 + 48 000 - 20 000 - 15 000 = 25 000 ;
trésorerie = 5 000. Délai clients = 48 000 / 312 000 x 365 ≈ 56 jours, élevé.
Recommandations : réviser les prix et les devis pour répercuter le coût des matériaux ; réduire le délai
clients (acomptes, facturation immédiate, relances) ; suivre la marge par chantier.
Tableau de bord : CA mensuel vs budget, taux de marge brute, trésorerie et prévision à 3 mois, créances
de plus de 30 jours, carnet de commandes, taux d'occupation des techniciens.
```

Bravo : vous savez maintenant lire et piloter les chiffres d'une entreprise.
"""

QUIZ_M1 = [
    ("multiple", "Quelles sont les fonctions de la comptabilité ?", None,
     ["Une obligation légale", "Une base pour les impôts", "Un outil de pilotage", "Un outil de recrutement"], [0, 1, 2],
     "Bien lue, la comptabilité aide aussi le dirigeant à prendre de meilleures décisions."),
    ("single", "Quel est l'objectif de la comptabilité de gestion ?", None,
     ["Respecter le plan comptable", "Aider à décider", "Calculer la TVA", "Remplacer l'expert-comptable"], [1],
     "Elle est libre et adaptée à l'entreprise : coûts de revient, rentabilité par activité."),
    ("single", "Qu'est-ce qu'un exercice comptable ?", None,
     ["Un entraînement", "La période, généralement de douze mois, sur laquelle sont établis les comptes", "Une déclaration fiscale", "Un contrôle"], [1],
     "À la fin de chaque exercice, on établit les comptes annuels."),
    ("single", "Selon la partie double, chaque opération touche :", None,
     ["Un seul compte", "Au moins deux comptes, au débit et au crédit, pour le même montant", "Uniquement la banque", "Le capital"], [1],
     "Le total des débits est toujours égal au total des crédits."),
    ("single", "Que signifie « débit » en comptabilité ?", None,
     ["Une perte", "Une des deux colonnes d'un compte, sans jugement de valeur", "Une dette", "Un vol"], [1],
     "Débit et crédit sont simplement deux colonnes."),
    ("single", "Quelles classes du plan comptable alimentent le compte de résultat ?", None,
     ["1 et 2", "6 et 7", "3 et 4", "5 uniquement"], [1],
     "La classe 6 regroupe les charges, la classe 7 les produits ; les classes 1 à 5 forment le bilan."),
    ("single", "Que dit le principe de prudence ?", None,
     ["On enregistre tous les gains espérés", "On enregistre une perte probable dès qu'elle est connue, mais pas un gain incertain",
      "On ne publie rien", "On garde tout en trésorerie"], [1],
     "Ce principe évite de présenter une situation plus favorable que la réalité."),
    ("single", "Le chiffre d'affaires est enregistré :", None,
     ["Au paiement du client", "À la facturation, hors taxes", "Toutes taxes comprises", "En fin d'année seulement"], [1],
     "Principe d'indépendance des exercices : le produit est rattaché à la période de la vente."),
    ("single", "Comment traite-t-on l'achat d'une machine utilisée plusieurs années ?", None,
     ["En charge de l'année", "En immobilisation amortie sur sa durée d'utilisation", "En stock", "En capital"], [1],
     "Son coût est réparti sur les années d'utilisation par l'amortissement."),
    ("true_false", "Le remboursement du capital d'un emprunt est une charge du compte de résultat.", None,
     ["Vrai", "Faux"], [1],
     "Faux : il réduit la dette au bilan ; seuls les intérêts sont des charges."),
]

QUIZ_M2 = [
    ("single", "Le bilan est :", None,
     ["Un film de l'année", "Une photographie du patrimoine à une date donnée", "Un budget", "Une facture"], [1],
     "Il présente l'actif et le passif à la date de clôture."),
    ("single", "Quelle égalité est toujours vraie ?", None,
     ["Actif = passif", "Actif = résultat", "Passif = chiffre d'affaires", "Charges = produits"], [0],
     "Tout ce que l'entreprise possède a été financé par des capitaux propres ou des dettes."),
    ("multiple", "Qu'est-ce qui figure à l'actif circulant ?", None,
     ["Les stocks", "Les créances clients", "La trésorerie", "Le capital"], [0, 1, 2],
     "Le capital figure au passif, dans les capitaux propres."),
    ("single", "Où figure la TVA due à l'État ?", None,
     ["À l'actif", "Au passif, dans les dettes fiscales et sociales", "Dans le chiffre d'affaires", "Dans les stocks"], [1],
     "C'est une dette envers l'État, à reverser à l'échéance."),
    ("single", "Que mesure le compte de résultat ?", None,
     ["Le patrimoine", "Les produits et charges de l'exercice, et le résultat", "La trésorerie uniquement", "Le capital"], [1],
     "C'est le film de l'année ; le résultat rejoint ensuite les capitaux propres du bilan."),
    ("single", "Pourquoi un bénéfice ne correspond-il pas à la trésorerie ?", None,
     ["C'est une erreur", "Amortissements, remboursements d'emprunt, délais clients et investissements créent des écarts",
      "La TVA est incluse", "Le bénéfice est toujours égal à la trésorerie"], [1],
     "Le résultat et la trésorerie suivent des logiques différentes."),
    ("single", "Comment calcule-t-on la marge brute ?", None,
     ["CA - salaires", "CA - consommations de matières et marchandises", "CA - impôts", "Résultat + amortissements"], [1],
     "C'est ce qui reste après avoir payé les matières consommées."),
    ("single", "Pourquoi les banquiers regardent-ils l'EBE ?", None,
     ["Il inclut l'impôt", "Il mesure la performance de l'activité avant amortissements, intérêts et impôt",
      "Il est toujours positif", "Il est obligatoire"], [1],
     "Proche de la trésorerie générée par l'exploitation, il indique la capacité à rembourser."),
    ("single", "Résultat net 15 000 €, amortissements 10 000 € : quelle CAF simplifiée ?", None,
     ["5 000 €", "25 000 €", "15 000 €", "10 000 €"], [1],
     "CAF simplifiée = résultat net + amortissements = 25 000 €."),
    ("single", "Comment donner du sens à un ratio ?", None,
     ["Le regarder isolément", "Le comparer dans le temps et au secteur", "Le cacher", "L'arrondir"], [1],
     "Les moyennes sectorielles et l'évolution annuelle permettent d'interpréter un ratio."),
]

QUIZ_M3 = [
    ("single", "Qui supporte finalement la TVA ?", None,
     ["L'entreprise", "Le consommateur final", "La banque", "Le fournisseur"], [1],
     "L'entreprise assujettie collecte la TVA et la reverse à l'État."),
    ("single", "Comment calcule-t-on la TVA à reverser ?", None,
     ["TVA collectée + TVA déductible", "TVA collectée - TVA déductible", "CA x 20 %", "Achats x 20 %"], [1],
     "On reverse la différence entre la TVA facturée aux clients et celle payée aux fournisseurs."),
    ("single", "Un montant de 14 400 € TTC à 20 % correspond à combien HT ?", None,
     ["11 520 €", "12 000 €", "12 400 €", "17 280 €"], [1],
     "HT = TTC / 1,2 = 12 000 €, soit 2 400 € de TVA."),
    ("single", "Qu'est-ce que le BFR ?", None,
     ["Le bénéfice", "Le besoin de financement créé par les décalages de l'activité", "Un emprunt", "Le capital"], [1],
     "BFR = stocks + créances clients - dettes fournisseurs et dettes fiscales et sociales."),
    ("single", "Que se passe-t-il quand l'activité croît rapidement ?", None,
     ["Le BFR diminue", "Le BFR augmente, ce qui peut tendre la trésorerie", "La trésorerie augmente toujours", "Rien"], [1],
     "Plus de ventes signifie plus de stocks et de créances à financer."),
    ("single", "Quelle relation lie FR, BFR et trésorerie ?", None,
     ["Trésorerie = FR + BFR", "Trésorerie = FR - BFR", "Trésorerie = BFR - FR", "Aucune"], [1],
     "Si le BFR dépasse le fonds de roulement, la trésorerie devient négative."),
    ("multiple", "Comment réduire le BFR ?", None,
     ["Demander des acomptes", "Relancer les retards de paiement", "Réduire les stocks", "Allonger les délais accordés aux clients"], [0, 1, 2],
     "Allonger les délais clients augmenterait au contraire le BFR."),
    ("single", "Dans un plan de trésorerie, on raisonne :", None,
     ["En HT, à la date de facture", "En flux réels TTC, à la date où l'argent entre ou sort", "En résultat", "En amortissements"], [1],
     "Le plan suit l'argent réellement encaissé et décaissé."),
    ("single", "Le plan révèle une trésorerie négative dans trois mois. Que faire ?", None,
     ["Attendre", "Agir dès maintenant : décaler, financer, relancer ou négocier une facilité", "Fermer l'entreprise", "Ignorer"], [1],
     "L'intérêt du plan est justement d'anticiper."),
    ("true_false", "Les primes d'assurance annuelles et l'impôt sur les sociétés sont des échéances à intégrer au plan de trésorerie.", None,
     ["Vrai", "Faux"], [0],
     "Vrai : ces échéances irrégulières sont souvent oubliées et créent des mauvaises surprises."),
]

QUIZ_M4 = [
    ("single", "Lequel est un coût variable pour une menuiserie ?", None,
     ["Le loyer", "Le bois", "L'assurance", "L'amortissement des machines"], [1],
     "Le bois consommé augmente avec le nombre de meubles fabriqués."),
    ("single", "À quoi sert la marge sur coûts variables ?", None,
     ["À payer la TVA", "À couvrir les coûts fixes puis dégager un bénéfice", "À rien", "À rembourser le capital"], [1],
     "Chaque euro de marge couvre d'abord les coûts fixes."),
    ("single", "Coûts fixes 172 000 €, taux de MCV 60 % : quel seuil de rentabilité ?", None,
     ["103 200 €", "Environ 286 700 €", "172 000 €", "430 000 €"], [1],
     "Seuil = 172 000 / 0,60 ≈ 286 700 €."),
    ("single", "Qu'est-ce que la marge de sécurité ?", None,
     ["Le bénéfice", "L'écart entre le CA réel et le seuil de rentabilité", "Un stock de secours", "Une assurance"], [1],
     "Elle indique de combien le CA peut baisser avant une perte."),
    ("single", "Une commande avec de la capacité disponible est intéressante si :", None,
     ["Son prix dépasse le coût complet", "Elle dégage une marge sur coûts variables positive, sans créer de coûts fixes", "Elle est grande", "Le client est connu"], [1],
     "Raisonner à la marge permet de décider, en veillant à l'effet sur les autres prix."),
    ("single", "Pourquoi calculer le coût horaire sur les heures productives ?", None,
     ["Pour le réduire artificiellement", "Parce que congés, formation et temps non facturé ne génèrent pas de chiffre d'affaires",
      "Par obligation légale", "Pour payer moins d'impôts"], [1],
     "Surestimer les heures facturables conduit à sous-estimer le coût horaire."),
    ("single", "Que faut-il savoir avant de supprimer une activité peu rentable ?", None,
     ["Rien", "Que ses coûts indirects ne disparaissent pas forcément", "Qu'elle est obligatoire", "Que la TVA augmente"], [1],
     "Les coûts indirects seraient alors répartis sur les autres produits."),
    ("single", "Produit acheté 60 € et vendu 100 € HT : quel taux de marque ?", None,
     ["66,7 %", "40 %", "60 %", "100 %"], [1],
     "Taux de marque = marge / prix de vente = 40 / 100 = 40 %."),
    ("single", "Une remise de 10 % sur un prix de 100 € (coût 60 €) réduit la marge de :", None,
     ["10 %", "25 %", "40 %", "5 %"], [1],
     "La marge passe de 40 € à 30 €, soit une baisse de 25 %."),
    ("multiple", "Quels éléments croiser pour fixer un prix ?", None,
     ["Le coût de revient", "Les prix de la concurrence", "La valeur perçue par le client", "La couleur du logo"], [0, 1, 2],
     "Le coût donne le plancher ; concurrence et valeur perçue orientent le prix final."),
]

QUIZ_M5 = [
    ("single", "À quoi sert le budget ?", None,
     ["À remplacer la comptabilité", "À traduire les objectifs de l'année en chiffres et servir de référence", "À payer les impôts", "À recruter"], [1],
     "Il permet de suivre l'activité et de réagir vite aux écarts."),
    ("single", "Par quel budget commence-t-on ?", None,
     ["Le budget des salaires", "Le budget des ventes", "Le budget d'investissement", "Le budget de communication"], [1],
     "Les ventes déterminent la plupart des autres postes."),
    ("multiple", "Quelles sont les qualités d'un bon budget ?", None,
     ["Réaliste", "Mensualisé", "Partagé", "Gardé secret par le dirigeant"], [0, 1, 2],
     "Les personnes concernées participent à son élaboration et s'y engagent."),
    ("single", "Investissement de 45 000 € et gain net annuel de 15 000 € : quel délai de récupération ?", None,
     ["1 an", "3 ans", "5 ans", "15 ans"], [1],
     "45 000 / 15 000 = 3 ans, à comparer à la durée de vie de la machine."),
    ("single", "Combien d'indicateurs dans un tableau de bord ?", None,
     ["Une centaine", "Cinq à dix, sur une page", "Un seul", "Aucun"], [1],
     "Le tableau de bord doit se lire en quelques minutes."),
    ("single", "Qu'est-ce qu'un bon indicateur ?", None,
     ["Compliqué", "Utile, simple, rapide et fiable", "Rare", "Calculé une fois par an"], [1],
     "Il doit conduire à une décision."),
    ("single", "À quoi compare-t-on le réel dans un tableau de bord ?", None,
     ["À rien", "Au budget et à la même période de l'année précédente", "Aux concurrents uniquement", "Au capital"], [1],
     "Un chiffre seul ne dit rien : la comparaison révèle les écarts."),
    ("single", "Le taux de marge baisse de 3 points. Quelle analyse ?", None,
     ["L'ignorer", "Rechercher la cause (hausse des coûts, devis anciens) et agir", "Baisser les prix", "Licencier"], [1],
     "Chaque écart significatif conduit à une explication et, si nécessaire, à une action."),
    ("single", "Quel indicateur suit les retards de paiement ?", None,
     ["Le capital", "Les créances clients en retard de plus de 30 jours", "Le taux de TVA", "Les amortissements"], [1],
     "Une hausse des créances en retard appelle des relances."),
    ("single", "Un diagnostic financier combine :", None,
     ["La rentabilité et l'équilibre financier", "Uniquement la TVA", "Uniquement le CA", "Les salaires et les congés"], [0],
     "Les SIG analysent la rentabilité, le bilan l'équilibre financier et la trésorerie."),
]

MODULES = [
    {"position": 1, "title": "Les bases de la comptabilité", "status": "published",
     "description": "Rôle, principes, partie double et opérations courantes.",
     "lessons": [
         ("role", "À quoi sert la comptabilité ?", "Fonctions, acteurs, exercice, pièces.", M1_L1, 30),
         ("partie-double", "La logique de la partie double", "Débit, crédit, plan comptable, principes.", M1_L2, 30),
         ("operations", "Les opérations courantes", "Ventes, achats, investissements, salaires, emprunts.", M1_L3, 35),
     ], "quiz": ("Quiz — Les bases de la comptabilité", QUIZ_M1)},
    {"position": 2, "title": "Lire les comptes annuels", "status": "published",
     "description": "Bilan, compte de résultat et soldes intermédiaires de gestion.",
     "lessons": [
         ("bilan", "Le bilan", "Actif, passif, solidité, liquidité.", M2_L1, 30),
         ("compte-resultat", "Le compte de résultat", "Produits, charges, résultat.", M2_L2, 35),
         ("sig", "Les soldes intermédiaires de gestion", "Marge, valeur ajoutée, EBE, CAF, ratios.", M2_L3, 35),
     ], "quiz": ("Quiz — Lire les comptes annuels", QUIZ_M2)},
    {"position": 3, "title": "TVA et trésorerie", "status": "published",
     "description": "TVA, besoin en fonds de roulement et plan de trésorerie.",
     "lessons": [
         ("tva", "Comprendre la TVA", "Collectée, déductible, régimes.", M3_L1, 30),
         ("bfr", "Trésorerie et BFR", "BFR, fonds de roulement, délais.", M3_L2, 35),
         ("plan-tresorerie", "Le plan de trésorerie", "Construire, lire, anticiper.", M3_L3, 30),
     ], "quiz": ("Quiz — TVA et trésorerie", QUIZ_M3)},
    {"position": 4, "title": "Coûts et marges", "status": "published",
     "description": "Coûts fixes et variables, seuil de rentabilité, coût de revient, marges.",
     "lessons": [
         ("seuil", "Coûts et seuil de rentabilité", "MCV, seuil, point mort, marge de sécurité.", M4_L1, 35),
         ("cout-revient", "Calculer un coût de revient", "Coûts directs, indirects, coût horaire.", M4_L2, 35),
         ("marges", "Marges, coefficients et remises", "Taux de marge, taux de marque, remises.", M4_L3, 30),
     ], "quiz": ("Quiz — Coûts et marges", QUIZ_M4)},
    {"position": 5, "title": "Piloter avec les chiffres", "status": "published",
     "description": "Budget, investissements, tableau de bord et mini-projet.",
     "lessons": [
         ("budget", "Construire un budget", "Hypothèses, budgets, investissements.", M5_L1, 35),
         ("tableau-de-bord", "Le tableau de bord", "Indicateurs, écarts, actions.", M5_L2, 30),
         ("mini-projet", "Mini-projet : diagnostic financier", "Analyser une entreprise.", M5_L3, 50),
     ], "quiz": ("Quiz — Piloter avec les chiffres", QUIZ_M5)},
]
