"""Contenu de la formation « Logistique et supply chain » (SMK Academy).

Fil rouge : Youssef, responsable logistique de « Maison Lumen », PME de Lille qui vend des luminaires
en ligne et à des magasins de décoration. Il gère les achats aux fournisseurs, un entrepôt de 2 000 m²
et les expéditions vers les particuliers et les magasins.
`scripts/build_seed.py --content logistique --json` produit content/build/logistique.json.
"""

COURSE = {
    "slug": "logistique",
    "title": "Logistique et supply chain",
    "subtitle": "Des stocks au client.",
    "description": (
        "Comprenez et pilotez la chaîne logistique : flux et acteurs de la supply chain, prévision de la "
        "demande, approvisionnement, gestion des stocks, organisation de l'entrepôt, préparation des "
        "commandes, transport, livraison du dernier kilomètre, retours et indicateurs de performance. "
        "Vous suivez Youssef, responsable logistique d'une PME de luminaires. Chaque leçon propose des "
        "exercices corrigés et chaque module se termine par un quiz noté sur 20."
    ),
    "category": "Gestion de projet",
    "category_slug": "gestion-de-projet",
    "topic": "Logistique",
    "cover_label": "Supply",
    "level": "debutant",
    "duration_minutes": 360,
    "objectives": [
        "Comprendre les flux et les acteurs d'une supply chain",
        "Prévoir la demande et organiser l'approvisionnement",
        "Gérer un stock : classification, stock de sécurité, point de commande",
        "Organiser un entrepôt et la préparation des commandes",
        "Choisir un mode de transport et piloter la performance logistique",
    ],
    "prerequisites": ["Savoir faire des calculs simples (moyennes, pourcentages)"],
    "status": "published",
    "is_premium": True,
    "position": 87,
}

M1_L1 = r"""
## Qu'est-ce que la supply chain ?

La **supply chain** (chaîne d'approvisionnement) regroupe l'ensemble des **flux** qui permettent de mettre un produit à la disposition du client : depuis les matières premières jusqu'à la livraison, et parfois au-delà (retours, recyclage). La **logistique** est la partie opérationnelle de cette chaîne : approvisionner, stocker, préparer, transporter.

L'objectif résumé souvent par la règle des « 7 bons » : le **bon produit**, en **bonne quantité**, en **bon état**, au **bon endroit**, au **bon moment**, au **bon client**, au **bon coût**.

## Les trois flux

| Flux | Description | Chez Maison Lumen |
|---|---|---|
| **Physique** | Les produits qui circulent | Lampes fabriquées au Portugal et en Asie, stockées à Lille, livrées aux clients |
| **D'information** | Les données qui pilotent | Commandes, prévisions, niveaux de stock, suivi des colis |
| **Financier** | L'argent qui circule | Paiement des fournisseurs, encaissement des clients |

Une supply chain performante synchronise ces trois flux : une information fiable et rapide permet de réduire les stocks et les délais.

## Les acteurs

- Les **fournisseurs** et sous-traitants (fabricants de lampes, d'abat-jour, d'ampoules).
- L'**entreprise** : achats, entrepôt, service client.
- Les **prestataires logistiques** : transporteurs, transitaires pour l'import, éventuellement un logisticien qui gère tout ou partie de l'entrepôt.
- Les **distributeurs** : magasins de décoration, places de marché en ligne.
- Les **clients finaux**.

## Les enjeux

La logistique pèse lourd :

- **sur les coûts** : transport, stockage et préparation représentent une part importante du prix de revient, surtout en e-commerce ;
- **sur la satisfaction client** : un retard, un colis abîmé ou une rupture de stock se traduisent par des avis négatifs et des clients perdus ;
- **sur la trésorerie** : un stock trop important immobilise de l'argent ;
- **sur l'environnement** : le transport et les emballages ont un impact que les clients et la réglementation prennent de plus en plus en compte.

## Les arbitrages permanents

La logistique est faite de compromis : un stock élevé évite les ruptures mais coûte cher ; une livraison express satisfait le client mais coûte plus ; regrouper les expéditions réduit les coûts mais allonge les délais. Le rôle de Youssef est de trouver le bon équilibre selon la stratégie de l'entreprise.

## À retenir

- La supply chain regroupe les flux du fournisseur au client ; la logistique en est la partie opérationnelle.
- Trois flux : physique, d'information et financier, à synchroniser.
- Les acteurs : fournisseurs, entreprise, prestataires logistiques, distributeurs, clients.
- La logistique pèse sur les coûts, la satisfaction, la trésorerie et l'environnement, et impose des arbitrages.

## Exercices

### Exercice 1 — Identifier les flux

Une cliente commande une lampe sur le site de Maison Lumen et paie par carte. Décrivez un exemple de flux physique, d'information et financier.

```solution-text
Flux d'information : la commande est transmise au logiciel de gestion de l'entrepôt, qui crée un ordre de
préparation ; la cliente reçoit un email de confirmation puis un numéro de suivi.
Flux physique : la lampe est prélevée en stock, emballée, remise au transporteur puis livrée chez la
cliente.
Flux financier : le paiement par carte est encaissé par Maison Lumen ; plus tard, l'entreprise paie le
transporteur et son fournisseur.
```
"""

M1_L2 = r"""
## Prévoir la demande

Toute la chaîne logistique dépend d'une question : **combien allons-nous vendre ?** Les prévisions déterminent les commandes aux fournisseurs, le personnel de l'entrepôt, les capacités de transport. Une prévision n'est jamais parfaitement exacte, mais une bonne méthode réduit l'erreur.

## Les sources d'information

- **L'historique des ventes** : la base de la plupart des prévisions.
- **Les tendances** : croissance de l'entreprise, évolution du marché.
- **La saisonnalité** : Maison Lumen vend davantage à l'automne (les jours raccourcissent) et avant Noël.
- **Les événements** : promotions, soldes, Black Friday, lancement d'une nouvelle collection.
- **Les informations des équipes commerciales** : commande importante annoncée par une chaîne de magasins.

## La moyenne mobile

Une méthode simple consiste à calculer la **moyenne des dernières périodes** :

```text
Ventes de la lampe « Orbe » : juin 120, juillet 100, août 110
Prévision de septembre (moyenne mobile sur 3 mois) = (120 + 100 + 110) / 3 = 110
```

Elle lisse les variations, mais réagit lentement aux changements de tendance.

## Les coefficients saisonniers

Pour tenir compte de la saisonnalité, on calcule un **coefficient** pour chaque mois : ventes du mois / moyenne mensuelle de l'année.

```text
Ventes annuelles de l'année passée : 1 800 lampes, soit 150 par mois en moyenne
Novembre de l'année passée : 270 lampes → coefficient = 270 / 150 = 1,8
Prévision de tendance pour novembre prochain : 170 par mois (croissance)
Prévision de novembre = 170 x 1,8 = 306 lampes
```

## Mesurer l'erreur de prévision

On compare chaque mois la prévision au réel :

```text
Prévision 306, réel 280 → erreur = 26, soit 26 / 280 ≈ 9 %
```

Suivre l'erreur permet d'améliorer la méthode et de dimensionner le **stock de sécurité** (module 2). Une erreur qui va toujours dans le même sens (toujours trop optimiste) révèle un biais à corriger.

## La prévision collaborative

Les meilleures prévisions combinent les **calculs** et le **jugement** des équipes : commerciaux, marketing (promotions prévues), achats (contraintes fournisseurs). Chaque mois, Youssef organise une réunion de prévision avec ces services : c'est le principe du **plan industriel et commercial** (ou S&OP), qui aligne ventes, stocks et approvisionnements.

## Les outils

Un **tableur** suffit pour une PME qui démarre. Les **logiciels de gestion** (ERP) et les outils de prévision spécialisés automatisent les calculs, et certains utilisent des modèles statistiques ou d'apprentissage automatique. Quel que soit l'outil, la qualité des données de vente reste essentielle.

## À retenir

- Les prévisions de la demande pilotent toute la chaîne logistique.
- Elles s'appuient sur l'historique, les tendances, la saisonnalité, les événements et les équipes commerciales.
- La moyenne mobile et les coefficients saisonniers sont des méthodes simples et utiles.
- On mesure l'erreur de prévision et on combine calcul et jugement collectif (S&OP).

## Exercices

### Exercice 1 — Prévoir avec la saisonnalité

L'année passée, une applique s'est vendue à 1 200 unités (100 par mois en moyenne), dont 160 en octobre. Youssef prévoit une croissance de 10 %. Calculez le coefficient saisonnier d'octobre et la prévision pour octobre prochain.

```solution-text
Coefficient d'octobre = 160 / 100 = 1,6.
Moyenne mensuelle prévue avec 10 % de croissance = 100 x 1,1 = 110.
Prévision d'octobre = 110 x 1,6 = 176 appliques.
```
"""

