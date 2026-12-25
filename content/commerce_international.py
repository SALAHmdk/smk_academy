"""Contenu de la formation « Import-export : les bases » (SMK Academy).

Fil rouge : Amina dirige « Atlas Saveurs », PME de Marseille qui importe des épices et de l'huile d'argan
du Maroc et exporte des tapenades provençales vers le Canada et les États-Unis. Les règles douanières,
taux et accords évoluent : la formation renvoie vers douane.gouv.fr, Team France Export et les textes
officiels de la Chambre de commerce internationale (Incoterms 2020).
`scripts/build_seed.py --content commerce_international --json` produit content/build/commerce-international.json.
"""

COURSE = {
    "slug": "commerce-international",
    "title": "Import-export : les bases",
    "subtitle": "Vendre et acheter à l'international.",
    "description": (
        "Découvrez les fondamentaux du commerce international : choisir ses marchés, trouver des "
        "partenaires, négocier un contrat, choisir un Incoterm, organiser le transport, accomplir les "
        "formalités douanières, sécuriser les paiements et gérer le risque de change. Vous suivez Amina, "
        "dirigeante d'une PME qui importe et exporte des produits alimentaires. Chaque leçon propose des "
        "exercices corrigés et chaque module se termine par un quiz noté sur 20."
    ),
    "category": "Business et entrepreneuriat",
    "category_slug": "business-entrepreneuriat",
    "topic": "Import-export",
    "cover_label": "Export",
    "level": "debutant",
    "duration_minutes": 360,
    "objectives": [
        "Choisir un marché et un mode d'accès à l'international",
        "Négocier et rédiger les éléments clés d'un contrat international",
        "Choisir un Incoterm et organiser le transport",
        "Préparer une opération douanière",
        "Sécuriser un paiement international et gérer le risque de change",
    ],
    "prerequisites": ["Aucun prérequis"],
    "status": "published",
    "is_premium": True,
    "position": 82,
}

M1_L1 = r"""
## Pourquoi aller à l'international ?

Le commerce international permet à une entreprise de **vendre** sur de nouveaux marchés (export) ou d'**acheter** des produits introuvables ou moins chers ailleurs (import). Atlas Saveurs fait les deux : elle importe des épices et de l'huile d'argan du Maroc, et exporte ses tapenades au Canada et aux États-Unis.

## Les motivations

- **Croissance** : élargir sa clientèle au-delà d'un marché national saturé.
- **Diversification des risques** : ne pas dépendre d'un seul pays ou d'une seule saison.
- **Accès à des produits** ou à des matières premières (l'huile d'argan ne se produit qu'au Maroc).
- **Compétitivité** : coûts d'achat, économies d'échelle.
- **Image** : une marque présente à l'international gagne en crédibilité.

## Les difficultés

| Difficulté | Exemple |
|---|---|
| Distance et délais | Plusieurs semaines de transport maritime |
| Réglementations | Normes sanitaires, étiquetage, douane |
| Langue et culture | Habitudes de négociation, goûts différents |
| Paiement | Risque d'impayé avec un client lointain |
| Change | Facturation en dollars, variation du cours |
| Juridique | Quelle loi s'applique en cas de litige ? |

Ces risques se gèrent avec méthode : c'est l'objet de cette formation.

## Le vocabulaire de base

- **Exportation** : vente de biens ou de services à l'étranger.
- **Importation** : achat de biens ou de services à l'étranger.
- **Échanges intracommunautaires** : entre pays de l'Union européenne, avec libre circulation des marchandises et sans dédouanement. On parle de **livraisons** et d'**acquisitions intracommunautaires** plutôt que d'export et d'import.
- **Pays tiers** : pays hors de l'Union européenne (Maroc, Canada, États-Unis, Royaume-Uni depuis le Brexit). Les échanges y sont soumis à des **formalités douanières**.

## Les acteurs qui accompagnent

- **Team France Export** (réunissant Business France, les CCI et les régions) : informations sur les marchés, conseillers, salons, prospection.
- **Bpifrance** : financements et assurances export.
- La **douane** : conseil aux entreprises, statuts et procédures simplifiées.
- Les **chambres de commerce** françaises à l'étranger.
- Les **transitaires** et **représentants en douane**.
- Les **banques** : paiements internationaux, couverture de change.

## À retenir

- L'international apporte croissance, diversification, accès à des produits et compétitivité.
- Il comporte des difficultés : délais, réglementations, culture, paiement, change, droit.
- Les échanges intra-UE circulent librement ; ceux avec les pays tiers passent par la douane.
- Team France Export, Bpifrance, la douane, les banques et les transitaires accompagnent les entreprises.

## Exercices

### Exercice 1 — Intra-UE ou pays tiers ?

Pour chaque opération d'Atlas Saveurs, indiquez s'il s'agit d'un échange intracommunautaire ou avec un pays tiers : (a) vente de tapenade à un épicier belge ; (b) achat d'épices au Maroc ; (c) vente à un distributeur canadien ; (d) vente à un client de Londres.

```solution-text
(a) Échange intracommunautaire (livraison intracommunautaire) : pas de dédouanement.
(b) Importation depuis un pays tiers : formalités douanières à l'import.
(c) Exportation vers un pays tiers : formalités à l'export et à l'import au Canada.
(d) Exportation vers un pays tiers : depuis le Brexit, le Royaume-Uni est hors de l'Union européenne.
```
"""

M1_L2 = r"""
## Choisir ses marchés

On ne peut pas attaquer tous les pays à la fois. Choisir ses **marchés cibles** demande une démarche structurée.

## Les étapes de la sélection

1. **Présélection** : une liste de pays à partir de critères généraux (taille du marché, proximité, langue, accords commerciaux, présence de la diaspora, stabilité).
2. **Analyse approfondie** de quelques pays : demande, concurrence, prix, réglementations, circuits de distribution.
3. **Choix** d'un ou deux marchés prioritaires, avec un plan d'action.

## Les critères d'analyse

| Critère | Questions pour la tapenade d'Atlas Saveurs |
|---|---|
| Demande | Les consommateurs connaissent-ils la cuisine méditerranéenne ? Le marché croît-il ? |
| Concurrence | Qui vend déjà des tapenades ? À quel prix ? |
| Accès | Droits de douane, normes sanitaires, étiquetage obligatoire |
| Distribution | Épiceries fines, grande distribution, vente en ligne ? |
| Risque | Stabilité politique et économique, risque de change, risque d'impayé |
| Coûts | Transport, adaptation du produit, marketing |
| Proximité | Langue, culture, fuseau horaire |

Le Canada attire Amina : forte demande pour les produits fins, une province francophone (le Québec), un accord commercial entre l'Union européenne et le Canada (CETA) qui supprime la plupart des droits de douane sur ses produits, sous réserve des règles d'origine.

## Les sources d'information

- Les **fiches pays** et études de marché de Team France Export.
- Les bases de données douanières (droits de douane par produit et par pays, comme la base Access2Markets de la Commission européenne).
- Les **statistiques** du commerce extérieur.
- Les **salons** professionnels internationaux (alimentation, gastronomie).
- Les **rencontres** avec des importateurs, les ambassades et les chambres de commerce.

## Tester le marché

Avant d'investir fortement, Amina teste : participation à un salon à Montréal, envoi d'échantillons à des importateurs, vente en ligne sur une place de marché locale. Les retours guident ses décisions (adaptation de la recette, du conditionnement, du prix).

## Adapter l'offre

Exporter demande souvent d'adapter le produit :

- **étiquetage** dans la langue du pays (au Canada, en anglais et en français) et selon ses règles (ingrédients, allergènes, tableau nutritionnel) ;
- **normes** sanitaires et réglementaires ;
- **goûts** et habitudes de consommation ;
- **conditionnement** (formats) ;
- **prix**, en intégrant transport, droits, marges des intermédiaires.

## À retenir

- On présélectionne des pays, on en analyse quelques-uns en profondeur, puis on choisit un ou deux marchés prioritaires.
- Critères : demande, concurrence, accès, distribution, risque, coûts et proximité.
- Team France Export, bases douanières, statistiques et salons informent sur les marchés.
- On teste avant d'investir et on adapte l'offre : étiquetage, normes, goûts, prix.

## Exercices

### Exercice 1 — Comparer deux marchés

Amina hésite entre le Japon et le Canada pour sa tapenade. Citez deux arguments en faveur de chaque pays et un point de vigilance commun.

```solution-text
Canada : un accord commercial avec l'UE (CETA) réduit les droits de douane ; une partie du pays est
francophone, ce qui facilite les échanges et l'étiquetage.
Japon : un fort intérêt pour la gastronomie française haut de gamme ; un accord de partenariat économique
entre l'UE et le Japon facilite aussi l'accès.
Point de vigilance commun : respecter les normes sanitaires et les règles d'étiquetage du pays, et
intégrer dans le prix les coûts de transport et les marges des intermédiaires.
```
"""