M1_L3 = r"""
## Les achats et l'approvisionnement

La fonction **achats** sélectionne les fournisseurs et négocie les conditions ; l'**approvisionnement** passe les commandes au bon moment pour alimenter les stocks. Chez Maison Lumen, Youssef gère les deux, avec l'aide d'une acheteuse.

## Sélectionner les fournisseurs

Les critères de choix ne se limitent pas au prix :

| Critère | Questions |
|---|---|
| Prix et conditions | Prix unitaire, remises sur volume, délais de paiement |
| Qualité | Taux de défauts, certifications, conformité aux normes (marquage CE des luminaires) |
| Délai | Délai de livraison, fiabilité de ce délai |
| Flexibilité | Capacité à suivre une hausse de commandes, quantité minimale de commande |
| Solidité | Santé financière, dépendance |
| Responsabilité | Conditions de travail, impact environnemental, distance |

Le **coût total** compte plus que le prix unitaire : une lampe moins chère achetée en Asie peut revenir plus cher qu'une lampe portugaise une fois ajoutés le transport maritime, les droits de douane, le stock supplémentaire lié au long délai et le risque de retard.

## Le délai d'approvisionnement

Le **délai d'approvisionnement** est le temps entre la décision de commander et la disponibilité du produit en stock :

```text
Fournisseur portugais : préparation de commande 1 semaine + fabrication 2 semaines
+ transport routier 3 jours + réception et contrôle 1 jour ≈ 3,5 semaines
Fournisseur asiatique : fabrication 4 semaines + transport maritime 6 semaines
+ dédouanement et transport final 1 semaine ≈ 11 semaines
```

Plus le délai est long et variable, plus il faut de stock pour éviter les ruptures.

## Le cycle de commande

1. Constater un **besoin** (stock qui atteint le point de commande, prévision).
2. Émettre une **commande** au fournisseur, avec les quantités, prix, délais et conditions.
3. Obtenir l'**accusé de réception** de commande, qui confirme les conditions.
4. **Suivre** la commande (relances, suivi du transport).
5. **Réceptionner** : contrôle des quantités et de la qualité, enregistrement en stock.
6. **Contrôler la facture** par rapprochement avec la commande et le bon de réception, avant paiement.

## La relation fournisseur

Une bonne relation se construit dans la durée : prévisions partagées avec les fournisseurs clés, réunions régulières, évaluation annuelle (qualité, délais, réactivité), plans d'amélioration. Youssef évite de dépendre d'un seul fournisseur pour un produit stratégique : il identifie une **source alternative**.

## Les risques d'approvisionnement

- **Rupture** chez un fournisseur (panne, difficulté financière, pénurie de composants).
- **Retards de transport** (congestion portuaire, intempéries, grèves).
- **Hausse des coûts** (matières premières, fret maritime, change).
- **Problèmes de qualité** sur un lot.

Une cartographie des risques et des solutions de repli (stock de sécurité, second fournisseur) rendent la chaîne plus **résiliente**.

## À retenir

- Les achats sélectionnent et négocient ; l'approvisionnement commande au bon moment.
- On choisit un fournisseur sur le coût total, la qualité, le délai, la flexibilité et la responsabilité.
- Plus le délai d'approvisionnement est long et variable, plus il faut de stock.
- Le cycle de commande va du besoin au contrôle de la facture ; on prévoit des solutions de repli.

## Exercices

### Exercice 1 — Comparer deux fournisseurs

Une lampe coûte 18 € chez un fournisseur asiatique (transport, douane et frais : 5 € par lampe) et 22 € chez un fournisseur portugais (transport : 1,50 €). Comparez les coûts rendus et citez deux autres critères à prendre en compte.

```solution-text
Coût rendu Asie : 18 + 5 = 23 € ; coût rendu Portugal : 22 + 1,50 = 23,50 €.
L'écart n'est que de 0,50 € par lampe. Il faut aussi considérer le délai (11 semaines contre 3,5) qui
impose plus de stock et de trésorerie immobilisée, la fiabilité des délais, les quantités minimales de
commande, la qualité et l'impact environnemental du transport.
```
"""

M2_L1 = r"""
## Pourquoi des stocks ?

Le **stock** permet de répondre à la demande sans attendre la fabrication ou le transport. Il absorbe les écarts entre l'approvisionnement et la consommation. Mais il a un **coût** : il faut l'acheter, le stocker, l'assurer, et il risque de devenir obsolète (une collection démodée).

## Les types de stock

- Le **stock actif** (ou de roulement) : celui qui est consommé entre deux livraisons.
- Le **stock de sécurité** : une réserve pour faire face aux aléas (demande plus forte que prévu, retard du fournisseur).
- Le **stock saisonnier** : constitué à l'avance pour une période de forte demande (avant l'automne).
- Le **stock dormant** : des articles qui ne se vendent plus, à identifier et à écouler.

## Le coût de possession

Le **coût de possession** d'un stock comprend : le coût financier de l'argent immobilisé, le coût de l'entrepôt (loyer, personnel, énergie), l'assurance, les pertes (casse, vol, obsolescence). On l'exprime souvent en pourcentage de la valeur moyenne du stock par an : selon les secteurs, il représente fréquemment **15 à 30 %** de cette valeur.

```text
Valeur moyenne du stock de Maison Lumen : 400 000 €
Taux de possession estimé : 20 % par an
Coût annuel de possession : 80 000 €
```

## La classification ABC

Tous les articles n'ont pas la même importance. La **classification ABC** (fondée sur le principe de Pareto) les range selon leur poids dans la valeur des ventes annuelles :

| Classe | Part des articles | Part de la valeur | Gestion |
|---|---|---|---|
| **A** | Environ 20 % | Environ 80 % | Suivi rapproché, prévisions précises, inventaires fréquents |
| **B** | Environ 30 % | Environ 15 % | Suivi régulier |
| **C** | Environ 50 % | Environ 5 % | Gestion simplifiée, commandes groupées |

Les proportions varient selon les entreprises, mais le principe reste : concentrer l'attention sur les articles A.

```text
Méthode :
1. Calculer pour chaque article la valeur des ventes annuelles (quantité x coût unitaire).
2. Trier les articles par valeur décroissante.
3. Calculer le pourcentage cumulé de la valeur.
4. Classer : A jusqu'à environ 80 %, B jusqu'à environ 95 %, C au-delà.
```

## Les indicateurs de stock

- **La rotation du stock** : coût des ventes annuel / valeur moyenne du stock. Une rotation de 4 signifie que le stock se renouvelle 4 fois par an.
- **La couverture du stock** : le nombre de jours (ou de semaines) de ventes que le stock permet de couvrir. Couverture en jours = stock / consommation moyenne par jour.
- **Le taux de rupture** : la part des commandes ou des articles demandés non disponibles.

```text
Coût des ventes annuel : 1 600 000 € ; stock moyen : 400 000 €
Rotation = 4 ; couverture moyenne = 365 / 4 ≈ 91 jours
```

## À retenir

- Le stock répond à la demande sans attendre, mais coûte : achat, stockage, assurance, obsolescence.
- Stock actif, de sécurité, saisonnier et dormant ; le coût de possession atteint souvent 15 à 30 % par an.
- La classification ABC concentre l'attention sur les articles qui pèsent le plus.
- Rotation, couverture et taux de rupture mesurent la performance du stock.

## Exercices

### Exercice 1 — Rotation et couverture

Une gamme de suspensions a un coût des ventes annuel de 240 000 € et un stock moyen de 80 000 €. Calculez la rotation et la couverture en jours. Que conclure si la moyenne de l'entreprise est une couverture de 60 jours ?

```solution-text
Rotation = 240 000 / 80 000 = 3 ; couverture = 365 / 3 ≈ 122 jours.
La gamme est stockée deux fois plus longtemps que la moyenne : Youssef doit vérifier s'il y a des
articles dormants, réduire les quantités commandées ou lancer une action commerciale pour écouler le
surplus.
```
"""

M2_L2 = r"""
## Quand commander ?

Pour éviter les ruptures sans surstocker, il faut savoir **quand** déclencher une commande. La méthode la plus courante est celle du **point de commande**.

## Le stock de sécurité

Le **stock de sécurité** protège contre deux aléas : une demande plus forte que prévu et un délai de livraison plus long que prévu. Une méthode simple, adaptée aux PME :

```text
Stock de sécurité ≈ (consommation maximale par jour x délai maximal)
                     - (consommation moyenne par jour x délai moyen)

Lampe « Orbe » : consommation moyenne 4 par jour, maximale 6 par jour
Délai moyen 25 jours, délai maximal 30 jours
Stock de sécurité = 6 x 30 - 4 x 25 = 180 - 100 = 80 lampes
```

Des méthodes statistiques plus précises existent (fondées sur l'écart type de la demande et un taux de service visé), intégrées aux logiciels de gestion. Plus le **taux de service** visé est élevé (99 % de disponibilité plutôt que 95 %), plus le stock de sécurité doit être important.

## Le point de commande

Le **point de commande** est le niveau de stock qui déclenche une nouvelle commande :

```text
Point de commande = consommation moyenne pendant le délai + stock de sécurité
                  = 4 x 25 + 80 = 180 lampes
```

Quand le stock de la lampe « Orbe » descend à 180, Youssef passe commande. En moyenne, la livraison arrive quand il reste le stock de sécurité.

## Combien commander ?

La quantité commandée résulte d'un compromis :

- commander **souvent en petites quantités** réduit le stock moyen mais multiplie les coûts de commande et de transport ;
- commander **rarement en grandes quantités** réduit les coûts de commande mais augmente le stock.

La **quantité économique** (formule de Wilson) minimise la somme des deux coûts :

```text
Q* = racine carrée de (2 x D x Cc / Cp)
D = demande annuelle (1 460 lampes) ; Cc = coût d'une commande (60 €)
Cp = coût de possession d'une lampe par an (20 % x 25 € = 5 €)
Q* = racine de (2 x 1 460 x 60 / 5) = racine de 35 040 ≈ 187 lampes
```

En pratique, on ajuste ce résultat aux contraintes : quantités minimales du fournisseur, conditionnement (cartons de 12), remises sur volume, place disponible, saisonnalité.

## Les méthodes de réapprovisionnement

| Méthode | Principe | Adaptée à |
|---|---|---|
| Point de commande | Quantité fixe, date variable | Articles A et B à demande régulière |
| Recomplètement périodique | Date fixe (chaque semaine), quantité variable pour revenir à un niveau cible | Commandes groupées chez un même fournisseur |
| Calcul des besoins (MRP) | Commandes déduites d'un plan de production ou de ventes | Industrie, composants |
| Flux tiré (kanban) | Réapprovisionnement déclenché par la consommation réelle | Flux réguliers, production |

## À retenir

- Le stock de sécurité protège contre les variations de la demande et du délai.
- Point de commande = consommation pendant le délai + stock de sécurité.
- La quantité économique équilibre coûts de commande et de possession, puis s'ajuste aux contraintes réelles.
- Point de commande, recomplètement périodique, MRP et kanban sont les principales méthodes.

## Exercices

### Exercice 1 — Point de commande

Une applique se vend en moyenne 3 par jour (maximum 5). Le délai moyen est de 20 jours (maximum 24). Calculez le stock de sécurité avec la méthode simple, puis le point de commande.

```solution-text
Stock de sécurité = 5 x 24 - 3 x 20 = 120 - 60 = 60 appliques.
Point de commande = 3 x 20 + 60 = 120 appliques.
Quand le stock descend à 120 appliques, Youssef passe commande.
```
"""

M2_L3 = r"""
## L'inventaire et la fiabilité du stock

Un stock géré dans un logiciel ne sert à rien si les chiffres sont faux. Un écart entre le **stock théorique** (dans le système) et le **stock physique** (dans les rayonnages) provoque des ruptures inattendues ou des commandes inutiles. Chez Maison Lumen, une cliente a commandé une lampe affichée disponible… qui n'était plus en stock.

## Les causes d'écarts

- **Erreurs de saisie** à la réception ou à l'expédition.
- **Erreurs de préparation** : mauvais article ou mauvaise quantité prélevés.
- **Articles mal rangés** (à un autre emplacement).
- **Casse** non déclarée, vol.
- **Retours clients** non réintégrés ou réintégrés sans contrôle.

## L'inventaire annuel

L'**inventaire physique** consiste à compter tous les articles à une date donnée. Il est obligatoire au moins une fois par an pour les comptes annuels. Il demande souvent de **fermer** l'entrepôt une ou deux journées.

Une bonne organisation :

1. Préparer : ranger, identifier les articles, imprimer les feuilles ou préparer les terminaux de comptage.
2. Bloquer les mouvements (réceptions et expéditions).
3. Compter par équipes de deux, zone par zone.
4. Recompter les écarts importants.
5. Valider et ajuster le stock dans le système.
6. Analyser les causes des écarts.

## L'inventaire tournant

L'**inventaire tournant** consiste à compter **une partie** du stock chaque jour ou chaque semaine, sans arrêter l'activité, de façon que chaque article soit compté plusieurs fois par an. On compte plus souvent les articles **A** (valeur élevée) que les articles C. Les écarts sont détectés plus tôt et corrigés plus vite.

```text
Plan d'inventaire tournant de Maison Lumen
Articles A (120 références) : comptés une fois par mois
Articles B (180 références) : comptés une fois par trimestre
Articles C (300 références) : comptés une fois par an
Soit environ 120 + 60 + 25 = 205 comptages par mois, une dizaine par jour ouvré
```

## Le taux de fiabilité

```text
Fiabilité du stock = nombre de références sans écart / nombre de références comptées
Ce mois-ci : 194 références sans écart sur 205 comptées → 94,6 %
```

L'objectif est souvent supérieur à 98 % dans un entrepôt bien organisé.

## La valorisation du stock

Pour les comptes, le stock est **valorisé** au coût d'achat (prix d'achat et frais accessoires : transport, droits de douane). Deux méthodes principales sont admises en France : le **coût moyen pondéré** et le **premier entré, premier sorti** (PEPS). Les articles abîmés ou démodés peuvent faire l'objet d'une **dépréciation**.

## Améliorer la fiabilité

- Scanner systématiquement les codes-barres à chaque mouvement.
- Un emplacement unique et identifié pour chaque article.
- Contrôle des réceptions avant mise en stock.
- Formation des préparateurs, analyse régulière des causes d'écarts.

## À retenir

- Un écart entre stock théorique et physique cause ruptures inattendues ou commandes inutiles.
- L'inventaire annuel est obligatoire ; l'inventaire tournant compte une partie du stock en continu.
- Le taux de fiabilité mesure la qualité du stock ; on vise souvent plus de 98 %.
- Scan systématique, emplacements identifiés et contrôle des réceptions améliorent la fiabilité.

## Exercices

### Exercice 1 — Analyser des écarts

Lors de l'inventaire tournant, 18 références sur 210 présentent un écart, dont 11 concernent des articles retournés par des clients. Calculez la fiabilité et proposez une action.

```solution-text
Fiabilité = (210 - 18) / 210 ≈ 91,4 %, en dessous de l'objectif.
La majorité des écarts vient des retours : Youssef met en place une procédure de traitement des retours
(contrôle de l'état, saisie dans le système avec scan, rangement à l'emplacement de l'article ou en zone
de produits à reconditionner) et forme l'équipe à cette procédure.
```
"""

M3_L1 = r"""
## Le rôle de l'entrepôt

L'**entrepôt** reçoit les marchandises, les stocke, prépare les commandes et les expédie. Son organisation conditionne la rapidité, le coût et la qualité du service. L'entrepôt de Maison Lumen fait 2 000 m² et emploie huit personnes.

## Les zones de l'entrepôt

1. **Quais de réception** : déchargement des camions.
2. **Zone de contrôle** : vérification des quantités et de la qualité.
3. **Zone de stockage** : en racks (palettes) pour les grandes quantités, en étagères pour les petits articles.
4. **Zone de préparation** (picking) : prélèvement des articles pour les commandes.
5. **Zone d'emballage** : conditionnement des colis.
6. **Zone d'expédition** et quais de départ.
7. **Zone des retours** et des produits à reconditionner.

Un flux **en U** (réception et expédition du même côté) ou **en I** (réception d'un côté, expédition de l'autre) limite les croisements et les distances.

## La réception

La réception est une étape critique : une erreur à l'entrée se retrouve dans tout le stock.

```text
1. Contrôler les documents (bon de livraison, commande correspondante)
2. Vérifier l'état extérieur des colis ; noter les réserves précises sur le document du transporteur
   en cas de dommage
3. Compter et contrôler les articles (par échantillonnage pour les gros volumes)
4. Enregistrer la réception dans le système (scan)
5. Ranger à l'emplacement attribué
```

En cas d'avarie, les **réserves** doivent être précises et, selon les règles du transport, confirmées au transporteur dans un délai court (généralement trois jours, hors jours fériés, pour le transport routier national), sinon le recours est très difficile.

## Le stockage et l'adressage

Chaque emplacement porte une **adresse** unique (allée, colonne, niveau, position), par exemple A-12-3-B. Deux logiques existent :

- l'**emplacement fixe** : chaque article a toujours le même emplacement (facile à retenir, mais place parfois perdue) ;
- l'**emplacement libre** (ou dynamique) : l'article est rangé dans le premier emplacement adapté, et le logiciel mémorise où il est (meilleure utilisation de la place, mais nécessite un système fiable).

## Le placement selon la rotation

Les articles qui sortent le plus souvent (souvent les articles A en nombre de lignes de commande) sont placés **près de la zone d'expédition** et **à hauteur d'homme**. Les articles lents sont placés plus loin ou en hauteur. Cette organisation réduit fortement les déplacements des préparateurs.

## La sécurité dans l'entrepôt

Circulation des chariots, stockage en hauteur, manutention : l'entrepôt présente des risques importants. Allées de circulation balisées, séparation des piétons et des engins, racks contrôlés et non surchargés, équipements de protection, formation à la conduite des chariots et autorisation de conduite délivrée par l'employeur sont indispensables.

## Le logiciel de gestion d'entrepôt

Un **WMS** (Warehouse Management System) gère les emplacements, guide les préparateurs, trace chaque mouvement et fournit les indicateurs. Pour une petite structure, les fonctions logistiques d'un ERP ou d'une solution e-commerce peuvent suffire au départ.

## À retenir

- L'entrepôt reçoit, stocke, prépare et expédie ; ses zones s'organisent selon les flux.
- La réception est critique : contrôle, réserves précises en cas d'avarie, enregistrement, rangement.
- Chaque emplacement a une adresse ; emplacement fixe ou libre selon le contexte.
- Les articles les plus demandés sont placés près des expéditions ; la sécurité est prioritaire.

## Exercices

### Exercice 1 — Placer les articles

Youssef doit placer trois articles : (a) une ampoule vendue dans 40 % des commandes ; (b) un lampadaire volumineux vendu deux fois par semaine ; (c) un abat-jour de collection ancienne vendu une fois par mois. Proposez un emplacement pour chacun.

```solution-text
(a) Près de la zone d'emballage et à hauteur d'homme : c'est l'article le plus souvent prélevé.
(b) Au sol ou en bas de rack, dans une zone accessible aux transpalettes, pas trop loin des expéditions
    compte tenu de son volume.
(c) En hauteur ou au fond de l'entrepôt : il est peu demandé. Youssef peut aussi envisager de l'écouler
    (stock dormant).
```
"""