M1_L3 = r"""
## Les modes d'accès aux marchés étrangers

Une fois le marché choisi, il faut décider **comment** y vendre. Le choix dépend des moyens de l'entreprise, du niveau de contrôle souhaité et du risque accepté.

## L'exportation directe

L'entreprise vend **elle-même** aux clients étrangers, sans intermédiaire dans le pays :

- vente à des **distributeurs** ou **importateurs** qui achètent et revendent ;
- vente directe à des **clients professionnels** (restaurants, épiceries) ;
- vente en ligne aux **consommateurs** (e-commerce transfrontalier).

Elle garde le contrôle et la marge, mais doit tout gérer : prospection, logistique, paiement, service.

## Les intermédiaires

| Intermédiaire | Rôle | Rémunération |
|---|---|---|
| **Agent commercial** | Prospecte et négocie au nom de l'entreprise, sans acheter les produits | Commission sur les ventes |
| **Importateur-distributeur** | Achète les produits, les stocke et les revend sur son marché | Sa marge de revente |
| **Société de commerce international** | Achète en France pour revendre à l'étranger | Sa marge |
| **Portage** | Une grande entreprise implantée accueille une PME dans son réseau | Forfait ou commission |

Atlas Saveurs choisit un **importateur-distributeur** au Québec : il connaît les circuits de distribution, gère le dédouanement à l'import et le stock local. En contrepartie, Amina perd une partie de la marge et du contrôle sur le prix final.

## L'implantation

À un stade plus avancé, l'entreprise peut s'implanter :

- **bureau de représentation** ;
- **filiale commerciale** (société de droit local détenue par l'entreprise) ;
- **coentreprise** (joint-venture) avec un partenaire local ;
- **filiale de production**.

L'implantation offre plus de contrôle mais exige des investissements importants et expose à davantage de risques.

## Les formes contractuelles

- La **licence** : un partenaire étranger fabrique et vend sous la marque, en payant des redevances.
- La **franchise** : transfert d'un concept complet (marque, savoir-faire, assistance).

## Trouver et choisir un partenaire

Pour trouver un distributeur, Amina utilise les salons, les mises en relation de Team France Export, les annuaires professionnels et les recommandations. Avant de s'engager, elle vérifie :

- la **réputation** et la **solidité financière** du partenaire (rapports de solvabilité) ;
- son **réseau** et ses autres marques (pas de concurrent direct) ;
- sa **motivation** et ses moyens (équipe commerciale, entrepôt) ;
- ses **références** auprès d'autres fournisseurs.

Le contrat de distribution précise notamment le territoire, l'exclusivité éventuelle, les objectifs, les prix, la durée et les conditions de résiliation.

## À retenir

- Exportation directe, intermédiaires ou implantation : le choix dépend des moyens, du contrôle et du risque.
- L'agent commercial vend au nom de l'entreprise contre commission ; l'importateur achète et revend.
- L'implantation (filiale, coentreprise) offre du contrôle au prix d'investissements importants.
- Le partenaire se choisit après vérification de sa solidité, de son réseau et de ses références.

## Exercices

### Exercice 1 — Agent ou distributeur ?

Amina veut vendre aux États-Unis, mais ne veut pas gérer de stock sur place ni le dédouanement à l'import. Faut-il un agent commercial ou un importateur-distributeur ? Justifiez.

```solution-text
Un importateur-distributeur : il achète les produits, gère le dédouanement à l'import, le stockage et la
distribution locale. L'agent commercial, lui, se contente de trouver des clients et de négocier en son
nom : Atlas Saveurs resterait vendeuse et devrait organiser elle-même la livraison et les formalités
pour chaque client. En contrepartie, Amina accepte une marge plus faible et moins de contrôle sur le
prix final.
```
"""

M2_L1 = r"""
## Négocier à l'international

La négociation internationale ajoute aux enjeux habituels (prix, quantités, délais) des différences de **culture**, de **langue** et de **pratiques commerciales**.

## Les différences culturelles

Les cultures n'abordent pas la négociation de la même façon :

- **le rapport au temps** : certaines cultures privilégient la ponctualité et l'efficacité, d'autres la construction d'une relation avant d'aborder les affaires ;
- **la communication** : directe (on dit les choses explicitement) ou indirecte (le contexte, les non-dits comptent beaucoup) ;
- **la décision** : individuelle et rapide, ou collective et plus lente ;
- **la relation** : un contrat détaillé fait foi, ou la confiance personnelle prime.

Ces tendances sont des **repères**, pas des stéréotypes : chaque interlocuteur est unique. Amina se renseigne sur les usages de ses partenaires et observe plutôt que de supposer.

## Préparer la négociation

```text
1. Objectifs : prix cible et prix plancher, volumes, délais, exclusivité
2. Informations sur le partenaire : son marché, ses contraintes, ses autres fournisseurs
3. Marges de manœuvre : ce que l'on peut concéder (délai de paiement, emballage) et en échange de quoi
4. Alternative : quelle solution si l'accord échoue (un autre distributeur) ?
5. Aspects pratiques : langue, interprète, fuseau horaire, documents à envoyer à l'avance
```

## Le prix export

Le prix proposé doit intégrer tous les coûts jusqu'au point de livraison convenu (l'Incoterm, module 3) :

```text
Prix de revient départ usine d'un pot de tapenade      2,40 €
+ emballage export et étiquetage bilingue              0,20 €
+ transport jusqu'au port et formalités export         0,15 €
= Coût FCA Marseille                                    2,75 €
+ marge d'Atlas Saveurs                                 0,85 €
= Prix de vente FCA Marseille                           3,60 €
```

Il faut aussi anticiper les coûts supportés par l'importateur (fret, droits, sa marge, celle du détaillant) pour vérifier que le **prix final en rayon** reste compétitif.

## La langue des échanges

L'anglais est souvent la langue commune des affaires. Les documents contractuels gagnent à être rédigés dans une langue maîtrisée par les deux parties, en précisant quelle version fait foi en cas de divergence. Un interprète professionnel est utile pour les négociations importantes.

## Les conditions générales de vente

Les **conditions générales de vente** (CGV) export précisent les règles applicables à toutes les commandes : prix et Incoterm, délais, modalités de paiement, réserve de propriété, garanties, droit applicable, juridiction compétente. Amina les envoie à ses clients avant toute commande et les fait accepter.

## À retenir

- La négociation internationale ajoute des différences de culture, de langue et de pratiques.
- Les repères culturels aident, sans remplacer l'observation de chaque interlocuteur.
- On prépare objectifs, informations, marges de manœuvre, alternative et aspects pratiques.
- Le prix export intègre tous les coûts jusqu'au point de livraison ; les CGV fixent les règles.

## Exercices

### Exercice 1 — Calculer un prix export

Le prix de revient départ usine d'un bocal d'huile d'olive aromatisée est de 4,10 €. L'emballage export coûte 0,30 €, l'acheminement au port et les formalités 0,25 €. Amina veut une marge de 25 % du prix de vente. Calculez le prix de vente.

```solution-text
Coût au port = 4,10 + 0,30 + 0,25 = 4,65 €.
Prix de vente = 4,65 / (1 - 0,25) = 4,65 / 0,75 = 6,20 €.
Amina vérifie ensuite que le prix final en rayon dans le pays reste compétitif après fret, droits et
marges des intermédiaires.
```
"""

M2_L2 = r"""
## Le contrat de vente international

Le **contrat de vente international** formalise l'accord entre le vendeur et l'acheteur. Il peut être un document unique ou résulter de l'offre (facture pro forma), de la commande et des CGV acceptées.

## La facture pro forma

La **facture pro forma** est une offre détaillée envoyée avant la commande : produits, quantités, prix, Incoterm, délais, conditions de paiement, validité de l'offre. Elle permet à l'acheteur d'obtenir des autorisations d'importation ou d'ouvrir un crédit documentaire. Elle n'a pas de valeur comptable.

## Les clauses essentielles

| Clause | Contenu |
|---|---|
| Parties | Identité complète du vendeur et de l'acheteur |
| Produits | Description précise, qualité, normes, quantités, tolérances |
| Prix | Montant, devise, révision éventuelle |
| Incoterm | Règle de livraison et lieu précis (par exemple « FCA Marseille, Incoterms 2020 ») |
| Livraison | Délai, modalités |
| Paiement | Moyen, échéance, garanties |
| Transfert de propriété | Réserve de propriété jusqu'au paiement complet |
| Garanties et responsabilité | Conformité, défauts, limitation de responsabilité |
| Force majeure | Événements exonérant les parties (catastrophe, guerre, épidémie) |
| Droit applicable | Quelle loi régit le contrat |
| Règlement des litiges | Tribunal compétent ou arbitrage, médiation préalable |

## Le droit applicable

En l'absence de choix, déterminer la loi applicable est complexe. La **Convention de Vienne** de 1980 sur la vente internationale de marchandises (CVIM) s'applique automatiquement aux ventes entre entreprises de pays signataires (dont la France, le Canada et les États-Unis), sauf si les parties l'excluent. Elle fixe des règles sur la formation du contrat, les obligations des parties et les remèdes en cas d'inexécution. Amina choisit d'appliquer la CVIM, complétée par le droit français.

## Le règlement des litiges

- La **juridiction compétente** : les tribunaux d'un pays désigné (Marseille, par exemple). Encore faut-il qu'un jugement puisse être exécuté dans le pays du débiteur.
- L'**arbitrage** : un tribunal arbitral privé (par exemple celui de la Chambre de commerce internationale) rend une sentence, plus facilement reconnue à l'étranger grâce à la Convention de New York de 1958. Plus coûteux, il convient aux contrats importants.
- La **médiation** préalable, plus rapide et moins chère, peut éviter le contentieux.

## La protection de la propriété intellectuelle

Avant d'exporter, Amina vérifie que sa **marque** est protégée dans les pays visés : une marque déposée en France ne protège qu'en France. Elle peut étendre sa protection via une **marque de l'Union européenne** ou une demande internationale (système de Madrid, géré par l'OMPI), en désignant les pays souhaités.

## À retenir

- Le contrat de vente formalise l'accord ; la facture pro forma est une offre préalable détaillée.
- Clauses essentielles : produits, prix, Incoterm, livraison, paiement, réserve de propriété, force majeure, droit et litiges.
- La Convention de Vienne s'applique entre pays signataires sauf exclusion.
- Tribunaux, arbitrage ou médiation ; la marque doit être protégée dans chaque marché visé.

## Exercices

### Exercice 1 — Rédiger des clauses

Rédigez en une phrase chacune les clauses Incoterm, paiement et règlement des litiges d'un contrat entre Atlas Saveurs et son distributeur québécois.

```solution-text
Incoterm : « Les marchandises sont livrées FCA Marseille, entrepôt du transitaire désigné par l'acheteur,
Incoterms 2020. »
Paiement : « Le prix est payable en euros, 30 % à la commande par virement et le solde à 60 jours date de
facture ; les marchandises restent la propriété du vendeur jusqu'au paiement complet. »
Litiges : « Les parties recherchent d'abord une solution amiable par médiation ; à défaut, le litige est
soumis à l'arbitrage selon le règlement de la Chambre de commerce internationale, à Paris, en français. »
```
"""

M2_L3 = r"""
## Les Incoterms

Les **Incoterms** (International Commercial Terms) sont des règles publiées par la **Chambre de commerce internationale** (CCI). La version en vigueur est **Incoterms 2020**. Ils définissent, entre vendeur et acheteur :

- **le point de livraison** et donc le **transfert des risques** ;
- **la répartition des frais** (transport, assurance, chargement, déchargement) ;
- **la répartition des formalités** (dédouanement export et import).

Ils ne règlent **pas** le transfert de propriété, le paiement ou le prix, qui relèvent du contrat. Un Incoterm s'écrit toujours avec un **lieu précis** et la version : « FCA Marseille, entrepôt X, Incoterms 2020 ».

## Les onze Incoterms 2020

**Pour tous modes de transport :**

| Incoterm | Le vendeur… |
|---|---|
| **EXW** Ex Works (à l'usine) | met la marchandise à disposition dans ses locaux, non chargée ; l'acheteur fait tout, y compris l'export |
| **FCA** Free Carrier (franco transporteur) | remet la marchandise dédouanée à l'export au transporteur de l'acheteur, au lieu convenu |
| **CPT** Carriage Paid To (port payé jusqu'à) | paie le transport principal, mais le risque passe à l'acheteur dès la remise au premier transporteur |
| **CIP** Carriage and Insurance Paid To | comme CPT, et souscrit une assurance couvrant largement la marchandise |
| **DAP** Delivered At Place (rendu au lieu de destination) | livre au lieu convenu, prêt à être déchargé, non dédouané à l'import |
| **DPU** Delivered at Place Unloaded (rendu au lieu de destination déchargé) | livre et décharge au lieu convenu |
| **DDP** Delivered Duty Paid (rendu droits acquittés) | livre au lieu convenu en payant les droits et taxes à l'import |

**Pour le transport maritime et fluvial uniquement :**

| Incoterm | Le vendeur… |
|---|---|
| **FAS** Free Alongside Ship | livre le long du navire au port de départ |
| **FOB** Free On Board | livre à bord du navire au port de départ |
| **CFR** Cost and Freight | paie le fret jusqu'au port d'arrivée ; le risque passe à l'acheteur au chargement |
| **CIF** Cost, Insurance and Freight | comme CFR, avec une assurance minimale |

## Le piège des Incoterms « C »

Avec CPT, CIP, CFR et CIF, le vendeur **paie** le transport principal, mais le **risque** est transféré à l'acheteur **au départ**. Si la marchandise est perdue en mer, c'est l'acheteur qui supporte la perte (d'où l'assurance). Il y a deux points critiques : le lieu de transfert des risques et le lieu jusqu'où le transport est payé.

## Bien choisir

- **EXW** semble simple pour le vendeur, mais l'acheteur étranger doit réaliser le dédouanement export en France, ce qui pose souvent problème : **FCA** est généralement préférable.
- **FOB** et **CIF** sont adaptés au **vrac** et aux marchandises chargées directement sur le navire ; pour les **conteneurs**, remis au terminal avant le chargement, **FCA**, **CPT** ou **CIP** sont plus cohérents.
- **DDP** oblige le vendeur à dédouaner à l'import dans le pays de l'acheteur, ce qui suppose de maîtriser sa réglementation et sa fiscalité : à manier avec prudence.

Pour ses exportations, Amina vend en **FCA Marseille** à son distributeur québécois, qui organise le transport. Pour ses importations du Maroc, elle achète en **FCA Agadir** et choisit elle-même son transitaire.

## À retenir

- Les Incoterms 2020 répartissent risques, frais et formalités ; ils ne règlent ni la propriété ni le paiement.
- Toujours indiquer un lieu précis et la version (Incoterms 2020).
- Sept règles pour tous modes ; FAS, FOB, CFR et CIF pour le maritime uniquement.
- Avec les Incoterms « C », le vendeur paie le transport mais le risque passe au départ ; FCA est souvent préférable à EXW.

## Exercices

### Exercice 1 — Identifier frais et risques

Atlas Saveurs vend en CIP Montréal. Qui paie le transport principal ? Qui paie l'assurance ? Qui supporte le risque pendant le transport ? Qui dédouane à l'import ?

```solution-text
Le vendeur (Atlas Saveurs) paie le transport principal jusqu'à Montréal et souscrit l'assurance.
Le risque passe à l'acheteur dès la remise de la marchandise au premier transporteur en France :
l'acheteur supporte le risque pendant le transport, mais il est couvert par l'assurance prise par le
vendeur à son profit.
L'acheteur réalise et paie le dédouanement à l'import au Canada.
```
"""

M3_L1 = r"""
## Organiser le transport international

Le transport international se choisit selon la **nature** des produits, leur **valeur**, le **volume**, le **délai** souhaité, le **coût** et les contraintes particulières (produits alimentaires, température).

## Les modes et leurs usages

| Mode | Délai Marseille → Montréal (ordre de grandeur) | Usage pour Atlas Saveurs |
|---|---|---|
| Maritime en conteneur | 2 à 3 semaines | Envois réguliers de palettes de tapenade |
| Aérien | 1 à 3 jours | Échantillons, commandes urgentes de petite taille |
| Routier | — | Envois vers l'Europe, pré et post-acheminement |
| Messagerie express | Quelques jours | Colis de vente en ligne |

Pour le Maroc, Amina utilise le **transport routier** (camions sur ferry) ou le **maritime** en conteneur depuis Agadir ou Casablanca.

## Le conteneur

Le **conteneur** standardisé (20 ou 40 pieds) est la base du transport maritime :

- **FCL** (Full Container Load) : un conteneur complet pour un seul chargeur, économique au-delà d'un certain volume ;
- **LCL** (Less than Container Load) : groupage, les marchandises de plusieurs chargeurs partagent un conteneur ; adapté aux petits volumes, mais plus de manipulations et de délais.
- Le **conteneur frigorifique** (reefer) pour les produits sensibles à la température.

## Le transitaire

Le **transitaire** (ou commissionnaire de transport) organise le transport de bout en bout : réservation chez les compagnies, pré et post-acheminement, groupage, documents, souvent dédouanement. Il est l'interlocuteur clé d'une PME. Amina compare les offres de plusieurs transitaires (prix, délais, services, réactivité) et en sélectionne un de confiance.

## Le coût du transport maritime

Le prix comprend le **fret** de base et de nombreux frais additionnels : surcharge carburant (BAF), frais de manutention au terminal (THC), frais de documents, éventuellement des surcharges de congestion ou de pointe. Les taux de fret maritime peuvent varier fortement selon la conjoncture. On demande toujours une cotation détaillée, « tout compris » jusqu'au point convenu.

## Les documents de transport

- Le **connaissement maritime** (bill of lading, B/L) : il prouve la prise en charge par le transporteur, constitue le contrat de transport et, sous sa forme négociable, représente la marchandise (celui qui le détient peut en prendre livraison).
- La **lettre de transport aérien** (LTA, air waybill).
- La **lettre de voiture CMR** pour le transport routier international.

## L'assurance transport

La responsabilité des transporteurs est **limitée** par les conventions internationales, souvent bien en deçà de la valeur des marchandises, et exclue dans certains cas. Une **assurance ad valorem** (sur la valeur) couvre la marchandise contre la perte et les dommages. Selon l'Incoterm, c'est le vendeur ou l'acheteur qui a intérêt à s'assurer.

## Le conditionnement export

L'emballage doit résister à de longs trajets, aux manutentions et aux variations de température et d'humidité. Les palettes en bois doivent respecter la norme internationale NIMP 15 (traitement contre les parasites) pour de nombreux pays.

## À retenir

- Le mode de transport dépend de la nature, de la valeur, du volume, du délai et du coût.
- Conteneur complet (FCL) ou groupage (LCL) ; conteneur frigorifique pour les produits sensibles.
- Le transitaire organise le transport ; on demande des cotations détaillées tout compris.
- Connaissement, LTA, CMR ; une assurance ad valorem complète la responsabilité limitée des transporteurs.

## Exercices

### Exercice 1 — Choisir une solution de transport

Amina doit envoyer (a) 10 palettes de tapenade à Montréal sans urgence ; (b) 2 cartons d'échantillons pour un salon à Toronto dans une semaine ; (c) une palette d'épices depuis Agadir. Proposez une solution pour chacun.

```solution-text
(a) Maritime : en groupage (LCL) ou en conteneur complet selon le volume et le coût comparé ; 10 palettes
    peuvent justifier un conteneur 20 pieds complet.
(b) Messagerie express aérienne, compatible avec le délai d'une semaine.
(c) Groupage routier (camion sur ferry) ou maritime en groupage, organisé par le transitaire.
```
"""