M3_L2 = r"""
## La préparation des commandes

La **préparation des commandes** (picking) consiste à prélever les articles demandés, à les contrôler et à les emballer. Elle représente souvent la **plus grande part** des coûts de main-d'œuvre d'un entrepôt, notamment à cause des **déplacements** des préparateurs.

## Les méthodes de préparation

| Méthode | Principe | Adaptée à |
|---|---|---|
| **Commande par commande** | Le préparateur prélève tous les articles d'une commande | Commandes volumineuses (magasins) |
| **Par lots** (batch) | Il prélève les articles de plusieurs commandes en une tournée, puis les répartit | Nombreuses petites commandes (e-commerce) |
| **Par zones** | Chaque préparateur gère une zone ; la commande passe de zone en zone | Grands entrepôts |
| **Par vagues** | Les commandes sont regroupées par créneau (par exemple par heure de départ du transporteur) | Respect des heures d'enlèvement |

Maison Lumen prépare les commandes des particuliers **par lots** de 15 commandes et celles des magasins **commande par commande**.

## Les technologies d'aide

- La **liste papier**, simple mais source d'erreurs.
- Le **terminal avec scanner** : il guide le préparateur et vérifie chaque article scanné.
- Le **pick-to-light** : des voyants indiquent l'emplacement et la quantité.
- La **préparation vocale** : des instructions dans un casque, mains libres.
- Les solutions **automatisées** (robots, convoyeurs), réservées aux grands volumes.

## Le chemin de préparation

Le logiciel trie les lignes de commande dans l'**ordre des emplacements** pour suivre un parcours logique (en serpentin, allée par allée) et éviter les allers-retours.

## La qualité de préparation

Une erreur de préparation coûte cher : retour, réexpédition, client mécontent. Les leviers de qualité :

- le **scan systématique** de chaque article prélevé ;
- le **contrôle au poste d'emballage** (pesée du colis comparée au poids théorique, scan) ;
- des emplacements clairs, sans articles semblables côte à côte ;
- la formation et le suivi du taux d'erreur par préparateur, dans une logique d'amélioration et non de sanction.

## L'emballage

L'emballage protège le produit, réduit les coûts de transport (facturé au poids et au volume) et participe à l'expérience client. Pour des luminaires fragiles :

- adapter la taille du carton au produit (éviter le vide, coûteux et peu écologique) ;
- utiliser des calages efficaces, de préférence recyclables (papier, carton) ;
- ajouter les documents nécessaires (bon de livraison, notice, étiquette de retour éventuelle) ;
- respecter la réglementation sur les emballages et l'information sur le tri.

## La productivité

```text
Productivité de préparation = nombre de lignes préparées / heures de préparation
Maison Lumen : 1 200 lignes en 40 heures → 30 lignes par heure
```

Youssef suit cet indicateur pour dimensionner les équipes (renforts en période de pointe) et mesurer l'effet des améliorations (réorganisation des emplacements, préparation par lots).

## À retenir

- La préparation des commandes est souvent le premier poste de main-d'œuvre, à cause des déplacements.
- Commande par commande, par lots, par zones ou par vagues selon le profil des commandes.
- Scanners, chemins optimisés et contrôles réduisent les erreurs.
- L'emballage protège, réduit les coûts de transport et participe à l'expérience client.

## Exercices

### Exercice 1 — Choisir une méthode

Maison Lumen reçoit chaque jour 300 commandes de particuliers comptant en moyenne 1,5 article, et 10 commandes de magasins de 60 articles. Quelle méthode de préparation recommander pour chaque flux ?

```solution-text
Commandes de particuliers : préparation par lots (plusieurs commandes regroupées en une tournée), car les
commandes sont nombreuses et petites ; les articles sont ensuite répartis par commande au poste
d'emballage, avec un contrôle par scan.
Commandes de magasins : préparation commande par commande, car chaque commande est volumineuse ; les
articles peuvent être préparés directement sur palette.
```
"""

M3_L3 = r"""
## L'externalisation logistique

Une entreprise peut gérer sa logistique **elle-même** ou la confier, en tout ou en partie, à un **prestataire logistique** : on parle de logistique externalisée ou de **3PL** (third-party logistics). Avec la croissance de ses ventes en ligne, Maison Lumen se pose la question.

## Ce qu'un prestataire peut prendre en charge

- Le **stockage** dans son entrepôt.
- La **préparation** et l'**emballage** des commandes.
- L'**expédition**, avec des tarifs négociés auprès de nombreux transporteurs.
- La **gestion des retours**.
- Des services à valeur ajoutée : personnalisation, kits, étiquetage.

Certains prestataires sont spécialisés dans l'**e-commerce** et se connectent directement à la boutique en ligne et aux places de marché.

## Avantages et inconvénients

| Avantages | Inconvénients |
|---|---|
| Pas d'investissement dans un entrepôt ni du matériel | Perte de contrôle direct sur la qualité |
| Flexibilité face aux pics (Noël, soldes) | Coûts parfois plus élevés à faible volume ou pour des produits atypiques |
| Savoir-faire et outils du prestataire | Dépendance vis-à-vis du prestataire |
| Tarifs de transport négociés | Changement de prestataire complexe |
| Concentration sur le cœur de métier | Relation à piloter avec rigueur |

## Comparer les coûts

Les prestataires facturent généralement :

- le **stockage** (par palette, par emplacement ou par mètre cube et par mois) ;
- les **frais de réception** (par palette ou par carton) ;
- la **préparation** (par commande et par ligne) ;
- l'**emballage** (consommables) ;
- le **transport** (par colis selon le poids et la destination) ;
- des frais fixes éventuels (mise en place, abonnement).

Youssef compare le coût complet de son entrepôt (loyer, salaires, matériel, logiciel, encadrement) au coût du prestataire pour plusieurs scénarios de volume.

## Le cahier des charges et le contrat

Avant de choisir, Youssef rédige un **cahier des charges** : volumes et saisonnalité, caractéristiques des produits (fragiles), délais attendus (commande passée avant 14 h expédiée le jour même), outils informatiques, niveaux de qualité. Il demande des offres à plusieurs prestataires, visite leurs entrepôts et demande des références.

Le **contrat** précise les prestations, les tarifs et leur révision, les engagements de service (SLA : taux de commandes expédiées à temps, taux d'erreur, délai de traitement des retours), les pénalités, les responsabilités en cas de perte ou de casse, et les conditions de sortie (réversibilité).

## Piloter la relation

L'externalisation ne dispense pas de piloter : Youssef suit chaque mois les indicateurs du contrat, organise des revues de performance avec le prestataire et réalise des contrôles (commandes tests, audit d'inventaire).

## À retenir

- Le prestataire logistique (3PL) peut gérer stockage, préparation, expédition et retours.
- L'externalisation apporte flexibilité et savoir-faire, au prix d'une moindre maîtrise et d'une dépendance.
- On compare le coût complet interne au coût du prestataire selon plusieurs volumes.
- Cahier des charges, contrat avec engagements de service et pilotage régulier sont indispensables.

## Exercices

### Exercice 1 — Engagements de service

Proposez quatre engagements de service (SLA) à inscrire dans le contrat avec un prestataire e-commerce pour Maison Lumen.

```solution-text
1. 99 % des commandes reçues avant 14 h expédiées le jour même.
2. Taux d'erreur de préparation inférieur à 0,3 % des commandes.
3. Réceptions des livraisons fournisseurs enregistrées et disponibles à la vente sous 48 heures.
4. Retours clients contrôlés et réintégrés en stock sous 3 jours ouvrés.
S'y ajoutent des pénalités en cas de non-respect et une fiabilité d'inventaire supérieure à 99 %.
```
"""

M4_L1 = r"""
## Les modes de transport

Le choix du mode de transport dépend de la **distance**, du **délai**, du **volume**, de la **valeur** et de la **fragilité** des marchandises, du **coût** et de l'**impact environnemental**.

| Mode | Atouts | Limites | Usage typique |
|---|---|---|---|
| **Routier** | Porte à porte, souple, rapide sur courte et moyenne distance | Congestion, émissions de CO₂ par tonne transportée plus élevées que le rail ou le maritime | Livraisons en Europe, dernier kilomètre |
| **Maritime** | Très faible coût par unité pour de grands volumes, faibles émissions par tonne-kilomètre | Lent, dépend des ports, retards possibles | Import d'Asie en conteneurs |
| **Aérien** | Très rapide | Très cher, fortes émissions | Produits urgents, à forte valeur |
| **Ferroviaire** | Grands volumes, faibles émissions | Moins souple, nécessite souvent un pré et post-acheminement routier | Flux réguliers sur longues distances |
| **Fluvial** | Économique, faibles émissions | Lent, réseau limité | Vrac, conteneurs sur certains axes |

Le transport **multimodal** combine plusieurs modes (par exemple bateau puis camion) ; le transport **combiné** met l'unité de chargement (conteneur, caisse mobile) sur plusieurs modes sans manipuler la marchandise.

## Les flux de Maison Lumen

- **Import d'Asie** : conteneurs maritimes jusqu'au port d'Anvers ou du Havre, puis camion jusqu'à Lille.
- **Fournisseur portugais** : camions complets ou groupage.
- **Livraisons aux magasins** : messagerie (colis et palettes).
- **Livraisons aux particuliers** : colis via des transporteurs express ou postaux, en point relais ou à domicile.

## Les types de transport routier

- Le **lot complet** (FTL) : un camion entier pour un seul client ; économique pour de gros volumes.
- Le **groupage** (LTL) : plusieurs clients partagent un camion ; adapté aux volumes intermédiaires (quelques palettes).
- La **messagerie** : colis et petites palettes, réseau de plateformes, livraison en 24 à 72 heures.
- Le **colis express** et les services postaux pour les particuliers.

## Le coût du transport

Le prix dépend du **poids**, du **volume** (poids volumétrique pour les colis légers mais encombrants, ce qui concerne directement les luminaires), de la **distance**, du **délai** et des **options** (livraison sur rendez-vous, hayon, assurance). Des **surcharges** s'ajoutent souvent, comme la surcharge carburant.

```text
Poids volumétrique (exemple de convention courante en express) = L x l x h (en cm) / 5 000
Carton de lampadaire : 120 x 30 x 30 cm → 108 000 / 5 000 = 21,6 kg
Poids réel : 6 kg → facturé sur 21,6 kg
```

Le diviseur varie selon les transporteurs et les services : on le vérifie dans la grille tarifaire. Un emballage optimisé réduit directement le coût.

## La responsabilité du transporteur

En cas de perte ou d'avarie, la responsabilité du transporteur est encadrée par la réglementation (contrats types en France, conventions internationales) et souvent **limitée** par kilogramme. Pour des marchandises de valeur, une **assurance** complémentaire ou une déclaration de valeur peut être utile. Les **réserves** à la livraison restent essentielles.

## À retenir

- Le mode de transport se choisit selon distance, délai, volume, valeur, coût et impact environnemental.
- Routier, maritime, aérien, ferroviaire et fluvial ; le multimodal les combine.
- Lot complet, groupage, messagerie et colis express selon les volumes.
- Le prix dépend du poids réel ou volumétrique ; la responsabilité du transporteur est souvent limitée.

## Exercices

### Exercice 1 — Choisir un mode

Proposez un mode de transport pour : (a) 2 conteneurs de lampes en provenance de Chine, sans urgence ; (b) 3 palettes pour un magasin à Lyon ; (c) un colis urgent de pièces détachées pour un client à Nantes ; (d) un réassort urgent de 200 lampes depuis la Chine avant Noël.

```solution-text
(a) Maritime en conteneurs, puis camion depuis le port : le moins cher pour de gros volumes sans urgence.
(b) Groupage ou messagerie palettes : volume intermédiaire.
(c) Colis express en 24 heures.
(d) Aérien, plus cher et plus émetteur, justifié seulement si la vente avant Noël compense le surcoût ;
    à défaut, transport ferroviaire Chine-Europe, intermédiaire en délai et en coût, selon les
    disponibilités.
```
"""