M3_L2 = r"""
## Les formalités douanières

Les marchandises échangées avec des **pays tiers** doivent être **déclarées** à la douane, à l'export comme à l'import. La douane contrôle, perçoit les droits et taxes, et applique les réglementations (sanitaires, sécurité, sanctions internationales).

## Les trois éléments de la déclaration

Toute déclaration en douane repose sur trois éléments fondamentaux qui déterminent les droits et les règles applicables :

1. **L'espèce tarifaire** : le classement de la marchandise dans la **nomenclature** douanière (code SH à 6 chiffres, harmonisé mondialement, complété jusqu'à 8 chiffres dans la nomenclature combinée de l'UE et 10 dans le tarif intégré TARIC). Exemple : l'huile d'argan et la tapenade ont chacune leur code.
2. **L'origine** : le pays où la marchandise a été obtenue ou a subi sa dernière transformation substantielle. Elle détermine l'éventuel droit préférentiel.
3. **La valeur en douane** : en général la valeur transactionnelle (prix payé), ajustée selon l'Incoterm (on ajoute notamment le transport et l'assurance jusqu'à la frontière de l'Union pour les importations).

Une erreur sur l'un de ces éléments peut entraîner des droits erronés et des sanctions. En cas de doute sur le classement, l'entreprise peut demander à la douane un **renseignement tarifaire contraignant** (RTC).

## Les droits et taxes à l'importation

```text
Importation d'épices du Maroc (exemple chiffré fictif)
Valeur de la marchandise : 10 000 €
+ fret et assurance jusqu'à Marseille : 600 €
= Valeur en douane : 10 600 €
Droits de douane : 0 % (accord préférentiel UE-Maroc, origine marocaine prouvée)
TVA à l'importation : 5,5 % (taux réduit applicable aux produits alimentaires) x (valeur en douane
+ droits) = 583 €
```

En France, la **TVA à l'importation** est autoliquidée sur la déclaration de TVA de l'entreprise (elle la déclare et la déduit en même temps, sans décaissement), un mécanisme généralisé depuis 2022.

## Les formalités à l'export

À l'export, l'entreprise dépose une **déclaration d'exportation** (souvent via son représentant en douane). Elle obtient la preuve de sortie de l'Union, qui justifie l'**exonération de TVA** sur la vente. Elle fournit à son client les documents nécessaires à l'importation dans son pays (facture, certificat d'origine, certificats sanitaires).

## Le numéro EORI

Toute entreprise qui réalise des opérations douanières dans l'Union européenne doit disposer d'un **numéro EORI**, demandé gratuitement auprès de la douane.

## Le représentant en douane

La plupart des PME confient leurs déclarations à un **représentant en douane enregistré** (souvent leur transitaire). L'entreprise reste toutefois responsable de l'exactitude des informations fournies (classement, origine, valeur). Amina garde une copie de chaque déclaration et des justificatifs, car la douane peut contrôler a posteriori pendant plusieurs années.

## Les procédures simplifiées

La douane propose des statuts et procédures qui facilitent les opérations : le statut d'**opérateur économique agréé** (OEA), qui reconnaît la fiabilité de l'entreprise, ou des régimes particuliers (entrepôt sous douane, perfectionnement actif) qui suspendent les droits. Les conseillers aux entreprises de la douane accompagnent gratuitement les PME.

## À retenir

- Les échanges avec les pays tiers sont déclarés à la douane, à l'export comme à l'import.
- Espèce tarifaire, origine et valeur en douane déterminent les droits et les règles.
- À l'import : droits de douane et TVA à l'importation (autoliquidée en France) ; à l'export : preuve de sortie et exonération de TVA.
- Numéro EORI obligatoire ; le représentant en douane agit pour l'entreprise, qui reste responsable.

## Exercices

### Exercice 1 — Calculer une valeur en douane

Amina importe pour 8 000 € d'huile d'argan achetée FCA Agadir. Le transport jusqu'à Marseille coûte 450 € et l'assurance 50 €. Le droit de douane applicable est de 0 % grâce à l'origine marocaine, la TVA de 5,5 %. Calculez la valeur en douane et la TVA à l'importation.

```solution-text
Valeur en douane = 8 000 + 450 + 50 = 8 500 €.
Droits de douane = 0 €.
TVA à l'importation = 8 500 x 5,5 % = 467,50 €, autoliquidée sur la déclaration de TVA d'Atlas Saveurs.
(Les taux réels se vérifient dans le tarif douanier et les règles de TVA en vigueur.)
```
"""

M3_L3 = r"""
## L'origine des marchandises

L'**origine** d'une marchandise n'est pas le pays d'où elle est expédiée, mais celui où elle a été **entièrement obtenue** ou a subi sa **dernière transformation substantielle**. Elle joue un rôle essentiel dans le commerce international.

## Origine préférentielle et non préférentielle

- L'**origine préférentielle** permet de bénéficier de **droits de douane réduits ou nuls** dans le cadre d'un **accord commercial** entre l'Union européenne et un pays partenaire (Maroc, Canada avec le CETA, Japon, Corée…). Chaque accord fixe ses propres **règles d'origine**, souvent par produit.
- L'**origine non préférentielle** sert à appliquer les mesures de politique commerciale (droits antidumping, quotas, embargos) et le marquage d'origine (« Made in »).

## Les règles d'origine

Pour qu'un produit soit considéré comme originaire, il doit respecter les règles de l'accord, par exemple :

- **produit entièrement obtenu** dans le pays (épices récoltées au Maroc) ;
- **transformation suffisante** : changement de position tarifaire, valeur ajoutée locale minimale, ou opération précise définie par la règle.

La tapenade d'Atlas Saveurs est fabriquée en Provence avec des olives françaises et espagnoles : elle est originaire de l'Union européenne au sens du CETA si la règle d'origine applicable à son code est respectée. Amina vérifie la règle sur la base de données de la Commission européenne.

## Prouver l'origine

La preuve d'origine dépend de l'accord :

- une **déclaration d'origine** (ou attestation) établie par l'exportateur sur la facture, souvent après enregistrement dans le système des **exportateurs enregistrés** (REX) de l'Union ;
- un **certificat de circulation** (comme l'EUR.1) visé par la douane, selon certains accords.

Sans preuve d'origine valable, l'importateur paie les **droits normaux**. Une fausse déclaration d'origine expose à des redressements et à des sanctions.

```text
Exemple de mention sur facture (formulation à adapter au texte exact de l'accord) :
« L'exportateur des produits couverts par le présent document (numéro REX : FRREX...) déclare que,
sauf indication contraire, ces produits sont d'origine préférentielle UE. »
```

## Les certificats non préférentiels

Certains clients ou pays demandent un **certificat d'origine non préférentiel**, délivré par les **chambres de commerce et d'industrie**, notamment pour des appels d'offres ou des lettres de crédit.

## Les autres documents réglementaires

Pour les produits alimentaires, d'autres documents sont souvent exigés :

- **certificats sanitaires** ou phytosanitaires ;
- respect des normes d'**étiquetage** du pays de destination ;
- enregistrement des établissements ou des produits auprès des autorités du pays (par exemple, l'enregistrement des installations alimentaires auprès de l'autorité sanitaire américaine pour exporter aux États-Unis).

Amina vérifie ces exigences avec son importateur et les conseillers de Team France Export avant chaque nouveau marché.

## À retenir

- L'origine est le pays d'obtention ou de dernière transformation substantielle, pas le pays d'expédition.
- L'origine préférentielle donne accès à des droits réduits ou nuls dans le cadre d'accords commerciaux.
- Chaque accord a ses règles d'origine ; la preuve passe par une déclaration (REX) ou un certificat.
- Certificats d'origine non préférentiels, sanitaires et règles d'étiquetage complètent les exigences.

## Exercices

### Exercice 1 — Préférence ou non ?

Amina exporte au Canada un coffret composé de tapenade provençale et de thé importé de Chine, simplement emballés ensemble à Marseille. Le coffret peut-il automatiquement bénéficier de l'origine préférentielle UE ? Expliquez.

```solution-text
Pas automatiquement. L'origine dépend des règles du CETA applicables au produit : un simple
conditionnement ou assemblage n'est en général pas une transformation suffisante pour conférer
l'origine à des composants non originaires comme le thé chinois. Amina doit vérifier la règle
applicable aux assortiments et, si nécessaire, la part de produits non originaires admise. Sans
respect de la règle, le coffret paiera les droits normaux au Canada.
```
"""

M4_L1 = r"""
## Les moyens de paiement internationaux

Être payé est la préoccupation majeure de l'exportateur ; recevoir la marchandise conforme est celle de l'importateur. Le choix du **moyen** et de la **technique** de paiement dépend de la confiance entre les parties, du risque du pays, du montant et des usages.

## Les moyens de paiement

| Moyen | Fonctionnement | Sécurité pour le vendeur |
|---|---|---|
| **Virement bancaire** (SWIFT, SEPA en zone euro) | L'acheteur ordonne à sa banque de transférer les fonds | Bonne si le virement intervient avant l'expédition ; risque si à échéance |
| **Carte bancaire / solutions en ligne** | Pour les ventes aux consommateurs et petites commandes | Bonne, avec des frais |
| **Chèque** | Peu utilisé à l'international, lent, risque d'impayé | Faible |
| **Lettre de change** | L'acheteur s'engage à payer à une date ; peut être escomptée | Moyenne, plus forte si avalisée par une banque |

## Les techniques de paiement

Les techniques organisent **quand** et **contre quoi** le paiement intervient :

1. **Paiement d'avance** : l'acheteur paie à la commande. Risque nul pour le vendeur, maximal pour l'acheteur. Souvent utilisé pour une première commande ou un client inconnu, éventuellement sous forme d'acompte.
2. **Paiement à échéance (open account)** : le vendeur expédie et l'acheteur paie à 30, 60 ou 90 jours. Risque maximal pour le vendeur ; usuel entre partenaires de confiance ou dans l'Union européenne.
3. **Remise documentaire** : la banque de l'acheteur ne lui remet les documents nécessaires pour prendre possession de la marchandise que contre paiement (ou acceptation d'une lettre de change). Sécurité intermédiaire : l'acheteur peut refuser les documents.
4. **Crédit documentaire** : la banque de l'acheteur s'engage à payer le vendeur sur présentation de documents conformes (module suivant). Haute sécurité.

## Choisir selon le risque

```text
Confiance élevée, pays sûr        → virement à échéance, éventuellement assuré
Première commande, client inconnu → paiement d'avance ou acompte important
Montant élevé, pays à risque      → crédit documentaire confirmé
Situation intermédiaire           → remise documentaire, ou acompte + solde à échéance
```

Atlas Saveurs demande à son nouveau distributeur canadien 30 % d'acompte à la commande et le solde à 60 jours. Pour son fournisseur marocain, partenaire de longue date, elle paie par virement à 30 jours après réception.

## La réserve de propriété

La **clause de réserve de propriété** prévoit que le vendeur reste propriétaire de la marchandise jusqu'au paiement complet. Sa validité et son efficacité dépendent du droit du pays où se trouve la marchandise : on vérifie la législation locale.

## Les frais bancaires

Les virements internationaux hors zone SEPA entraînent des frais (banque émettrice, banques intermédiaires, banque réceptrice). Le contrat précise qui les supporte (le plus souvent, chaque partie paie les frais de sa propre banque).

## À retenir

- Le choix du paiement dépend de la confiance, du risque pays, du montant et des usages.
- Virement, carte, chèque, lettre de change ; le virement est le moyen le plus courant.
- Paiement d'avance, à échéance, remise documentaire ou crédit documentaire : sécurité croissante pour le vendeur selon la technique.
- La réserve de propriété et la répartition des frais bancaires se prévoient au contrat.

## Exercices

### Exercice 1 — Choisir une technique

Recommandez une technique de paiement pour : (a) une première commande de 5 000 € d'un épicier new-yorkais inconnu ; (b) la vingtième commande d'un distributeur belge fidèle ; (c) un contrat de 150 000 € avec un importateur d'un pays au risque politique élevé.

```solution-text
(a) Paiement d'avance ou acompte important (50 % ou plus), le solde avant l'expédition.
(b) Virement à échéance (open account), habituel entre partenaires de confiance en zone euro, éventuellement
    couvert par une assurance-crédit.
(c) Crédit documentaire irrévocable et confirmé par une banque française, qui protège contre le risque de
    l'acheteur et le risque pays.
```
"""

M4_L2 = r"""
## Le crédit documentaire

Le **crédit documentaire** (ou lettre de crédit) est l'engagement d'une banque de payer le vendeur, pour le compte de l'acheteur, à condition que le vendeur présente des **documents conformes** aux exigences du crédit, dans les délais. Il est régi par les **Règles et usances uniformes** de la Chambre de commerce internationale (RUU 600).

## Les acteurs

- Le **donneur d'ordre** : l'acheteur, qui demande l'ouverture du crédit à sa banque.
- La **banque émettrice** : la banque de l'acheteur, qui s'engage.
- Le **bénéficiaire** : le vendeur.
- La **banque notificatrice** : la banque du vendeur, qui lui transmet le crédit et vérifie son authenticité.
- La **banque confirmante** (éventuellement) : une banque, souvent celle du vendeur, qui ajoute son propre engagement de payer.

## Le déroulement

```text
1. Vendeur et acheteur prévoient un crédit documentaire dans le contrat.
2. L'acheteur demande à sa banque d'ouvrir le crédit en faveur du vendeur.
3. La banque émettrice ouvre le crédit et le transmet à la banque notificatrice.
4. La banque notificatrice informe le vendeur.
5. Le vendeur vérifie les conditions, expédie la marchandise et rassemble les documents exigés.
6. Il présente les documents à la banque dans les délais.
7. La banque vérifie la conformité des documents et paie (ou s'engage à payer à échéance).
8. Les documents sont transmis à l'acheteur, qui peut retirer la marchandise.
```

## Irrévocable et confirmé

- **Irrévocable** : le crédit ne peut être modifié ou annulé sans l'accord de toutes les parties. Selon les RUU 600, tout crédit est irrévocable.
- **Confirmé** : une seconde banque, en général dans le pays du vendeur, s'engage aussi à payer. Le vendeur est alors protégé contre la défaillance de la banque émettrice et contre le **risque pays** (blocage des transferts). C'est la formule la plus sûre.

## Les documents exigés

Le crédit liste précisément les documents à présenter : facture commerciale, document de transport (connaissement), liste de colisage, certificat d'origine, certificat d'assurance, certificats sanitaires… Les banques examinent **uniquement les documents**, pas la marchandise.

## Le risque de réserves

La moindre **divergence** entre les documents et les termes du crédit (une date d'expédition dépassée, une description différente, une faute de frappe dans un nom) permet à la banque de refuser le paiement : on parle de **réserves**. Le vendeur perd alors la protection et dépend de la bonne volonté de l'acheteur. Une part importante des présentations de documents comporte des irrégularités.

Les précautions d'Amina :

- vérifier dès réception que toutes les conditions du crédit sont réalisables (délais, documents, Incoterm) et demander une modification sinon ;
- préparer les documents avec la plus grande rigueur, avec l'aide du transitaire et de la banque ;
- respecter les dates (date limite d'expédition, délai de présentation, date de validité).

## Coût et usage

Le crédit documentaire est **coûteux** (commissions d'ouverture, de notification, de confirmation, de levée des documents) et **lourd**. Il est réservé aux montants significatifs, aux nouveaux clients ou aux pays à risque.

## La lettre de crédit stand-by

La **lettre de crédit stand-by** est une garantie bancaire : la banque ne paie que si l'acheteur ne paie pas lui-même à l'échéance. Plus souple, elle convient aux relations régulières.

## À retenir

- Le crédit documentaire est l'engagement d'une banque de payer contre des documents conformes (RUU 600).
- Acteurs : donneur d'ordre, banque émettrice, bénéficiaire, banque notificatrice, banque confirmante.
- Le crédit confirmé protège aussi contre le risque de la banque émettrice et le risque pays.
- La moindre divergence documentaire peut entraîner des réserves : rigueur absolue ; coût élevé.

## Exercices

### Exercice 1 — Vérifier un crédit

Le crédit documentaire reçu par Amina exige une expédition au plus tard le 10 mars, la présentation des documents dans les 21 jours suivant l'expédition, et un connaissement maritime. Or, sa vente est conclue en FCA Marseille et la marchandise ne sera prête que le 15 mars. Que doit-elle faire ?

```solution-text
Elle doit demander immédiatement une modification du crédit, avant d'expédier : report de la date limite
d'expédition (la marchandise ne sera prête que le 15 mars), et mise en cohérence avec l'Incoterm et le
mode de transport réels (un document de transport adapté plutôt qu'un connaissement si la marchandise
est remise à un transporteur à Marseille par voie routière). Sans modification, les documents seraient
non conformes et la banque pourrait refuser de payer.
```
"""

M4_L3 = r"""
## Le risque de change

Quand une entreprise facture ou paie dans une **devise étrangère**, la variation du taux de change entre la signature du contrat et le paiement peut réduire (ou augmenter) sa marge. Atlas Saveurs vend aux États-Unis en **dollars américains** (USD).

## Un exemple

```text
Le 1er mars, Amina facture 50 000 USD payables à 90 jours.
Cours le 1er mars : 1 EUR = 1,08 USD → valeur attendue : 50 000 / 1,08 ≈ 46 296 €
Cours le 30 mai : 1 EUR = 1,15 USD → montant reçu : 50 000 / 1,15 ≈ 43 478 €
Perte de change : environ 2 818 €
```

Si l'euro s'était déprécié, Amina aurait au contraire gagné. Mais une PME ne peut pas fonder sa rentabilité sur la spéculation : elle cherche à **neutraliser** le risque.

## Facturer en euros ?

La solution la plus simple est de **facturer en euros** : le risque de change est transféré au client. Mais cela peut rendre l'offre moins attractive, car le client doit gérer le risque lui-même. Le choix de la devise fait partie de la négociation.

## Les techniques de couverture

| Technique | Principe | Avantages / limites |
|---|---|---|
| **Change à terme** | L'entreprise fixe aujourd'hui avec sa banque le cours auquel elle vendra ses dollars à une date future | Supprime l'incertitude, mais pas de gain si le cours évolue favorablement ; engagement ferme |
| **Option de change** | Elle achète le droit (non l'obligation) de vendre ses dollars à un cours garanti | Protège contre la baisse et laisse profiter d'une hausse ; coût d'une prime |
| **Compensation** | Utiliser les recettes en dollars pour payer des dépenses en dollars | Simple et gratuit si des flux en sens inverse existent |
| **Compte en devises** | Conserver les dollars sur un compte en devises en attendant un cours favorable ou une dépense | Souplesse, mais le risque demeure |
| **Assurance change** | Proposée par certains assureurs publics ou privés pour les PME exportatrices, sous conditions | Couverture adaptée aux offres en cours de négociation |

## Le change à terme pour Amina

```text
Le 1er mars, Amina conclut avec sa banque une vente à terme de 50 000 USD à 90 jours
au cours à terme de 1,09.
Le 30 mai, quel que soit le cours du marché, elle reçoit 50 000 / 1,09 ≈ 45 872 €.
```

Le **cours à terme** diffère légèrement du cours du jour en raison de l'écart de taux d'intérêt entre les deux devises. Amina connaît à l'avance son chiffre d'affaires en euros et peut calculer sa marge avec certitude.

## Le risque de change dès l'offre

Le risque commence dès l'**envoi d'une offre** en devise : si le cours varie avant que le client accepte, le prix proposé peut devenir non rentable. Amina limite la **durée de validité** de ses offres en dollars et intègre une marge de sécurité dans le cours utilisé pour ses calculs.

## Définir une politique de change

Une PME définit une politique simple : quelles devises accepter, à partir de quel montant couvrir, quels instruments utiliser (avec sa banque), qui décide. Elle suit ses positions en devises et ne spécule pas.

## À retenir

- Facturer ou payer en devise expose au risque de change entre la signature et le paiement.
- Facturer en euros transfère le risque au client, au prix d'une offre parfois moins attractive.
- Change à terme, option, compensation, compte en devises et assurance permettent de se couvrir.
- Le risque commence dès l'offre ; une politique de change simple évite la spéculation.

## Exercices

### Exercice 1 — Calculer l'effet d'une couverture

Amina facture 30 000 USD à 60 jours. Cours du jour : 1,10 ; cours à terme proposé par la banque : 1,105. Dans 60 jours, le cours du marché est de 1,18. Calculez le montant reçu en euros avec et sans couverture à terme.

```solution-text
Sans couverture : 30 000 / 1,18 ≈ 25 424 €.
Avec couverture à terme : 30 000 / 1,105 ≈ 27 149 €.
La couverture lui a évité une perte d'environ 1 725 € par rapport au cours à terme garanti. Si le dollar
s'était apprécié, elle n'aurait pas profité du gain : c'est le prix de la certitude.
```
"""