M4_L2 = r"""
## Le dernier kilomètre

Le **dernier kilomètre** désigne l'étape finale de la livraison jusqu'au client. C'est souvent l'étape **la plus coûteuse** par colis (livraisons dispersées, absences, embouteillages) et celle qui influence le plus la **satisfaction** du client en e-commerce.

## Les options de livraison

| Option | Avantages pour le client | Points d'attention |
|---|---|---|
| Domicile | Confort | Absences, coût plus élevé |
| Domicile sur rendez-vous | Pour les gros articles | Coût, organisation |
| Point relais | Moins cher, flexible | Le client se déplace |
| Consigne automatique | Disponible tôt et tard | Taille des colis limitée |
| Retrait en magasin (click and collect) | Gratuit, rapide | Nécessite un point de vente |
| Livraison le jour même | Rapidité | Coût élevé, zones limitées |

Maison Lumen propose le point relais (moins cher), la livraison à domicile et, pour les lampadaires volumineux, une livraison sur rendez-vous.

## La promesse de livraison

La **promesse** affichée au client doit être **tenue** : mieux vaut annoncer 3 jours et livrer en 2 que l'inverse. Elle dépend de l'heure limite de commande (cut-off), du temps de préparation et du délai du transporteur.

```text
Commande avant 14 h → préparation et remise au transporteur le jour même
Transporteur : livraison en 48 heures en France métropolitaine
Promesse affichée : « Livré sous 2 à 3 jours ouvrés »
```

## Le suivi et la communication

Le client veut savoir où est son colis. Un email de confirmation, un numéro de suivi, des notifications (« votre colis arrive demain entre 9 h et 13 h ») et la possibilité de modifier la livraison réduisent les appels au service client et les échecs de livraison.

## Les échecs de livraison

Une livraison ratée coûte cher : nouvelle tentative, retour à l'expéditeur, réexpédition. Pour les limiter : adresses vérifiées à la commande, numéro de téléphone obligatoire, créneaux de livraison, options de point relais.

## Les frais de livraison

Les frais de port influencent fortement l'achat en ligne. Les stratégies courantes :

- livraison **gratuite** au-delà d'un montant (Maison Lumen : dès 80 €) ;
- tarif **fixe** quel que soit le produit ;
- tarif selon le **mode** choisi (point relais moins cher que le domicile).

La gratuité a un coût, qui doit être intégré dans les marges.

## Le dernier kilomètre durable

Les villes développent des **zones à faibles émissions**, et les clients sont attentifs à l'impact de leurs livraisons. Les solutions : véhicules électriques, vélos cargos en centre-ville, mutualisation des livraisons, points relais (une tournée pour de nombreux colis), emballages réduits, et une incitation des clients à choisir des options moins rapides mais plus efficaces.

## À retenir

- Le dernier kilomètre est souvent l'étape la plus coûteuse par colis et la plus visible pour le client.
- Domicile, rendez-vous, point relais, consigne, click and collect, jour même : chaque option a son coût.
- Une promesse tenue, un suivi clair et des adresses vérifiées limitent les échecs.
- Frais de port et livraison durable sont des leviers d'achat et d'image.

## Exercices

### Exercice 1 — Fixer une promesse

Le cut-off de Maison Lumen est 14 h ; le transporteur livre en 48 heures (jours ouvrés). Une cliente commande un jeudi à 16 h. Quelle date de livraison estimée lui annoncer ? Justifiez.

```solution-text
La commande passée après 14 h est préparée le lendemain, vendredi, et remise au transporteur ce jour-là.
Avec 48 heures ouvrées, la livraison est attendue le mardi suivant (samedi et dimanche ne comptent pas,
sauf service spécifique). Maison Lumen peut annoncer « livraison estimée mardi », ou une fourchette
« mardi ou mercredi » par prudence.
```
"""

M4_L3 = r"""
## La logistique internationale

Quand les marchandises franchissent des frontières, de nouvelles questions se posent : qui organise et paie le transport ? Qui supporte les risques ? Quelles formalités douanières ?

## Les Incoterms

Les **Incoterms** (règles publiées par la Chambre de commerce internationale, version 2020 en vigueur) précisent, entre vendeur et acheteur, **la répartition des frais, des risques et des formalités** du transport. Quelques Incoterms courants :

| Incoterm | Signification simplifiée |
|---|---|
| **EXW** (À l'usine) | L'acheteur prend tout en charge dès l'usine du vendeur |
| **FCA** (Franco transporteur) | Le vendeur remet la marchandise dédouanée à l'export au transporteur choisi par l'acheteur |
| **FOB** (Franco à bord) | Maritime : le vendeur livre la marchandise à bord du navire au port de départ |
| **CIF** (Coût, assurance et fret) | Maritime : le vendeur paie le transport et l'assurance jusqu'au port d'arrivée, mais le risque passe à l'acheteur au chargement |
| **DAP** (Rendu au lieu de destination) | Le vendeur livre au lieu convenu, non dédouané à l'import |
| **DDP** (Rendu droits acquittés) | Le vendeur prend tout en charge, y compris les droits et taxes à l'import |

Maison Lumen achète en **FOB** Shanghai : le fournisseur livre à bord du navire, et Youssef organise le transport maritime avec un transitaire, ce qui lui permet de maîtriser les coûts de fret.

## Le transitaire et le commissionnaire en douane

Le **transitaire** organise le transport international (réservation du conteneur, coordination des étapes). Le **représentant en douane** (souvent le même prestataire) réalise les **formalités douanières** pour le compte de l'entreprise.

## Les formalités douanières

Au sein de l'**Union européenne**, les marchandises circulent librement, sans dédouanement (des déclarations statistiques et fiscales restent nécessaires). Pour les importations venant de **pays tiers** :

- une **déclaration en douane** est déposée ;
- les marchandises sont classées selon leur **code douanier** (nomenclature), qui détermine les droits de douane applicables ;
- on paie les **droits de douane** et la **TVA à l'importation** (cette dernière pouvant, sous conditions, être autoliquidée par l'entreprise) ;
- on vérifie la **conformité** des produits aux normes européennes (marquage CE des luminaires, sécurité électrique).

L'entreprise doit disposer d'un **numéro EORI** pour ses opérations douanières. Les informations à jour sont sur **douane.gouv.fr**.

## Les documents principaux

- La **facture commerciale**.
- La **liste de colisage** (contenu détaillé de chaque colis ou palette).
- Le **document de transport** : connaissement maritime (bill of lading), lettre de voiture routière (CMR), lettre de transport aérien.
- Les **certificats** éventuels : origine, conformité.

## Les délais et les aléas

Les délais internationaux sont longs et **variables** : congestion portuaire, contrôles douaniers, événements géopolitiques qui allongent les routes maritimes. Youssef prévoit des marges dans ses plannings d'approvisionnement et suit ses conteneurs en temps réel.

## À retenir

- Les Incoterms répartissent frais, risques et formalités entre vendeur et acheteur.
- Le transitaire organise le transport ; le représentant en douane réalise les formalités.
- Hors Union européenne : déclaration, code douanier, droits de douane, TVA à l'importation, conformité.
- Facture, liste de colisage, document de transport et certificats accompagnent les marchandises.

## Exercices

### Exercice 1 — Comprendre un Incoterm

Maison Lumen achète en FOB Shanghai. Qui paie : (a) le transport jusqu'au port de Shanghai ; (b) le fret maritime ; (c) les droits de douane en Europe ? Et qui supporte le risque pendant la traversée ?

```solution-text
(a) Le fournisseur (vendeur) : il livre la marchandise à bord du navire.
(b) Maison Lumen (acheteur) organise et paie le fret maritime.
(c) Maison Lumen paie les droits de douane et la TVA à l'importation.
Le risque est transféré à l'acheteur quand la marchandise est à bord du navire : Maison Lumen supporte
le risque pendant la traversée, d'où l'intérêt d'une assurance transport.
```
"""

M5_L1 = r"""
## La logistique des retours

La **logistique inverse** (ou logistique des retours) gère les flux du client vers l'entreprise : retours de produits, produits défectueux, emballages réutilisables, produits en fin de vie. En e-commerce, les retours sont nombreux et coûteux.

## Le droit de rétractation

En France et dans l'Union européenne, pour un achat à distance, le consommateur dispose en règle générale d'un **délai de rétractation de 14 jours** à compter de la réception du produit, sans avoir à se justifier. Le vendeur doit le rembourser, y compris des frais de livraison initiaux (sur la base du mode de livraison standard), dans un délai de 14 jours, et peut différer le remboursement jusqu'à la récupération du produit. Les frais de retour sont à la charge du client si le vendeur l'en a informé, sinon à la charge du vendeur. Des exceptions existent (produits personnalisés, par exemple).

## Le processus de retour

```text
1. Demande de retour par le client (formulaire en ligne, motif)
2. Autorisation et étiquette de retour
3. Réception du colis à l'entrepôt
4. Contrôle de l'état du produit
5. Décision : remise en stock, reconditionnement, réparation, vente en seconde main, recyclage
6. Remboursement ou échange
7. Analyse des motifs de retour
```

## Analyser les motifs

Les motifs de retour sont une mine d'informations :

| Motif | Action possible |
|---|---|
| Produit abîmé pendant le transport | Améliorer l'emballage, changer de transporteur |
| Ne correspond pas à la description ou aux photos | Corriger la fiche produit (dimensions, couleur réelle) |
| Erreur de préparation | Renforcer le contrôle |
| Le client a changé d'avis | Inévitable en partie ; guides de choix, avis clients |
| Produit défectueux | Contrôle qualité, réclamation fournisseur |

Chez Maison Lumen, 30 % des retours d'abat-jour concernaient une couleur « différente des photos » : la correction des photos a fortement réduit ces retours.

## Valoriser les produits retournés

Un produit retourné n'est pas forcément perdu :

- **remise en stock** s'il est intact dans son emballage ;
- **reconditionnement** (nouvel emballage, contrôle) et vente en « seconde chance » à prix réduit ;
- **réparation** ;
- **don** à des associations ;
- **recyclage** en dernier recours.

En France, la loi anti-gaspillage pour une économie circulaire (AGEC) **interdit la destruction des invendus non alimentaires** : ils doivent être réemployés, donnés ou recyclés.

## L'économie circulaire

Au-delà des retours, la logistique contribue à l'économie circulaire : reprise des anciens luminaires (la filière de responsabilité élargie du producteur organise la collecte des équipements électriques et électroniques), emballages réutilisables entre l'entrepôt et les magasins, pièces détachées disponibles pour réparer.

## À retenir

- La logistique inverse gère les retours, les produits défectueux et la fin de vie des produits.
- Le consommateur dispose en général de 14 jours pour se rétracter d'un achat à distance.
- L'analyse des motifs de retour permet de corriger leurs causes.
- Les produits retournés sont remis en stock, reconditionnés, réparés, donnés ou recyclés ; la destruction des invendus non alimentaires est interdite.

## Exercices

### Exercice 1 — Réduire les retours

Les retours de lampadaires atteignent 12 %, dont la moitié pour « produit abîmé à la livraison ». Proposez trois actions.

```solution-text
1. Revoir l'emballage : carton renforcé, calages adaptés au pied et à l'abat-jour, mention « fragile ».
2. Analyser les transporteurs : comparer les taux de casse et, si besoin, passer en livraison spécialisée
   sur rendez-vous pour les colis volumineux.
3. Rappeler au client de vérifier le colis à la livraison et de noter des réserves précises en cas de
   dommage, pour permettre un recours contre le transporteur.
```
"""

M5_L2 = r"""
## Mesurer la performance logistique

« On ne gère bien que ce que l'on mesure. » Les **indicateurs clés de performance** (KPI) permettent à Youssef de suivre la qualité du service, les coûts et l'efficacité de la chaîne logistique, et de repérer rapidement les dérives.

## Les indicateurs de service

| Indicateur | Calcul | Objectif chez Maison Lumen |
|---|---|---|
| **Taux de service** | Commandes livrées complètes et à temps / commandes totales | > 96 % |
| **Taux de rupture** | Lignes de commande non disponibles / lignes commandées | < 2 % |
| **Délai de préparation** | Temps entre la commande et la remise au transporteur | Jour même si commande avant 14 h |
| **Taux d'erreur de préparation** | Commandes avec erreur / commandes expédiées | < 0,3 % |
| **Taux de casse** | Colis abîmés / colis expédiés | < 0,5 % |

Le taux de service global combine plusieurs exigences : une commande **complète**, **à l'heure** et **sans erreur**. On parle parfois de taux OTIF (on time, in full).

## Les indicateurs de stock

- **Rotation** et **couverture** du stock (module 2).
- **Valeur du stock dormant** (articles sans vente depuis six mois, par exemple).
- **Fiabilité de l'inventaire**.

## Les indicateurs de coûts

```text
Coût logistique par commande = coûts logistiques totaux du mois / nombre de commandes
Exemple : 54 000 € / 9 000 commandes = 6 € par commande

Coût logistique en % du chiffre d'affaires = coûts logistiques / CA
Exemple : 54 000 / 600 000 = 9 %
```

Le détail par poste (réception, stockage, préparation, emballage, transport) permet de cibler les améliorations.

## Les indicateurs de productivité

- **Lignes préparées par heure**.
- **Commandes expédiées par personne et par jour**.
- **Taux de remplissage** des camions et de l'entrepôt.

## Les indicateurs environnementaux

De plus en plus suivis : émissions de CO₂ par colis ou par tonne transportée (les transporteurs fournissent souvent ces données), part des livraisons en point relais ou en véhicule à faibles émissions, consommation d'emballages par colis.

## Le tableau de bord

Youssef rassemble chaque semaine une dizaine d'indicateurs sur une page, comparés aux objectifs et à la semaine précédente, avec un code couleur. Chaque indicateur en rouge déclenche une analyse : quelle est la cause ? Quelle action ? Qui ? Pour quand ?

```text
Semaine 42          Réel     Objectif   Tendance
Taux de service     94,8 %   > 96 %     en baisse
Taux de rupture      3,1 %   < 2 %      en hausse
Erreurs préparation  0,2 %   < 0,3 %    stable
Coût par commande    6,40 €  6,00 €     en hausse
Analyse : ruptures sur deux références A suite au retard d'un conteneur → réassort par camion depuis
le fournisseur portugais et révision du stock de sécurité des articles importés.
```

## À retenir

- Les KPI suivent le service, les stocks, les coûts, la productivité et l'environnement.
- Le taux de service (OTIF) mesure les commandes complètes, à temps et sans erreur.
- Le coût logistique par commande et en pourcentage du CA guide les améliorations.
- Un tableau de bord hebdomadaire compare réel et objectifs ; chaque écart déclenche une analyse et une action.

## Exercices

### Exercice 1 — Calculer des indicateurs

Au mois de mars, Maison Lumen a expédié 8 000 commandes ; 7 600 ont été livrées complètes et à temps ; 20 contenaient une erreur de préparation ; les coûts logistiques s'élèvent à 50 000 € pour un chiffre d'affaires de 520 000 €. Calculez le taux de service, le taux d'erreur, le coût par commande et le coût logistique en pourcentage du CA.

```solution-text
Taux de service = 7 600 / 8 000 = 95 %.
Taux d'erreur = 20 / 8 000 = 0,25 %.
Coût par commande = 50 000 / 8 000 = 6,25 €.
Coût logistique en % du CA = 50 000 / 520 000 ≈ 9,6 %.
```
"""