M5_L1 = r"""
## Gérer le risque client à l'international

Un impayé à l'étranger est plus difficile à recouvrer qu'en France : distance, droit différent, langue, coût des procédures. La prévention est donc essentielle.

## Évaluer le client

Avant d'accorder un délai de paiement à un client étranger, Amina rassemble des informations :

- **rapports de solvabilité** de sociétés spécialisées (chiffres clés, incidents de paiement, note de risque) ;
- **références** auprès d'autres fournisseurs ;
- informations de sa banque et des conseillers à l'étranger ;
- comportement de paiement sur les premières commandes.

Elle fixe une **limite de crédit** (encours maximal autorisé) pour chaque client et la révise régulièrement.

## Le risque pays

Au-delà du client, le **risque pays** concerne la situation du pays : instabilité politique, crise économique, contrôle des changes qui bloque les transferts, sanctions internationales, catastrophes. Les assureurs-crédit et organismes spécialisés publient des **évaluations du risque pays**. Pour un pays à risque élevé, Amina privilégie le paiement d'avance ou le crédit documentaire confirmé.

## L'assurance-crédit

L'**assurance-crédit** couvre l'entreprise contre le non-paiement de ses clients (insolvabilité, défaut prolongé, parfois risque politique). L'assureur :

- évalue les clients et accorde un **agrément** (montant de crédit couvert) pour chacun ;
- indemnise une partie importante de la créance en cas d'impayé ;
- se charge souvent du **recouvrement**.

Des offres adaptées aux PME existent, ainsi que des garanties publiques gérées pour le compte de l'État (par Bpifrance Assurance Export) pour certains risques à l'export.

## Les garanties

- La **lettre de crédit stand-by** ou la **garantie bancaire de paiement**.
- La **caution** de la société mère du client.
- L'**acompte**, qui réduit l'exposition.
- La **réserve de propriété**.

## Le recouvrement

En cas de retard, Amina agit vite :

1. **Relance amiable** : email, téléphone, rappel des conditions et des pénalités.
2. **Relance formelle** : mise en demeure.
3. **Recouvrement par un tiers** : assureur-crédit, société de recouvrement internationale ou avocat local.
4. **Procédure judiciaire ou arbitrale**, selon la clause du contrat. Au sein de l'Union européenne, des procédures simplifiées existent (injonction de payer européenne, règlement des petits litiges).

Les relances précoces et régulières sont souvent les plus efficaces.

## À retenir

- Un impayé à l'étranger est difficile à recouvrer : la prévention prime.
- On évalue chaque client (solvabilité, références) et on fixe une limite de crédit.
- Le risque pays s'ajoute au risque client ; l'assurance-crédit couvre les impayés.
- Garanties (stand-by, acompte, réserve de propriété) et recouvrement rapide et gradué.

## Exercices

### Exercice 1 — Fixer une politique de crédit

Proposez trois règles de gestion du risque client pour Atlas Saveurs.

```solution-text
1. Pour tout nouveau client étranger : rapport de solvabilité et paiement d'avance ou acompte d'au moins
   30 % sur les deux premières commandes.
2. Une limite de crédit pour chaque client, alignée sur l'agrément de l'assureur-crédit, revue chaque
   année ou en cas d'incident.
3. Relance dès le premier jour de retard, mise en demeure à 15 jours, transmission au recouvrement de
   l'assureur à 45 jours, et blocage des nouvelles livraisons tant que l'encours échu n'est pas réglé.
```
"""

M5_L2 = r"""
## La fiscalité des échanges internationaux

La TVA s'applique différemment selon que l'échange a lieu avec un pays de l'Union européenne ou un pays tiers, entre entreprises ou avec des particuliers. Une erreur peut coûter cher.

## Les exportations hors Union européenne

Les ventes de biens expédiés hors de l'Union européenne sont **exonérées de TVA** en France, à condition de pouvoir **prouver** la sortie des marchandises (déclaration d'exportation et preuve de sortie). La facture porte une mention d'exonération. La TVA de l'importation dans le pays de destination est due par l'acheteur selon les règles locales.

## Les livraisons intracommunautaires

Entre entreprises de deux pays de l'Union (vente B2B d'Atlas Saveurs à un épicier belge) :

- la vente est **exonérée de TVA** en France ;
- l'acheteur **autoliquide** la TVA dans son pays (il la déclare et la déduit) ;
- conditions : l'acheteur dispose d'un **numéro de TVA intracommunautaire valide** (vérifiable sur le système VIES de la Commission européenne), la marchandise est transportée dans l'autre pays et l'entreprise en conserve la preuve ;
- la facture mentionne les numéros de TVA des deux parties et l'exonération ;
- l'entreprise dépose un **état récapitulatif** des clients intracommunautaires.

## Les ventes à distance aux particuliers dans l'Union

Pour les ventes en ligne à des **consommateurs** d'autres pays de l'Union, la TVA est due en principe dans le **pays du consommateur** au-delà d'un seuil annuel de ventes à distance intra-UE fixé au niveau européen. Le **guichet unique** (OSS) permet de déclarer et payer cette TVA en France pour tous les pays concernés, sans s'immatriculer dans chacun.

## Les importations

À l'importation de biens depuis un pays tiers, la **TVA à l'importation** est due ; en France, elle est autoliquidée sur la déclaration de TVA de l'entreprise. Les acquisitions intracommunautaires (achats à une entreprise d'un autre pays de l'UE) sont également autoliquidées.

## Les services

Les règles sont différentes pour les **prestations de services** : en B2B, la TVA est généralement due dans le pays du **preneur** (autoliquidation). Des règles particulières existent pour certains services.

## Les droits d'accises et autres taxes

Certains produits (alcools, tabacs, énergie) supportent des **droits d'accises** avec des règles de circulation spécifiques. Atlas Saveurs n'est pas concernée pour ses épices et tapenades, mais le serait si elle vendait des vins.

## S'entourer

La fiscalité internationale évolue (réformes de la TVA européenne, facturation électronique). Amina s'appuie sur son expert-comptable, les fiches de **impots.gouv.fr** et **douane.gouv.fr**, et le service des impôts des entreprises.

## À retenir

- Les exportations hors UE sont exonérées de TVA si la sortie est prouvée.
- Les livraisons intracommunautaires B2B sont exonérées ; l'acheteur autoliquide ; numéro de TVA valide vérifié sur VIES.
- Les ventes à distance aux particuliers de l'UE relèvent du pays du consommateur au-delà du seuil, via le guichet unique OSS.
- Importations et acquisitions intracommunautaires autoliquidées ; règles spécifiques pour les services et les accises.

## Exercices

### Exercice 1 — Appliquer la bonne règle de TVA

Indiquez le traitement de TVA en France pour : (a) une vente de tapenade à un distributeur canadien, expédiée à Montréal ; (b) une vente à un épicier allemand disposant d'un numéro de TVA valide ; (c) une vente en ligne à un particulier français.

```solution-text
(a) Exportation hors UE : exonération de TVA en France, sous réserve de la preuve de sortie ; la TVA ou
    les taxes canadiennes à l'importation sont dues selon les règles locales.
(b) Livraison intracommunautaire B2B : exonération en France, l'épicier allemand autoliquide la TVA en
    Allemagne ; mentions obligatoires sur la facture et état récapitulatif.
(c) Vente en France : TVA française au taux applicable aux produits alimentaires.
```
"""