M5_L3 = r"""
## Le mini-projet

Vous allez réaliser un **diagnostic logistique** et un plan d'amélioration pour Maison Lumen (ou pour une entreprise que vous connaissez). Comptez environ deux heures.

## La situation

```text
- 600 références ; chiffre d'affaires de 6 millions d'euros ; croissance de 20 % par an
- Taux de service de 92 % (objectif 96 %) ; taux de rupture de 4 %
- Couverture moyenne de stock de 110 jours, mais ruptures fréquentes sur les best-sellers
- 15 % du stock sans vente depuis plus de six mois
- Taux de casse de 1,2 % sur les lampadaires
- Préparation : 25 lignes par heure, articles rangés par ordre d'arrivée
- Coût logistique : 11 % du chiffre d'affaires
- Pics d'activité difficiles à absorber en novembre et décembre
```

## Étape 1 : le diagnostic

Identifiez les **trois problèmes principaux** et leurs causes probables. Reliez les symptômes entre eux (par exemple, un stock global élevé et des ruptures en même temps).

## Étape 2 : la gestion des stocks

Proposez une démarche : classification ABC, révision des stocks de sécurité et des points de commande des articles A, traitement du stock dormant, amélioration des prévisions saisonnières.

## Étape 3 : l'entrepôt

Proposez une réorganisation des emplacements et de la préparation, avec l'effet attendu sur la productivité.

## Étape 4 : le transport et les retours

Proposez des actions sur la casse, les modes de livraison et les retours.

## Étape 5 : la croissance

Évaluez l'intérêt d'externaliser tout ou partie de la logistique (au moins pour les pics), avec les critères de décision.

## Étape 6 : le tableau de bord

Proposez huit indicateurs avec leurs objectifs.

## À retenir

- Un diagnostic relie les symptômes à leurs causes avant de proposer des solutions.
- Les leviers principaux : stocks, entrepôt, transport, retours et organisation.
- Un tableau de bord permet de suivre l'effet des actions.

## Corrigé indicatif

```solution-text
Diagnostic : stock mal réparti (trop d'articles lents, pas assez de best-sellers) faute de classification
et de stocks de sécurité adaptés ; préparation peu productive car les emplacements ne tiennent pas compte
de la rotation ; casse élevée liée à l'emballage ; capacité insuffisante en période de pointe.
Stocks : classification ABC, points de commande et stocks de sécurité recalculés pour les articles A,
prévisions avec coefficients saisonniers, plan d'écoulement du stock dormant (promotions, vente aux
déstockeurs, dons), suivi de la couverture par classe.
Entrepôt : articles à forte rotation près des expéditions et à hauteur d'homme, préparation par lots pour
les particuliers, scan systématique ; objectif de 30 à 35 lignes par heure.
Transport et retours : nouvel emballage pour les lampadaires, comparaison des transporteurs, analyse des
motifs de retour et correction des fiches produits.
Croissance : externaliser le surplus des pics auprès d'un prestataire e-commerce ou louer un espace
temporaire, sur la base d'une comparaison des coûts complets et d'engagements de service.
Tableau de bord : taux de service, taux de rupture, couverture des articles A, valeur du stock dormant,
lignes par heure, taux d'erreur, taux de casse, coût logistique en % du CA.
```

Bravo : vous avez une vision complète de la chaîne logistique, des stocks jusqu'au client.
"""

QUIZ_M1 = [
    ("single", "Que regroupe la supply chain ?", None,
     ["Uniquement le transport", "Les flux qui mettent un produit à disposition du client, du fournisseur au client", "La comptabilité", "Le recrutement"], [1],
     "La logistique en est la partie opérationnelle : approvisionner, stocker, préparer, transporter."),
    ("multiple", "Quels sont les trois flux d'une supply chain ?", None,
     ["Physique", "D'information", "Financier", "Publicitaire"], [0, 1, 2],
     "Une supply chain performante synchronise ces trois flux."),
    ("single", "Pourquoi un stock élevé n'est-il pas toujours une bonne chose ?", None,
     ["Il ne coûte rien", "Il immobilise de l'argent et risque l'obsolescence", "Il est interdit", "Il réduit la qualité"], [1],
     "La logistique arbitre en permanence entre disponibilité et coût."),
    ("single", "Ventes de 120, 100 et 110 : quelle prévision par moyenne mobile sur 3 mois ?", None,
     ["100", "110", "120", "330"], [1],
     "(120 + 100 + 110) / 3 = 110 ; la méthode lisse les variations."),
    ("single", "Comment calculer un coefficient saisonnier mensuel ?", None,
     ["Ventes du mois x 12", "Ventes du mois / moyenne mensuelle de l'année", "Ventes annuelles / 12", "Ventes du mois - moyenne"], [1],
     "Un coefficient de 1,8 signifie un mois 80 % au-dessus de la moyenne."),
    ("single", "Pourquoi suivre l'erreur de prévision ?", None,
     ["Pour sanctionner", "Pour améliorer la méthode et dimensionner le stock de sécurité", "Par obligation légale", "Pour rien"], [1],
     "Une erreur toujours dans le même sens révèle un biais à corriger."),
    ("single", "Sur quel critère comparer deux fournisseurs ?", None,
     ["Le prix unitaire seul", "Le coût total, la qualité, le délai, la flexibilité et la responsabilité", "La couleur du logo", "La distance seule"], [1],
     "Un prix unitaire bas peut cacher un coût total plus élevé."),
    ("single", "Plus le délai d'approvisionnement est long et variable :", None,
     ["Moins il faut de stock", "Plus il faut de stock pour éviter les ruptures", "Plus le produit est cher à vendre", "Rien ne change"], [1],
     "Le stock compense la durée et l'incertitude des livraisons."),
    ("single", "Avant de payer une facture fournisseur, on la rapproche :", None,
     ["Du catalogue", "De la commande et du bon de réception", "Du bilan", "Du planning"], [1],
     "Ce contrôle évite de payer des quantités non reçues ou des prix non convenus."),
    ("true_false", "Disposer d'une source alternative pour un produit stratégique rend la chaîne plus résiliente.", None,
     ["Vrai", "Faux"], [0],
     "Vrai : un second fournisseur limite l'impact d'une défaillance."),
]

QUIZ_M2 = [
    ("single", "Qu'est-ce que le stock de sécurité ?", None,
     ["Le stock dormant", "Une réserve contre les aléas de demande et de délai", "Le stock saisonnier", "Le stock vendu"], [1],
     "Il évite les ruptures quand la demande ou le délai dépassent les prévisions."),
    ("single", "Le coût de possession d'un stock représente souvent par an :", None,
     ["1 à 2 % de sa valeur", "15 à 30 % de sa valeur", "100 % de sa valeur", "Rien"], [1],
     "Il comprend l'argent immobilisé, l'entrepôt, l'assurance et les pertes."),
    ("single", "Selon la classification ABC, les articles A représentent :", None,
     ["Peu d'articles mais l'essentiel de la valeur", "Beaucoup d'articles et peu de valeur", "Les articles dormants", "Les nouveautés"], [0],
     "On concentre l'attention et les inventaires sur ces articles."),
    ("single", "Coût des ventes 1 600 000 €, stock moyen 400 000 € : quelle rotation ?", None,
     ["2", "4", "8", "0,25"], [1],
     "Rotation = 1 600 000 / 400 000 = 4, soit une couverture d'environ 91 jours."),
    ("single", "Consommation 4/jour, délai 25 jours, stock de sécurité 80 : quel point de commande ?", None,
     ["100", "180", "80", "105"], [1],
     "Point de commande = 4 x 25 + 80 = 180 unités."),
    ("single", "Que minimise la quantité économique de commande ?", None,
     ["Le prix d'achat", "La somme des coûts de commande et de possession", "Le délai", "Le nombre de clients"], [1],
     "On ajuste ensuite le résultat aux contraintes réelles (conditionnements, minimums)."),
    ("single", "La méthode du recomplètement périodique consiste à :", None,
     ["Commander une quantité fixe à date variable", "Commander à date fixe une quantité variable pour revenir à un niveau cible", "Ne jamais commander", "Commander chaque jour"], [1],
     "Elle permet de grouper les commandes chez un même fournisseur."),
    ("single", "Qu'est-ce que l'inventaire tournant ?", None,
     ["Un inventaire annuel complet", "Le comptage régulier d'une partie du stock sans arrêter l'activité", "Une rotation des salariés", "Un stock en mouvement"], [1],
     "Les articles A sont comptés plus souvent que les articles C."),
    ("multiple", "Quelles sont des causes d'écarts de stock ?", None,
     ["Erreurs de saisie", "Articles mal rangés", "Retours non réintégrés", "Une bonne procédure de réception"], [0, 1, 2],
     "Le scan systématique et les emplacements identifiés réduisent ces écarts."),
    ("single", "Augmenter le taux de service visé de 95 % à 99 % implique :", None,
     ["Moins de stock de sécurité", "Plus de stock de sécurité", "Aucun changement", "La suppression des prévisions"], [1],
     "La dernière marge de disponibilité coûte de plus en plus cher en stock."),
]

QUIZ_M3 = [
    ("single", "Pourquoi la réception est-elle une étape critique ?", None,
     ["Elle est rapide", "Une erreur à l'entrée se retrouve dans tout le stock", "Elle est facultative", "Elle concerne seulement les retours"], [1],
     "Contrôle, enregistrement et rangement soignés garantissent la fiabilité du stock."),
    ("single", "Que faire si un colis arrive abîmé ?", None,
     ["Rien", "Noter des réserves précises sur le document du transporteur et les confirmer dans les délais", "Le jeter", "Payer le transporteur double"], [1],
     "Sans réserves précises, le recours contre le transporteur est très difficile."),
    ("single", "Où placer les articles les plus souvent prélevés ?", None,
     ["Au fond de l'entrepôt", "Près des expéditions et à hauteur d'homme", "En hauteur", "Au hasard"], [1],
     "Cette organisation réduit fortement les déplacements des préparateurs."),
    ("single", "Quel est l'avantage de l'emplacement libre ?", None,
     ["Facile à retenir sans logiciel", "Meilleure utilisation de la place", "Aucun", "Il évite tout système informatique"], [1],
     "Il exige en revanche un système fiable qui mémorise les emplacements."),
    ("single", "Qu'est-ce qu'un WMS ?", None,
     ["Un transporteur", "Un logiciel de gestion d'entrepôt", "Un type de carton", "Un Incoterm"], [1],
     "Il gère les emplacements, guide les préparateurs et trace chaque mouvement."),
    ("single", "Quelle méthode convient à de nombreuses petites commandes e-commerce ?", None,
     ["Commande par commande", "Préparation par lots", "Aucune préparation", "Préparation annuelle"], [1],
     "Plusieurs commandes sont prélevées en une tournée puis réparties."),
    ("multiple", "Comment réduire les erreurs de préparation ?", None,
     ["Scan systématique", "Contrôle par pesée au poste d'emballage", "Emplacements clairs", "Supprimer les contrôles"], [0, 1, 2],
     "Une erreur entraîne retour, réexpédition et client mécontent."),
    ("single", "Pourquoi adapter la taille du carton au produit ?", None,
     ["Par esthétique uniquement", "Pour réduire les coûts de transport et l'impact environnemental", "Par obligation douanière", "Pour ralentir la préparation"], [1],
     "Le transport est facturé au poids réel ou volumétrique."),
    ("single", "Que désigne un 3PL ?", None,
     ["Un camion", "Un prestataire logistique externe", "Un logiciel comptable", "Une palette"], [1],
     "Il peut prendre en charge stockage, préparation, expédition et retours."),
    ("single", "Que précisent les SLA d'un contrat logistique ?", None,
     ["Les salaires", "Les engagements de service mesurables", "Les prix de vente", "Les congés"], [1],
     "Par exemple : commandes expédiées à temps, taux d'erreur, délais de traitement des retours."),
]