M5_L3 = r"""
## Le mini-projet

Vous allez préparer le **dossier d'une première opération d'export** pour Atlas Saveurs (ou pour une entreprise de votre choix). Comptez environ deux heures.

## La situation

```text
Atlas Saveurs reçoit une demande d'un importateur de Chicago (États-Unis) : 2 000 pots de tapenade,
première commande, paiement souhaité à 60 jours, prix en dollars. L'importateur demande une offre
« livrée à son entrepôt ».
Prix de revient départ usine : 2,40 € par pot ; emballage export : 0,20 € ; marge visée : 25 % du prix.
```

## Étape 1 : l'analyse préalable

- Listez les vérifications réglementaires (normes alimentaires, étiquetage, enregistrement éventuel des installations, droits de douane, origine).
- Listez les informations à obtenir sur l'importateur.

## Étape 2 : l'Incoterm

L'importateur demande une livraison à son entrepôt. Comparez DAP et DDP Chicago, puis proposez l'Incoterm le plus adapté, ou une contre-proposition (par exemple FCA Marseille ou CPT Chicago), en justifiant.

## Étape 3 : le prix

Calculez le prix de vente par pot pour l'Incoterm retenu, en estimant les coûts de transport et d'assurance (hypothèses à préciser).

## Étape 4 : le paiement et le change

Proposez une technique de paiement pour cette première commande, la devise de facturation et, si le prix est en dollars, une couverture de change.

## Étape 5 : les documents

Listez les documents à préparer : commerciaux, de transport, douaniers, sanitaires, d'origine.

## Étape 6 : le contrat

Rédigez les clauses clés : Incoterm, prix et devise, paiement, réserve de propriété, droit applicable, règlement des litiges.

## À retenir

- Une opération d'export se prépare : réglementation, client, Incoterm, prix, paiement, change, documents, contrat.
- Les choix se justifient par l'analyse des risques et des capacités de l'entreprise.

## Corrigé indicatif

```solution-text
Analyse : vérifier les règles alimentaires et d'étiquetage américaines, l'enregistrement des installations
auprès de l'autorité sanitaire américaine, le code douanier et les droits américains (il n'y a pas
d'accord de libre-échange UE–États-Unis comparable au CETA) ; obtenir un rapport de solvabilité et des
références sur l'importateur.
Incoterm : DDP est risqué (dédouanement et taxes à l'import aux États-Unis à la charge d'Atlas Saveurs) ;
DAP Chicago est possible si Amina maîtrise le transport, mais une contre-proposition FCA Marseille ou
CPT Chicago limite ses risques.
Prix : (2,40 + 0,20) / 0,75 ≈ 3,47 € par pot départ usine, auxquels s'ajoutent, en CPT ou DAP, le
transport (et l'assurance) répartis par pot.
Paiement : première commande, donc acompte de 30 à 50 % et solde à 60 jours couvert par une assurance-
crédit, ou crédit documentaire si le montant le justifie. Si facturation en dollars, vente à terme de
dollars à l'échéance.
Documents : facture pro forma puis commerciale, liste de colisage, document de transport, déclaration
d'export, documents sanitaires exigés, mention d'origine.
Contrat : Incoterms 2020 avec lieu précis, prix et devise, échéancier, réserve de propriété, CVIM et droit
français, médiation puis arbitrage CCI.
```

Bravo : vous connaissez les bases pour acheter et vendre à l'international en maîtrisant les risques.
"""

QUIZ_M1 = [
    ("multiple", "Quelles sont des motivations pour aller à l'international ?", None,
     ["La croissance", "La diversification des risques", "L'accès à des produits", "L'absence totale de risque"], [0, 1, 2],
     "L'international comporte aussi des risques qu'il faut gérer avec méthode."),
    ("single", "Les échanges entre deux pays de l'Union européenne :", None,
     ["Passent par la douane", "Circulent librement, sans dédouanement", "Sont interdits", "Sont soumis à des droits"], [1],
     "On parle de livraisons et d'acquisitions intracommunautaires."),
    ("single", "Depuis le Brexit, le Royaume-Uni est pour l'Union européenne :", None,
     ["Un État membre", "Un pays tiers", "Une région française", "Une zone franche"], [1],
     "Les échanges avec lui sont soumis à des formalités douanières."),
    ("single", "Quel organisme réunit Business France, les CCI et les régions pour accompagner l'export ?", None,
     ["Pôle emploi", "Team France Export", "L'URSSAF", "La Banque de France"], [1],
     "Il informe sur les marchés et accompagne la prospection."),
    ("single", "Par quoi commence la sélection des marchés ?", None,
     ["Par l'implantation d'une filiale", "Par une présélection de pays selon des critères généraux", "Par un salon", "Par le recrutement"], [1],
     "On analyse ensuite quelques pays en profondeur avant de choisir."),
    ("single", "Pourquoi tester un marché avant d'investir ?", None,
     ["Par obligation", "Pour obtenir des retours qui guident les décisions à faible coût", "Pour retarder", "Pour payer moins d'impôts"], [1],
     "Salons, échantillons et vente en ligne permettent de tester."),
    ("single", "Au Canada, l'étiquetage alimentaire doit être :", None,
     ["Uniquement en anglais", "En anglais et en français", "En espagnol", "Libre"], [1],
     "Exporter demande d'adapter l'étiquetage aux règles du pays."),
    ("single", "Qu'est-ce qu'un agent commercial ?", None,
     ["Un acheteur qui revend", "Un intermédiaire qui prospecte et négocie au nom de l'entreprise contre commission", "Un transporteur", "Un douanier"], [1],
     "Il n'achète pas les produits, contrairement à l'importateur-distributeur."),
    ("single", "Quel est l'avantage d'une filiale à l'étranger ?", None,
     ["Aucun investissement", "Plus de contrôle sur le marché", "Aucun risque", "Pas de formalités"], [1],
     "Elle exige en contrepartie des investissements importants."),
    ("true_false", "Il est utile de vérifier la solidité financière d'un distributeur avant de signer avec lui.", None,
     ["Vrai", "Faux"], [0],
     "Vrai : réputation, solidité, réseau et références se vérifient avant de s'engager."),
]

QUIZ_M2 = [
    ("single", "Comment aborder les différences culturelles en négociation ?", None,
     ["En appliquant des stéréotypes", "En utilisant des repères tout en observant chaque interlocuteur", "En les ignorant", "En imposant ses usages"], [1],
     "Les tendances culturelles sont des repères, pas des certitudes."),
    ("single", "Que doit intégrer un prix export ?", None,
     ["Le seul prix de revient", "Tous les coûts jusqu'au point de livraison convenu", "La TVA française", "Uniquement la marge"], [1],
     "Il faut aussi anticiper le prix final en rayon dans le pays."),
    ("single", "Qu'est-ce qu'une facture pro forma ?", None,
     ["Une facture comptable", "Une offre détaillée envoyée avant la commande", "Un document douanier obligatoire", "Un reçu de paiement"], [1],
     "Elle sert aussi à obtenir des autorisations ou ouvrir un crédit documentaire."),
    ("single", "Que prévoit la clause de réserve de propriété ?", None,
     ["Le transfert immédiat de propriété", "Le vendeur reste propriétaire jusqu'au paiement complet", "Une remise", "Une garantie de qualité"], [1],
     "Son efficacité dépend du droit du pays où se trouve la marchandise."),
    ("single", "La Convention de Vienne (CVIM) s'applique :", None,
     ["Jamais", "Automatiquement aux ventes entre entreprises de pays signataires, sauf exclusion", "Uniquement en France", "Aux ventes aux particuliers"], [1],
     "Elle fixe les règles de formation du contrat et des obligations des parties."),
    ("single", "Pourquoi choisir l'arbitrage international ?", None,
     ["Il est gratuit", "Ses sentences sont plus facilement reconnues à l'étranger", "Il est obligatoire", "Il remplace le contrat"], [1],
     "La Convention de New York de 1958 facilite leur reconnaissance."),
    ("single", "Une marque déposée en France protège :", None,
     ["Le monde entier", "La France uniquement", "L'Europe automatiquement", "Rien"], [1],
     "Il faut étendre la protection via une marque de l'UE ou une demande internationale."),
    ("single", "Qui publie les Incoterms ?", None,
     ["L'ONU", "La Chambre de commerce internationale", "L'Union européenne", "Chaque pays"], [1],
     "La version en vigueur est Incoterms 2020."),
    ("single", "Que ne règlent pas les Incoterms ?", None,
     ["Les risques", "Les frais de transport", "Le transfert de propriété et le paiement", "Les formalités douanières"], [2],
     "Propriété, prix et paiement relèvent du contrat de vente."),
    ("multiple", "Quels Incoterms sont réservés au transport maritime et fluvial ?", None,
     ["FOB", "CIF", "FAS", "FCA"], [0, 1, 2],
     "FCA s'utilise pour tous les modes de transport, y compris les conteneurs."),
]

QUIZ_M3 = [
    ("single", "Qu'est-ce qu'un envoi LCL ?", None,
     ["Un conteneur complet", "Un groupage où plusieurs chargeurs partagent un conteneur", "Un transport aérien", "Un camion complet"], [1],
     "Il convient aux petits volumes, avec plus de manipulations."),
    ("single", "Quel est le rôle du transitaire ?", None,
     ["Fabriquer les produits", "Organiser le transport international de bout en bout", "Payer les droits à la place de l'acheteur", "Négocier le prix de vente"], [1],
     "C'est un interlocuteur clé pour une PME."),
    ("single", "Que représente un connaissement maritime négociable ?", None,
     ["Une facture", "La marchandise : son détenteur peut en prendre livraison", "Un certificat d'origine", "Une assurance"], [1],
     "Il constitue aussi le contrat de transport et la preuve de prise en charge."),
    ("single", "Pourquoi souscrire une assurance ad valorem ?", None,
     ["Elle est obligatoire partout", "La responsabilité des transporteurs est limitée", "Pour réduire les droits", "Pour accélérer le transport"], [1],
     "Elle couvre la valeur réelle des marchandises."),
    ("multiple", "Quels éléments déterminent les droits de douane ?", None,
     ["L'espèce tarifaire", "L'origine", "La valeur en douane", "La couleur de l'emballage"], [0, 1, 2],
     "Une erreur sur l'un d'eux peut entraîner des droits erronés et des sanctions."),
    ("single", "Comment la TVA à l'importation est-elle généralement réglée en France ?", None,
     ["En espèces à la frontière", "Autoliquidée sur la déclaration de TVA de l'entreprise", "Par le transporteur", "Elle n'existe pas"], [1],
     "L'entreprise la déclare et la déduit en même temps."),
    ("single", "Qu'est-ce que le numéro EORI ?", None,
     ["Un numéro de TVA", "L'identifiant obligatoire pour les opérations douanières dans l'UE", "Un code produit", "Un numéro de conteneur"], [1],
     "Il se demande gratuitement auprès de la douane."),
    ("single", "Qui est responsable de l'exactitude des informations douanières ?", None,
     ["Uniquement le transitaire", "L'entreprise, même si elle passe par un représentant", "La douane", "Le client"], [1],
     "La douane peut contrôler a posteriori pendant plusieurs années."),
    ("single", "L'origine préférentielle permet :", None,
     ["D'éviter toute déclaration", "De bénéficier de droits réduits ou nuls dans le cadre d'un accord", "De ne pas payer la TVA", "De choisir son transporteur"], [1],
     "Chaque accord fixe ses propres règles d'origine."),
    ("single", "Que se passe-t-il sans preuve d'origine valable ?", None,
     ["Rien", "L'importateur paie les droits normaux", "La marchandise est détruite", "La TVA est supprimée"], [1],
     "Une fausse déclaration d'origine expose en outre à des sanctions."),
]

QUIZ_M4 = [
    ("single", "Quelle technique est la plus sûre pour le vendeur ?", None,
     ["Le paiement à échéance", "Le paiement d'avance", "Le chèque", "La remise documentaire"], [1],
     "Le risque est alors entièrement supporté par l'acheteur."),
    ("single", "Quand utiliser le paiement à échéance (open account) ?", None,
     ["Avec un client inconnu d'un pays à risque", "Entre partenaires de confiance", "Pour tout premier contrat", "Jamais"], [1],
     "Le risque est maximal pour le vendeur."),
    ("single", "Avec une remise documentaire, l'acheteur obtient les documents :", None,
     ["Gratuitement", "Contre paiement ou acceptation d'une lettre de change", "Avant l'expédition", "Par la douane"], [1],
     "Il peut toutefois refuser les documents, d'où une sécurité intermédiaire."),
    ("single", "Qu'est-ce qu'un crédit documentaire ?", None,
     ["Un prêt bancaire", "L'engagement d'une banque de payer contre des documents conformes", "Une assurance transport", "Un document douanier"], [1],
     "Il est régi par les RUU 600 de la Chambre de commerce internationale."),
    ("single", "Que protège la confirmation d'un crédit documentaire ?", None,
     ["Rien de plus", "Le risque de la banque émettrice et le risque pays", "Le risque de change", "La qualité des produits"], [1],
     "Une seconde banque, souvent dans le pays du vendeur, s'engage aussi à payer."),
    ("single", "Que vérifient les banques dans un crédit documentaire ?", None,
     ["La marchandise", "Uniquement la conformité des documents", "Le goût des produits", "Les comptes de l'acheteur"], [1],
     "La moindre divergence peut entraîner des réserves."),
    ("single", "Que faire si une condition du crédit reçu est irréalisable ?", None,
     ["Expédier quand même", "Demander une modification avant d'expédier", "Ignorer la condition", "Annuler la vente"], [1],
     "Sans modification, les documents seraient non conformes."),
    ("single", "Facturer en euros permet :", None,
     ["D'augmenter les ventes à coup sûr", "De transférer le risque de change au client", "D'éviter la douane", "De supprimer la TVA"], [1],
     "L'offre peut toutefois devenir moins attractive pour le client."),
    ("single", "Qu'apporte une vente à terme de devises ?", None,
     ["Un gain garanti", "Un cours fixé à l'avance, supprimant l'incertitude", "Une option gratuite", "Une exonération de TVA"], [1],
     "L'entreprise ne profite pas d'une évolution favorable du cours."),
    ("multiple", "Quelles techniques permettent de gérer le risque de change ?", None,
     ["Change à terme", "Option de change", "Compensation des flux en devises", "Ignorer le cours"], [0, 1, 2],
     "Une PME définit une politique simple et ne spécule pas."),
]

QUIZ_M5 = [
    ("single", "Pourquoi la prévention prime-t-elle pour le risque client à l'étranger ?", None,
     ["Les impayés y sont impossibles", "Le recouvrement à l'étranger est difficile et coûteux", "Par obligation légale", "Les clients paient toujours"], [1],
     "Distance, droit différent, langue et coût des procédures compliquent le recouvrement."),
    ("single", "Qu'est-ce qu'une limite de crédit ?", None,
     ["Le prix maximal", "L'encours maximal autorisé pour un client", "Le plafond de la TVA", "Un taux de change"], [1],
     "Elle se révise régulièrement selon le comportement du client."),
    ("single", "Que recouvre le risque pays ?", None,
     ["La qualité des produits", "Instabilité politique, crise, blocage des transferts, sanctions", "Les goûts des consommateurs", "Le prix du transport"], [1],
     "Il s'ajoute au risque propre au client."),
    ("single", "Que fait un assureur-crédit ?", None,
     ["Il transporte la marchandise", "Il couvre les impayés et agrée des montants de crédit par client", "Il dédouane", "Il fixe les prix"], [1],
     "Il se charge souvent aussi du recouvrement."),
    ("single", "Quelle est la première étape du recouvrement ?", None,
     ["La procédure judiciaire", "La relance amiable", "L'arbitrage", "La vente de l'entreprise"], [1],
     "Les relances précoces et régulières sont souvent les plus efficaces."),
    ("single", "Une exportation hors UE est exonérée de TVA si :", None,
     ["Le client le demande", "La sortie des marchandises est prouvée", "Le montant est faible", "Le transport est maritime"], [1],
     "La déclaration d'exportation et la preuve de sortie justifient l'exonération."),
    ("single", "Que vérifier avant une livraison intracommunautaire exonérée ?", None,
     ["Le numéro de téléphone", "Le numéro de TVA intracommunautaire valide du client (VIES)", "Son âge", "Sa nationalité"], [1],
     "L'acheteur autoliquide ensuite la TVA dans son pays."),
    ("single", "À quoi sert le guichet unique OSS ?", None,
     ["À dédouaner les importations", "À déclarer en France la TVA due sur les ventes à distance aux particuliers de l'UE", "À payer les salaires", "À obtenir un EORI"], [1],
     "Il évite de s'immatriculer à la TVA dans chaque pays."),
    ("multiple", "Quelles garanties réduisent le risque d'impayé ?", None,
     ["Une lettre de crédit stand-by", "Un acompte", "Une réserve de propriété", "Un délai de paiement allongé"], [0, 1, 2],
     "Allonger les délais de paiement augmente au contraire l'exposition."),
    ("single", "Pour une première commande d'un client américain inconnu, que privilégier ?", None,
     ["Le paiement à 120 jours sans garantie", "Un acompte et une couverture du solde", "L'envoi gratuit", "Aucune vérification"], [1],
     "On combine information sur le client, acompte et assurance-crédit ou crédit documentaire."),
]

MODULES = [
    {"position": 1, "title": "Se lancer à l'international", "status": "published",
     "description": "Enjeux, choix des marchés et modes d'accès.",
     "lessons": [
         ("enjeux", "Pourquoi aller à l'international ?", "Motivations, difficultés, vocabulaire, acteurs.", M1_L1, 20),
         ("marches", "Choisir ses marchés", "Critères, sources, test, adaptation.", M1_L2, 25),
         ("acces", "Les modes d'accès", "Export direct, intermédiaires, implantation.", M1_L3, 25),
     ], "quiz": ("Quiz — Se lancer à l'international", QUIZ_M1)},
    {"position": 2, "title": "Négocier et contractualiser", "status": "published",
     "description": "Négociation, contrat de vente et Incoterms.",
     "lessons": [
         ("negocier", "Négocier à l'international", "Culture, préparation, prix export, CGV.", M2_L1, 25),
         ("contrat", "Le contrat de vente international", "Clauses, CVIM, litiges, marque.", M2_L2, 25),
         ("incoterms", "Les Incoterms 2020", "Risques, frais, formalités, bon choix.", M2_L3, 30),
     ], "quiz": ("Quiz — Négocier et contractualiser", QUIZ_M2)},
    {"position": 3, "title": "Transport et douane", "status": "published",
     "description": "Transport international, formalités douanières et origine.",
     "lessons": [
         ("transport", "Organiser le transport", "Modes, conteneurs, transitaire, assurance.", M3_L1, 25),
         ("douane", "Les formalités douanières", "Espèce, origine, valeur, droits, TVA.", M3_L2, 30),
         ("origine", "L'origine des marchandises", "Préférences, règles, preuves, certificats.", M3_L3, 25),
     ], "quiz": ("Quiz — Transport et douane", QUIZ_M3)},
    {"position": 4, "title": "Paiements et change", "status": "published",
     "description": "Moyens et techniques de paiement, crédit documentaire, change.",
     "lessons": [
         ("paiements", "Les paiements internationaux", "Moyens et techniques de paiement.", M4_L1, 25),
         ("credoc", "Le crédit documentaire", "Acteurs, déroulement, confirmation, réserves.", M4_L2, 25),
         ("change", "Le risque de change", "Facturation, couvertures, politique.", M4_L3, 25),
     ], "quiz": ("Quiz — Paiements et change", QUIZ_M4)},
    {"position": 5, "title": "Risques, fiscalité et mise en pratique", "status": "published",
     "description": "Risque client, TVA internationale et mini-projet.",
     "lessons": [
         ("risque-client", "Gérer le risque client", "Évaluation, risque pays, assurance-crédit.", M5_L1, 20),
         ("tva", "La fiscalité des échanges", "Export, intracommunautaire, OSS, import.", M5_L2, 25),
         ("mini-projet", "Mini-projet : une opération d'export", "Du devis aux documents.", M5_L3, 40),
     ], "quiz": ("Quiz — Risques, fiscalité et mise en pratique", QUIZ_M5)},
]