QUIZ_M4 = [
    ("single", "Quel mode convient à de gros volumes importés d'Asie sans urgence ?", None,
     ["Aérien", "Maritime", "Coursier", "Vélo cargo"], [1],
     "Le maritime offre un très faible coût par unité pour de grands volumes."),
    ("single", "Qu'est-ce que le groupage routier ?", None,
     ["Un camion entier pour un client", "Plusieurs clients partagent un camion", "Un transport aérien", "Une livraison à vélo"], [1],
     "Il convient aux volumes intermédiaires de quelques palettes."),
    ("single", "Carton de 120 x 30 x 30 cm, diviseur 5 000 : quel poids volumétrique ?", None,
     ["6 kg", "21,6 kg", "108 kg", "2,16 kg"], [1],
     "108 000 / 5 000 = 21,6 kg ; le transporteur facture le plus élevé du poids réel ou volumétrique."),
    ("single", "Pourquoi le dernier kilomètre est-il coûteux ?", None,
     ["Les camions sont neufs", "Livraisons dispersées, absences et embouteillages", "Il n'est pas coûteux", "Les colis sont lourds"], [1],
     "C'est aussi l'étape la plus visible pour le client."),
    ("single", "Quelle règle pour la promesse de livraison ?", None,
     ["Annoncer le délai le plus court possible", "Annoncer un délai tenable et le respecter", "Ne rien annoncer", "Changer chaque jour"], [1],
     "Mieux vaut annoncer 3 jours et livrer en 2 que l'inverse."),
    ("multiple", "Comment limiter les échecs de livraison ?", None,
     ["Vérifier les adresses", "Demander un numéro de téléphone", "Proposer des points relais", "Supprimer le suivi"], [0, 1, 2],
     "Le suivi et les notifications réduisent aussi les appels au service client."),
    ("single", "Que précisent les Incoterms ?", None,
     ["Le prix des produits", "La répartition des frais, risques et formalités entre vendeur et acheteur", "Les salaires des transporteurs", "Les taux de TVA"], [1],
     "Ils sont publiés par la Chambre de commerce internationale (version 2020)."),
    ("single", "En FOB, quand le risque passe-t-il à l'acheteur ?", None,
     ["À l'usine", "Quand la marchandise est à bord du navire au port de départ", "À l'arrivée chez l'acheteur", "Jamais"], [1],
     "L'acheteur organise et paie le fret maritime."),
    ("single", "Pour une importation depuis un pays tiers, l'entreprise paie :", None,
     ["Rien", "Les droits de douane et la TVA à l'importation", "Uniquement les frais de port", "Une amende"], [1],
     "Le code douanier détermine les droits applicables."),
    ("true_false", "Les marchandises circulent librement entre pays de l'Union européenne, sans dédouanement.", None,
     ["Vrai", "Faux"], [0],
     "Vrai, même si des déclarations statistiques et fiscales restent nécessaires."),
]

QUIZ_M5 = [
    ("single", "Qu'est-ce que la logistique inverse ?", None,
     ["Le transport vers le client", "La gestion des flux du client vers l'entreprise", "Un Incoterm", "Le stockage en hauteur"], [1],
     "Elle couvre retours, produits défectueux et fin de vie des produits."),
    ("single", "De quel délai dispose en général un consommateur pour se rétracter d'un achat à distance ?", None,
     ["7 jours", "14 jours", "30 jours", "1 an"], [1],
     "Le délai court en général à partir de la réception du produit, sauf exceptions."),
    ("single", "Que faire des motifs de retour ?", None,
     ["Les ignorer", "Les analyser pour corriger leurs causes", "Les publier", "Les supprimer"], [1],
     "Par exemple, corriger des photos trompeuses réduit les retours."),
    ("single", "Que prévoit la loi AGEC pour les invendus non alimentaires ?", None,
     ["Leur destruction", "L'interdiction de les détruire : réemploi, don ou recyclage", "Leur stockage illimité", "Rien"], [1],
     "La loi anti-gaspillage pour une économie circulaire encadre leur devenir."),
    ("single", "Que mesure le taux de service (OTIF) ?", None,
     ["Le chiffre d'affaires", "Les commandes livrées complètes et à temps", "Le nombre de salariés", "Le stock dormant"], [1],
     "C'est l'indicateur central de la qualité de service."),
    ("single", "Coûts logistiques 54 000 €, 9 000 commandes : quel coût par commande ?", None,
     ["5 €", "6 €", "9 €", "54 €"], [1],
     "54 000 / 9 000 = 6 € par commande."),
    ("multiple", "Quels sont des indicateurs logistiques ?", None,
     ["Taux de rupture", "Lignes préparées par heure", "Taux de casse", "Nombre d'abonnés Instagram"], [0, 1, 2],
     "Les KPI couvrent service, stocks, coûts, productivité et environnement."),
    ("single", "Que déclenche un indicateur en rouge dans le tableau de bord ?", None,
     ["Rien", "Une analyse de cause et une action avec un responsable et une échéance", "Une sanction", "La suppression de l'indicateur"], [1],
     "Chaque écart significatif doit conduire à une action concrète."),
    ("single", "Stock global élevé et ruptures fréquentes en même temps révèlent souvent :", None,
     ["Un stock bien géré", "Un stock mal réparti entre articles lents et best-sellers", "Trop de clients", "Un problème de TVA"], [1],
     "La classification ABC et des stocks de sécurité adaptés corrigent cette situation."),
    ("single", "Quel indicateur environnemental une logistique peut-elle suivre ?", None,
     ["Le nombre de réunions", "Les émissions de CO₂ par colis", "Le prix des actions", "Le nombre de fournisseurs"], [1],
     "Les transporteurs fournissent souvent ces données."),
]

MODULES = [
    {"position": 1, "title": "Supply chain et approvisionnement", "status": "published",
     "description": "Flux et acteurs, prévision de la demande, achats et approvisionnement.",
     "lessons": [
         ("supply-chain", "Qu'est-ce que la supply chain ?", "Flux, acteurs, enjeux.", M1_L1, 20),
         ("prevision", "Prévoir la demande", "Moyenne mobile, saisonnalité, erreur.", M1_L2, 25),
         ("achats", "Achats et approvisionnement", "Fournisseurs, délais, cycle de commande.", M1_L3, 25),
     ], "quiz": ("Quiz — Supply chain et approvisionnement", QUIZ_M1)},
    {"position": 2, "title": "Gérer les stocks", "status": "published",
     "description": "Types de stock, ABC, point de commande et inventaires.",
     "lessons": [
         ("stocks", "Pourquoi et comment stocker", "Coût de possession, ABC, rotation.", M2_L1, 25),
         ("reapprovisionnement", "Quand et combien commander", "Stock de sécurité, point de commande, Wilson.", M2_L2, 30),
         ("inventaire", "Inventaire et fiabilité", "Inventaire annuel et tournant.", M2_L3, 20),
     ], "quiz": ("Quiz — Gérer les stocks", QUIZ_M2)},
    {"position": 3, "title": "L'entrepôt", "status": "published",
     "description": "Organisation, préparation des commandes et externalisation.",
     "lessons": [
         ("entrepot", "Organiser l'entrepôt", "Zones, réception, adressage, sécurité.", M3_L1, 25),
         ("preparation", "Préparer les commandes", "Méthodes, qualité, emballage.", M3_L2, 25),
         ("externalisation", "Externaliser la logistique", "3PL, coûts, contrat, SLA.", M3_L3, 20),
     ], "quiz": ("Quiz — L'entrepôt", QUIZ_M3)},
    {"position": 4, "title": "Transport et livraison", "status": "published",
     "description": "Modes de transport, dernier kilomètre et international.",
     "lessons": [
         ("transport", "Choisir un mode de transport", "Modes, routier, coûts, responsabilité.", M4_L1, 25),
         ("dernier-kilometre", "Le dernier kilomètre", "Options, promesse, suivi, durabilité.", M4_L2, 20),
         ("international", "La logistique internationale", "Incoterms, douane, documents.", M4_L3, 25),
     ], "quiz": ("Quiz — Transport et livraison", QUIZ_M4)},
    {"position": 5, "title": "Retours et performance", "status": "published",
     "description": "Logistique inverse, indicateurs et mini-projet.",
     "lessons": [
         ("retours", "La logistique des retours", "Rétractation, motifs, valorisation.", M5_L1, 20),
         ("kpi", "Mesurer la performance", "Service, stocks, coûts, tableau de bord.", M5_L2, 25),
         ("mini-projet", "Mini-projet : diagnostic logistique", "Analyser et améliorer.", M5_L3, 40),
     ], "quiz": ("Quiz — Retours et performance", QUIZ_M5)},
]
