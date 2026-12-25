"""Contenu de la formation « Créer son entreprise pas à pas » (SMK Academy).

Fil rouge : Nora, ancienne mécanicienne cycle, crée « Roue Libre », un atelier de réparation et de
vente de vélos reconditionnés à Bordeaux.
Les montants, taux et conditions des aides évoluent : la formation renvoie vers les sources officielles
(entreprendre.service-public.fr, bpifrance-creation.fr, urssaf.fr, impots.gouv.fr).
`scripts/build_seed.py --content entrepreneuriat --json` produit content/build/entrepreneuriat.json.
"""

COURSE = {
    "slug": "entrepreneuriat",
    "title": "Créer son entreprise pas à pas",
    "subtitle": "De l'idée au lancement.",
    "description": (
        "Transformez une idée en entreprise : valider le besoin, étudier le marché, construire son modèle "
        "économique, bâtir un prévisionnel financier, trouver des financements, choisir un statut, "
        "accomplir les formalités et lancer l'activité. Vous suivez Nora, qui crée un atelier de vélos "
        "reconditionnés. Chaque leçon propose des exercices corrigés et chaque module se termine par un "
        "quiz noté sur 20."
    ),
    "category": "Business et entrepreneuriat",
    "category_slug": "business-entrepreneuriat",
    "topic": "Entrepreneuriat",
    "cover_label": "Start",
    "level": "debutant",
    "duration_minutes": 480,
    "objectives": [
        "Valider une idée auprès de vrais clients",
        "Réaliser une étude de marché et construire son modèle économique",
        "Bâtir un prévisionnel financier et calculer son seuil de rentabilité",
        "Identifier les financements et choisir un statut juridique",
        "Accomplir les formalités et réussir le lancement",
    ],
    "prerequisites": ["Aucun prérequis"],
    "status": "published",
    "is_premium": True,
    "position": 78,
}

M1_L1 = r"""
## De l'envie à l'idée

Créer une entreprise commence souvent par une **envie** (être son propre patron, donner du sens à son travail) et une **idée**. Mais une idée n'a de valeur que si elle répond à un **besoin réel** de clients prêts à payer.

Nora a travaillé huit ans comme mécanicienne dans un grand magasin de sport. Elle constate deux choses : beaucoup de Bordelais veulent se mettre au vélo pour aller travailler, mais un vélo neuf coûte cher ; et des centaines de vélos dorment dans les caves, faute de réparation. Son idée : un atelier qui répare les vélos et revend des vélos reconditionnés à prix accessible.

## Les sources d'idées

- **Un problème vécu** ou observé autour de soi (c'est le cas de Nora).
- **Une compétence** ou une passion que l'on maîtrise.
- **Une évolution** de la société : transition écologique, vieillissement de la population, télétravail.
- **Une idée existante** améliorée ou adaptée à un autre lieu ou à un autre public.
- **Une reprise d'entreprise** : racheter une entreprise existante dont le dirigeant part à la retraite est une autre façon d'entreprendre.

## Le projet et le porteur de projet

Un bon projet est d'abord **cohérent avec la personne** qui le porte :

| Question | Pour Nora |
|---|---|
| Compétences | Mécanique cycle, conseil client |
| Ce qui manque | Gestion, comptabilité, marketing |
| Motivations | Indépendance, écologie, utilité locale |
| Contraintes personnelles | Économies limitées, deux enfants, besoin d'un revenu dans l'année |
| Réseau | Fournisseurs de pièces, anciens clients, associations cyclistes |

Identifier ses **manques** permet de les combler : formation, associé, accompagnement, prestataires.

## Les risques à connaître

Créer une entreprise comporte des risques : revenus irréguliers au début, investissement personnel en temps et en argent, possibilité d'échec. Une part importante des entreprises ne passe pas le cap des premières années. Les projets bien préparés et **accompagnés** résistent mieux : c'est tout l'objet de cette formation.

## Se faire accompagner

De nombreux réseaux accompagnent gratuitement ou à faible coût les créateurs : chambres de commerce et d'industrie (CCI), chambres de métiers et de l'artisanat (CMA), boutiques de gestion, couveuses et incubateurs, réseaux de prêt d'honneur. Les sites **bpifrance-creation.fr** et **entreprendre.service-public.fr** recensent les dispositifs. Nora prend rendez-vous avec la chambre de métiers, l'activité de réparation relevant de l'artisanat.

## À retenir

- Une idée n'a de valeur que si elle répond à un besoin réel de clients prêts à payer.
- Les idées naissent de problèmes vécus, de compétences, d'évolutions sociales ou de reprises.
- Le projet doit être cohérent avec les compétences, motivations et contraintes du porteur.
- Les projets accompagnés résistent mieux : CCI, CMA, incubateurs, réseaux de prêt d'honneur.

## Exercices

### Exercice 1 — Bilan du porteur de projet

Un ancien cuisinier veut ouvrir un food truck de cuisine libanaise. Listez deux compétences probables, deux manques à combler et une solution pour chacun.

```solution-text
Compétences : cuisine et gestion des stocks alimentaires ; règles d'hygiène.
Manques : la gestion financière (solution : formation courte en gestion auprès de la CCI ou de la CMA,
accompagnement par un expert-comptable) ; le marketing et la recherche d'emplacements (solution :
accompagnement d'un réseau de création, échanges avec d'autres food trucks, formation aux réseaux sociaux).
```
"""

M1_L2 = r"""
## Valider avant d'investir

Avant d'investir ses économies, il faut **vérifier** que des clients veulent vraiment de son offre. Trop de créateurs passent des mois à construire un produit parfait que personne n'achète.

## Les entretiens clients

La première étape : **parler à des clients potentiels**. Nora interroge une trentaine de personnes : cyclistes dans la rue, collègues, membres d'associations, salariés d'entreprises qui encouragent le vélo.

Les bonnes questions portent sur le **comportement réel**, pas sur des intentions :

| À éviter | À préférer |
|---|---|
| « Achèteriez-vous un vélo reconditionné ? » | « Comment vous déplacez-vous aujourd'hui ? » |
| « Trouvez-vous l'idée bonne ? » | « La dernière fois que votre vélo a eu un problème, qu'avez-vous fait ? » |
| « Combien paieriez-vous ? » | « Combien avez-vous dépensé pour votre dernier vélo ou réparation ? » |

Les gens sont souvent polis et disent qu'une idée est bonne. Ce qu'ils **font** et **dépensent** est plus fiable que ce qu'ils disent.

## Les tests concrets

Plusieurs moyens permettent de tester la demande à faible coût :

- une **page web** présentant l'offre avec un bouton « Je suis intéressé » ou une précommande ;
- une **précommande** ou un acompte : le meilleur signal, car le client paie ;
- un **test terrain** : Nora tient un stand de réparation deux samedis sur un marché ;
- une **offre minimale** : réparer quelques vélos depuis son garage avant d'ouvrir un atelier.

Au marché, Nora répare 22 vélos en deux samedis et reçoit 15 demandes de vélos reconditionnés : le besoin est confirmé.

## Le produit minimum viable

Le **produit minimum viable** (MVP) est la version la plus simple de l'offre qui permet d'apprendre des vrais clients. Pour Nora : un stand mobile de réparation avant l'atelier, quelques vélos reconditionnés vendus sur une plateforme d'annonces avant une boutique.

## Pivoter si nécessaire

Les tests peuvent révéler que l'idée doit évoluer : on parle de **pivot**. Nora découvre que les entreprises du quartier d'affaires sont très intéressées par un service d'entretien des vélos de leurs salariés. Elle ajoute cette offre aux entreprises (B2B) à son projet initial tourné vers les particuliers.

## À retenir

- On valide la demande avant d'investir, en parlant à de vrais clients.
- Les questions portent sur le comportement et les dépenses réels, pas sur les intentions.
- Pages d'intérêt, précommandes, tests terrain et offre minimale mesurent la demande.
- Le MVP permet d'apprendre ; les tests peuvent conduire à un pivot.

## Exercices

### Exercice 1 — Concevoir un test

Proposez un test concret à moins de 300 € pour vérifier qu'il existe une demande pour le service d'entretien de vélos de salariés en entreprise.

```solution-text
Contacter cinq entreprises du quartier d'affaires et proposer une journée « atelier vélo » gratuite ou à
prix réduit sur leur parking (coût : pièces courantes et déplacement). Mesurer le nombre de salariés venus,
les réparations réalisées et, surtout, le nombre d'entreprises prêtes à signer un abonnement payant à
l'issue de la journée. Une entreprise qui signe ou verse un acompte est le signal le plus fiable.
```
"""

M1_L3 = r"""
## L'étude de marché

L'**étude de marché** rassemble les informations sur le marché visé : sa taille, ses tendances, les clients, les concurrents, l'environnement. Elle permet de vérifier que le projet est viable et sert à construire le prévisionnel financier.

## Les données documentaires

Beaucoup d'informations sont disponibles gratuitement :

- **INSEE** : population, revenus, nombre d'entreprises par secteur et par territoire ;
- **fédérations professionnelles** et observatoires du secteur (pour le vélo : études sur le marché du cycle) ;
- **CCI et CMA** : études locales, fichiers d'entreprises ;
- presse spécialisée, rapports publics ;
- données de la mairie (aménagements cyclables, projets d'urbanisme).

## Les clients

Qui sont les clients ? Nora identifie trois segments :

| Segment | Besoin | Ce qui compte pour eux |
|---|---|---|
| Actifs qui vont au travail à vélo | Vélo fiable, réparation rapide | Délai, prix, proximité |
| Étudiants | Vélo pas cher | Prix, garantie |
| Entreprises | Entretien des vélos des salariés | Fiabilité, facturation, service sur place |

## Les concurrents

Les **concurrents directs** offrent le même service (autres ateliers de réparation, magasins de sport). Les **concurrents indirects** répondent au même besoin autrement (vélos en libre-service, trottinettes, transports en commun, réparation soi-même avec des tutoriels).

Nora visite les quatre ateliers du secteur : prix, délais, accueil, avis en ligne. Elle remarque que les délais de réparation y dépassent souvent une semaine au printemps : un **atout** possible pour elle (réparation express en 48 heures).

## L'emplacement

Pour un commerce, l'**emplacement** est déterminant : passage, visibilité, accessibilité, stationnement, loyer. Nora compare trois locaux selon ces critères, en observant le passage à différentes heures de la journée.

## Estimer le chiffre d'affaires

L'étude de marché permet d'estimer un chiffre d'affaires réaliste. Deux méthodes se croisent :

- **par le marché** : nombre de clients potentiels dans la zone x part captable x dépense moyenne ;
- **par la capacité** : ce que l'entreprise peut produire (Nora peut réparer environ 8 vélos par jour) x prix moyen x jours d'ouverture.

On retient l'estimation la plus prudente, et on prévoit une **montée en puissance** progressive la première année.

## À retenir

- L'étude de marché analyse taille, tendances, clients, concurrents et environnement.
- INSEE, fédérations, CCI, CMA et presse fournissent des données gratuites.
- On segmente les clients et on distingue concurrents directs et indirects.
- L'emplacement compte pour un commerce ; le chiffre d'affaires s'estime par le marché et par la capacité.

## Exercices

### Exercice 1 — Estimer un chiffre d'affaires par la capacité

Nora prévoit de réparer en moyenne 6 vélos par jour la première année, avec un panier moyen de 45 €, sur 250 jours d'ouverture, et de vendre 10 vélos reconditionnés par mois à 320 €. Estimez son chiffre d'affaires annuel.

```solution-text
Réparations : 6 x 45 € x 250 jours = 67 500 €.
Vélos reconditionnés : 10 x 320 € x 12 mois = 38 400 €.
Total : 105 900 €. Pour la première année, Nora retiendra une hypothèse plus prudente (par exemple 70 à
80 % de ce montant) pour tenir compte de la montée en puissance progressive.
```
"""

M2_L1 = r"""
## Le modèle économique

Le **modèle économique** décrit comment l'entreprise crée de la valeur pour ses clients et comment elle gagne de l'argent. Un outil visuel très utilisé, le **Business Model Canvas**, le présente en neuf blocs sur une seule page.

## Les neuf blocs appliqués à Roue Libre

| Bloc | Roue Libre |
|---|---|
| Segments de clients | Actifs cyclistes, étudiants, entreprises |
| Proposition de valeur | Réparation en 48 h, vélos reconditionnés garantis à prix accessible |
| Canaux | Atelier, site web, réseaux sociaux, interventions en entreprise |
| Relation client | Conseil personnalisé, carte de fidélité, rappel d'entretien |
| Sources de revenus | Réparations, vente de vélos, abonnements entreprises, accessoires |
| Ressources clés | Compétences de Nora, atelier, outillage, stock de vélos |
| Activités clés | Réparer, reconditionner, vendre, conseiller |
| Partenaires clés | Fournisseurs de pièces, associations, déchetteries (vélos récupérés), entreprises |
| Structure de coûts | Loyer, pièces, salaires, assurance, marketing |

## La proposition de valeur

C'est le cœur du modèle : **pourquoi un client choisirait-il Roue Libre** plutôt qu'un concurrent ? Une bonne proposition de valeur répond à un problème précis :

```text
Pour les Bordelais qui veulent se déplacer à vélo sans se ruiner, Roue Libre répare leur vélo
en 48 heures et propose des vélos reconditionnés garantis un an, deux fois moins chers qu'un vélo neuf.
```

## Les sources de revenus

Diversifier les revenus réduit le risque. Roue Libre combine :

- des **ventes ponctuelles** (réparations, vélos) ;
- des **revenus récurrents** (abonnements d'entretien pour les entreprises), très précieux pour la trésorerie ;
- des **ventes additionnelles** (accessoires, antivols, éclairages).

## Le modèle et l'impact

Le projet de Nora a aussi une dimension **sociale et environnementale** : réemploi de vélos, mobilité douce, éventuellement emploi de personnes en insertion. Ces éléments peuvent ouvrir des financements spécifiques (économie sociale et solidaire) et constituer un argument commercial.

## À retenir

- Le modèle économique explique comment l'entreprise crée de la valeur et gagne de l'argent.
- Le Business Model Canvas le résume en neuf blocs sur une page.
- La proposition de valeur dit pourquoi un client vous choisit.
- Diversifier les revenus, notamment avec des revenus récurrents, réduit le risque.

## Exercices

### Exercice 1 — Remplir des blocs

Pour un food truck de cuisine libanaise, complétez quatre blocs du canvas : segments de clients, proposition de valeur, sources de revenus et partenaires clés.

```solution-text
Segments : salariés des zones de bureaux le midi ; participants aux marchés et événements le week-end.
Proposition de valeur : une cuisine libanaise faite maison, rapide (moins de 5 minutes d'attente) et à
moins de 12 € le menu.
Sources de revenus : ventes de repas le midi, prestations pour événements privés et d'entreprise, vente
de boissons et desserts.
Partenaires clés : fournisseurs de produits frais, mairies et organisateurs d'événements (emplacements),
plateformes de livraison éventuelles.
```
"""

M2_L2 = r"""
## Fixer ses prix

Le prix est une décision stratégique : trop bas, il ne couvre pas les coûts ; trop haut, il fait fuir les clients. On le fixe en croisant trois approches.

## L'approche par les coûts

On calcule ce que coûte un produit ou un service, puis on ajoute une marge :

```text
Révision complète d'un vélo :
- pièces moyennes : 12 €
- temps de travail : 1 heure ; coût horaire complet de l'atelier (salaire, charges, loyer
  réparti) : 30 €
- coût de revient : 42 €
Prix hors taxes minimum pour une marge de 20 % du prix : 42 / 0,8 = 52,50 €
```

Cette approche donne un **prix plancher**.

## L'approche par la concurrence

Nora relève les prix des ateliers voisins : une révision complète coûte entre 49 et 69 €. Elle se situe dans la fourchette, en justifiant sa position par son atout (réparation en 48 heures).

## L'approche par la valeur perçue

Combien le client est-il prêt à payer pour la valeur qu'il reçoit ? Pour un salarié dont le vélo est le seul moyen de transport, être réparé en 48 heures a beaucoup de valeur. Les entreprises valorisent la réparation **sur place**, qui évite à leurs salariés de se déplacer.

## Hors taxes et toutes taxes comprises

Les prix affichés aux **particuliers** doivent être **toutes taxes comprises** (TTC). Si l'entreprise est assujettie à la TVA (taux normal de 20 % en France pour la plupart des services), le prix hors taxes (HT) est multiplié par 1,2. Pour les **professionnels**, on raisonne en hors taxes, car ils récupèrent en général la TVA. Si l'entreprise bénéficie de la franchise de TVA, elle facture sans TVA.

## La marge

Deux notions à ne pas confondre :

- la **marge brute** : prix de vente HT moins coût d'achat des marchandises (pour un vélo reconditionné acheté 80 €, remis en état avec 60 € de pièces et revendu 320 € HT, la marge brute est de 180 €, avant le temps de travail) ;
- le **taux de marge** : marge / coût d'achat ; le **taux de marque** : marge / prix de vente.

Ces indicateurs permettent de comparer la rentabilité des différents produits.

## Faire évoluer ses prix

Un prix n'est pas figé : promotions de lancement, offres groupées (révision + antivol), tarifs dégressifs pour les entreprises selon le nombre de vélos. On évite cependant de brader au lancement : il est plus difficile d'augmenter ses prix ensuite.

## À retenir

- Le prix croise trois approches : coûts (plancher), concurrence, valeur perçue.
- Prix TTC pour les particuliers, raisonnement HT pour les professionnels.
- Marge brute, taux de marge et taux de marque mesurent la rentabilité des produits.
- Les prix évoluent (offres groupées, dégressivité) sans brader au lancement.

## Exercices

### Exercice 1 — Calculer un prix

Le remplacement d'une chaîne demande 15 € de pièce et 20 minutes de travail, avec un coût horaire complet de 30 €. Calculez le coût de revient, le prix HT pour une marge de 25 % du prix, puis le prix TTC avec une TVA à 20 %.

```solution-text
Temps : 20 minutes = 1/3 d'heure, soit 10 € ; coût de revient = 15 + 10 = 25 €.
Prix HT = 25 / 0,75 ≈ 33,33 € ; prix TTC = 33,33 x 1,2 = 40 €.
Nora vérifie ensuite que ce prix est cohérent avec ceux des ateliers voisins.
```
"""

M2_L3 = r"""
## Le business plan

Le **business plan** (ou plan d'affaires) est le document qui présente le projet de manière complète. Il sert à **structurer sa réflexion** et à **convaincre** les partenaires : banquiers, investisseurs, réseaux de prêt d'honneur, associés.

## La structure type

1. **Résumé** (une page) : le projet, le marché, l'équipe, les besoins financiers. Souvent le seul passage lu en entier : il se rédige en dernier et se soigne particulièrement.
2. **Le porteur de projet** : parcours, compétences, motivations.
3. **Le projet** : offre, proposition de valeur, état d'avancement.
4. **L'étude de marché** : marché, clients, concurrents, tendances.
5. **La stratégie commerciale** : positionnement, prix, canaux, communication.
6. **Les moyens** : local, équipement, ressources humaines, fournisseurs.
7. **Le statut juridique** retenu.
8. **Le prévisionnel financier** (module 3).
9. **Les annexes** : CV, devis, résultats des tests, lettres d'intention de clients.

## Convaincre un financeur

Un banquier cherche à savoir si l'entreprise pourra **rembourser**. Il regarde :

- la **cohérence** entre le porteur et le projet ;
- le **réalisme** des hypothèses de chiffre d'affaires (justifiées par l'étude de marché et les tests) ;
- l'**apport personnel** du créateur, signe d'engagement ;
- la capacité de remboursement (la trésorerie dégagée) ;
- les **garanties** possibles.

Les **preuves** pèsent lourd : les 22 réparations au marché, les 15 demandes de vélos, une lettre d'intention d'une entreprise prête à s'abonner.

## Le pitch

Nora prépare aussi une présentation orale de cinq minutes de son projet, pour les comités de prêt d'honneur :

```text
1. Le problème : des milliers de vélos inutilisés et des Bordelais qui veulent pédaler pas cher.
2. La solution : réparation en 48 h et vélos reconditionnés garantis un an.
3. La preuve : 22 réparations et 15 demandes en deux samedis de test.
4. Le marché et la concurrence : délais de plus d'une semaine chez les concurrents au printemps.
5. Le modèle : particuliers, entreprises en abonnement, accessoires.
6. L'équipe : huit ans d'expérience en mécanique cycle.
7. Les besoins : 45 000 € pour l'outillage, le stock et le fonds de roulement.
```

## Les erreurs fréquentes

- Des hypothèses trop **optimistes**, non justifiées.
- Oublier des **coûts** (assurances, expert-comptable, cotisations, frais bancaires).
- Un document trop long, plein de jargon.
- Négliger la **concurrence** (« nous n'avons pas de concurrents » inquiète les financeurs).

## À retenir

- Le business plan structure la réflexion et convainc les partenaires.
- Il présente porteur, projet, marché, stratégie, moyens, statut et prévisionnel, avec un résumé soigné.
- Le financeur regarde la cohérence, le réalisme, l'apport, la capacité de remboursement et les preuves.
- Un pitch court reprend problème, solution, preuve, marché, modèle, équipe et besoins.

## Exercices

### Exercice 1 — Rédiger un résumé

Rédigez en cinq phrases le résumé du business plan de Roue Libre.

```solution-text
« Roue Libre est un atelier de réparation et de vente de vélos reconditionnés à Bordeaux, porté par Nora,
mécanicienne cycle depuis huit ans. Il répond à une demande croissante de mobilité à vélo, freinée par le
prix des vélos neufs et par des délais de réparation de plus d'une semaine chez les concurrents au
printemps. Roue Libre propose une réparation en 48 heures, des vélos garantis un an deux fois moins chers
que le neuf, et des abonnements d'entretien pour les entreprises. Deux samedis de test ont permis
22 réparations et 15 demandes de vélos. Le projet nécessite 45 000 €, financés par un apport de 10 000 €,
un prêt d'honneur et un prêt bancaire. »
```
"""

M3_L1 = r"""
## Le prévisionnel financier

Le **prévisionnel financier** traduit le projet en chiffres sur les trois premières années. Il répond à trois questions : combien faut-il pour démarrer ? L'entreprise sera-t-elle rentable ? Aura-t-elle assez de trésorerie chaque mois ?

## Le plan de financement initial

Il recense les **besoins** de départ et les **ressources** pour les couvrir :

| Besoins | Montant | Ressources | Montant |
|---|---|---|---|
| Travaux d'aménagement | 8 000 € | Apport personnel de Nora | 10 000 € |
| Outillage et matériel | 12 000 € | Prêt d'honneur | 8 000 € |
| Stock initial (vélos, pièces) | 10 000 € | Prêt bancaire | 25 000 € |
| Dépôt de garantie du local | 3 000 € | Subvention locale | 2 000 € |
| Frais de création, site web | 2 000 € | | |
| Fonds de roulement | 10 000 € | | |
| **Total** | **45 000 €** | **Total** | **45 000 €** |

Le **fonds de roulement** est une réserve pour financer le décalage entre les dépenses et les encaissements des premiers mois : on paie le loyer et les pièces avant d'avoir des clients réguliers. L'oublier est une cause fréquente de difficultés.

## Le compte de résultat prévisionnel

Il compare les **produits** (chiffre d'affaires) et les **charges** sur une année pour obtenir le **résultat** :

```text
Année 1 (en euros, hors taxes)
Chiffre d'affaires                       85 000
- Achats de marchandises et pièces      -30 000
= Marge brute                            55 000
- Loyer et charges locatives            -12 000
- Assurances, comptable, banque          -4 000
- Marketing, site, téléphone             -3 000
- Salaire et cotisations de Nora        -26 000
- Amortissements (matériel, travaux)     -4 000
- Intérêts d'emprunt                     -1 000
= Résultat avant impôt                    5 000
```

Les **amortissements** répartissent le coût du matériel sur sa durée d'utilisation (12 000 € d'outillage amortis sur 5 ans, soit 2 400 € par an).

## Le plan de trésorerie

Le compte de résultat peut être positif alors que la caisse est vide certains mois. Le **plan de trésorerie** suit mois par mois les **encaissements** et **décaissements** réels. Pour Roue Libre, l'activité est **saisonnière** : forte au printemps et en été, plus faible en hiver. Le plan de trésorerie montre si la trésorerie reste positive en janvier et février.

## À retenir

- Le prévisionnel couvre trois ans : plan de financement, compte de résultat, plan de trésorerie.
- Le plan de financement équilibre besoins et ressources, sans oublier le fonds de roulement.
- Le compte de résultat donne le résultat ; les amortissements répartissent le coût du matériel.
- Le plan de trésorerie vérifie mois par mois que la caisse reste positive, notamment en saison basse.

## Exercices

### Exercice 1 — Calculer un amortissement et un résultat

Un food truck coûte 40 000 €, amorti sur 5 ans. Le chiffre d'affaires de l'année 1 est de 90 000 €, les achats de 30 000 €, les autres charges (hors amortissement) de 48 000 €. Calculez l'amortissement annuel et le résultat avant impôt.

```solution-text
Amortissement annuel : 40 000 / 5 = 8 000 €.
Résultat = 90 000 - 30 000 - 48 000 - 8 000 = 4 000 € avant impôt.
Le créateur vérifie ensuite dans le plan de trésorerie que les mois creux restent finançables.
```
"""

M3_L2 = r"""
## Le seuil de rentabilité

Le **seuil de rentabilité** (ou point mort) est le chiffre d'affaires à partir duquel l'entreprise couvre toutes ses charges : en dessous, elle perd de l'argent ; au-dessus, elle en gagne.

## Charges fixes et charges variables

- Les **charges fixes** ne dépendent pas du niveau d'activité : loyer, assurances, abonnements, salaire de Nora, amortissements.
- Les **charges variables** augmentent avec l'activité : pièces détachées, achat des vélos à reconditionner, commissions de paiement.

## Le calcul

```text
Charges fixes annuelles de Roue Libre : 50 000 €
Charges variables : 35 % du chiffre d'affaires
Taux de marge sur coûts variables : 1 - 0,35 = 0,65

Seuil de rentabilité = charges fixes / taux de marge sur coûts variables
                     = 50 000 / 0,65 ≈ 76 900 € de chiffre d'affaires par an
```

Sur 250 jours d'ouverture, cela représente environ **308 € de chiffre d'affaires par jour**. Nora peut traduire ce chiffre en objectif concret : environ 7 réparations à 45 € par jour, ou un mélange de réparations et de ventes de vélos.

## Le point mort en date

On peut aussi calculer la **date** à laquelle le seuil est atteint dans l'année. Avec un chiffre d'affaires prévu de 85 000 € (réparti régulièrement), le seuil de 76 900 € est atteint au bout de 76 900 / 85 000 x 12 ≈ 10,9 mois, soit fin novembre. Avec une activité saisonnière, le calcul se fait à partir du chiffre d'affaires cumulé mois par mois.

## Utiliser le seuil pour décider

Le seuil de rentabilité aide à :

- vérifier le **réalisme** du projet : le chiffre d'affaires nécessaire est-il atteignable compte tenu du marché et de la capacité ?
- **tester des scénarios** : que se passe-t-il si le loyer augmente de 300 € par mois ? Si les ventes de vélos sont inférieures de 30 % ?
- fixer des **objectifs** quotidiens ou mensuels compréhensibles.

## Les scénarios

Un prévisionnel sérieux présente plusieurs **scénarios** :

| Scénario | Chiffre d'affaires année 1 | Résultat |
|---|---|---|
| Pessimiste | 70 000 € | -4 500 € |
| Réaliste | 85 000 € | 5 000 € |
| Optimiste | 100 000 € | 15 000 € |

Le scénario pessimiste montre si l'entreprise peut **survivre** à un démarrage lent, et quelles mesures prendre (réduire les charges, différer une embauche).

## À retenir

- Le seuil de rentabilité est le chiffre d'affaires qui couvre toutes les charges.
- On distingue charges fixes et charges variables.
- Seuil = charges fixes / taux de marge sur coûts variables ; on le traduit en objectif quotidien.
- Des scénarios pessimiste, réaliste et optimiste testent la solidité du projet.

## Exercices

### Exercice 1 — Calculer un seuil de rentabilité

Le food truck a 36 000 € de charges fixes annuelles et des charges variables de 40 % du chiffre d'affaires. Il ouvre 220 jours par an, avec un panier moyen de 11 €. Calculez le seuil de rentabilité annuel, puis le nombre de repas à vendre par jour.

```solution-text
Taux de marge sur coûts variables : 1 - 0,40 = 0,60.
Seuil = 36 000 / 0,60 = 60 000 € par an.
Par jour : 60 000 / 220 ≈ 273 €, soit 273 / 11 ≈ 25 repas par jour.
Le créateur vérifie que ce volume est réaliste pour ses emplacements.
```
"""

M3_L3 = r"""
## Financer son projet

La plupart des projets combinent plusieurs sources de financement. Chacune a ses conditions ; les dispositifs évoluent, et les sites **bpifrance-creation.fr** et **entreprendre.service-public.fr** en donnent la liste à jour.

## L'apport personnel

L'**apport** du créateur (épargne, aide de proches, apport en nature comme un véhicule) montre son engagement. Les banques attendent souvent un apport représentant une part significative du besoin total ; il facilite l'obtention des autres financements.

## Le prêt d'honneur

Le **prêt d'honneur** est un prêt **personnel**, à taux zéro et sans garantie, accordé au créateur par des réseaux comme Initiative France ou Réseau Entreprendre, après passage devant un comité. Le créateur l'apporte ensuite à son entreprise, ce qui renforce ses fonds propres et rassure la banque. Il s'accompagne souvent d'un parrainage par un chef d'entreprise expérimenté.

## Le prêt bancaire

Le **prêt bancaire professionnel** finance surtout les investissements (matériel, travaux). La banque étudie le business plan et peut demander des garanties. Des organismes de garantie (comme Bpifrance ou France Active) peuvent garantir une partie du prêt et faciliter son obtention.

## Les aides publiques

Selon le profil du créateur et le projet, plusieurs dispositifs peuvent exister :

- des aides pour les **demandeurs d'emploi** qui créent leur entreprise (maintien partiel des allocations ou versement d'une partie en capital, sous conditions, via France Travail) ;
- une **exonération partielle de cotisations sociales** au démarrage pour certains créateurs (ACRE, sous conditions) ;
- des **subventions** des régions, départements ou communes ;
- des aides spécifiques pour les projets innovants (Bpifrance) ou de l'économie sociale et solidaire (France Active).

Les conditions et montants changent régulièrement : on vérifie toujours auprès des organismes concernés.

## Les autres sources

- Le **financement participatif** (crowdfunding) : don avec contrepartie (précommandes), prêt ou investissement en capital. Pour Roue Libre, une campagne de dons avec contreparties (bons de réparation) permet aussi de **tester** la demande et de fédérer une communauté.
- Les **investisseurs** (business angels, fonds) : ils entrent au capital en échange d'une part de l'entreprise, surtout pour des projets à forte croissance.
- Le **crédit-bail** (leasing) pour le matériel.

## Le parcours de financement de Nora

```text
Apport personnel : 10 000 €
Prêt d'honneur : 8 000 € (réseau local, avec parrainage)
Prêt bancaire : 25 000 € sur 5 ans, garanti en partie par un organisme de garantie
Subvention de la métropole pour les projets de mobilité douce : 2 000 €
Campagne de financement participatif : bons de réparation prévendus (test et trésorerie)
```

## À retenir

- L'apport personnel montre l'engagement et facilite les autres financements.
- Le prêt d'honneur est personnel, à taux zéro, sans garantie, et souvent accompagné d'un parrainage.
- Le prêt bancaire finance les investissements ; des organismes de garantie le facilitent.
- Aides publiques, financement participatif, investisseurs et crédit-bail complètent le financement ; on vérifie les conditions à jour.

## Exercices

### Exercice 1 — Construire un plan de financement

Un projet de café-librairie nécessite 60 000 €. La créatrice dispose de 12 000 € d'épargne. Proposez une combinaison réaliste de financements et justifiez-la.

```solution-text
Apport personnel : 12 000 € (20 % du besoin, signe d'engagement).
Prêt d'honneur : 10 000 € via un réseau local, qui renforce les fonds propres et rassure la banque.
Prêt bancaire : 33 000 € pour l'aménagement et le mobilier, avec une garantie partielle d'un organisme.
Financement participatif : 5 000 € en dons avec contreparties (cartes de fidélité, événements), qui
teste l'intérêt du quartier et crée une communauté avant l'ouverture.
Elle vérifie aussi les aides de sa région et de sa commune pour les commerces de proximité.
```
"""

M4_L1 = r"""
## Choisir un statut juridique

Le **statut juridique** détermine notamment la responsabilité du créateur, son régime social, l'imposition des bénéfices et les formalités de gestion. Il n'existe pas de statut idéal : le choix dépend du projet, du nombre d'associés, du chiffre d'affaires attendu et de la situation personnelle.

## Les principales formes

| Forme | Associés | Responsabilité | Régime social du dirigeant |
|---|---|---|---|
| **Entreprise individuelle (EI)** | Seul | Patrimoine personnel protégé par défaut (séparation des patrimoines), sauf exceptions | Travailleur indépendant |
| **Micro-entreprise** | Seul | Régime simplifié de l'entreprise individuelle | Travailleur indépendant, cotisations sur le chiffre d'affaires |
| **EURL** | Un associé | Limitée aux apports | Gérant associé unique : travailleur indépendant |
| **SASU** | Un associé | Limitée aux apports | Président : assimilé salarié |
| **SARL** | 2 à 100 associés | Limitée aux apports | Gérant majoritaire : indépendant ; minoritaire : assimilé salarié |
| **SAS** | 2 associés ou plus | Limitée aux apports | Président : assimilé salarié |

Depuis 2022, le patrimoine personnel de l'entrepreneur individuel est en principe protégé des créanciers professionnels. Les sociétés limitent la responsabilité des associés à leurs apports, sauf faute de gestion ou caution personnelle donnée à la banque.

## Indépendant ou assimilé salarié

- Le régime des **travailleurs indépendants** coûte généralement moins cher en cotisations, mais offre une protection sociale moins étendue sur certains points.
- Le régime des **assimilés salariés** (président de SAS ou SASU) offre une protection proche des salariés (hors assurance chômage), avec des cotisations plus élevées.
- En SAS ou SASU, un dirigeant peut aussi choisir de se rémunérer par des **dividendes**, qui obéissent à des règles fiscales et sociales spécifiques.

## La micro-entreprise : avantages et limites

La micro-entreprise est simple et adaptée pour tester une activité ou démarrer avec peu de charges : formalités légères, cotisations proportionnelles au chiffre d'affaires, comptabilité simplifiée. Ses limites : des **plafonds** de chiffre d'affaires, des **charges non déductibles** (les cotisations portent sur le chiffre d'affaires, même si les achats sont élevés), une crédibilité parfois moindre auprès de certains partenaires.

Pour Roue Libre, qui achète beaucoup de pièces et de vélos et emploiera un salarié, la micro-entreprise est peu adaptée : les achats ne seraient pas déductibles.

## Le choix de Nora

Après un rendez-vous avec la chambre de métiers et un expert-comptable, Nora choisit une **SASU** : responsabilité limitée, protection sociale proche des salariés, possibilité d'accueillir un associé plus tard en transformant en SAS. Elle aurait aussi pu choisir une EURL, moins coûteuse en cotisations.

## À retenir

- Le statut détermine responsabilité, régime social, fiscalité et formalités.
- EI et micro-entreprise pour un créateur seul ; EURL, SASU, SARL, SAS sont des sociétés.
- Indépendant (cotisations moindres) ou assimilé salarié (protection plus large, cotisations plus élevées).
- La micro-entreprise convient pour tester ou démarrer avec peu de charges ; on se fait conseiller pour choisir.

## Exercices

### Exercice 1 — Recommander un statut

Pour chaque profil, proposez un statut et justifiez : (a) une graphiste qui démarre seule, avec très peu de frais ; (b) deux associés qui ouvrent un restaurant avec un investissement de 150 000 € et trois salariés.

```solution-text
(a) Micro-entreprise : formalités légères, cotisations proportionnelles au chiffre d'affaires, peu de frais
    à déduire ; elle pourra évoluer vers une société si l'activité grandit.
(b) Une société à plusieurs associés, SARL ou SAS : responsabilité limitée aux apports, possibilité
    d'organiser le partage du capital et des pouvoirs, crédibilité auprès des banques pour un investissement
    important. Le choix entre SARL et SAS dépendra du régime social souhaité et de la souplesse des statuts,
    avec l'aide d'un expert-comptable ou d'un avocat.
```
"""

M4_L2 = r"""
## Les formalités de création

Depuis 2023, les formalités de création d'entreprise se font en ligne sur le **guichet unique** géré par l'INPI (formalites.entreprises.gouv.fr), quelle que soit l'activité.

## Les étapes pour une société

1. **Rédiger les statuts** : le document qui fixe les règles de la société (objet, siège, capital, pouvoirs du dirigeant). Des modèles existent, mais un accompagnement (expert-comptable, avocat) est conseillé.
2. **Déposer le capital** sur un compte bloqué (banque, notaire ou Caisse des dépôts) et obtenir une attestation de dépôt.
3. **Publier une annonce légale** dans un journal habilité, annonçant la création.
4. **Déposer le dossier** sur le guichet unique : statuts, attestation de dépôt, justificatif de domicile du siège, déclaration des bénéficiaires effectifs, pièce d'identité du dirigeant.
5. Recevoir l'**extrait Kbis** (immatriculation au registre du commerce et des sociétés) et les numéros SIREN et SIRET.

Pour une entreprise individuelle ou une micro-entreprise, la démarche est plus simple : pas de statuts, pas de capital, pas d'annonce légale.

## Le choix du nom

Avant de choisir le nom de l'entreprise et de la marque, Nora vérifie qu'il n'est pas déjà utilisé : recherche sur la base des marques de l'**INPI**, sur l'annuaire des entreprises et sur internet (nom de domaine disponible). Elle peut **déposer sa marque** à l'INPI pour la protéger.

## Le local commercial

Nora signe un **bail commercial** pour son atelier. Ce bail, encadré par le Code de commerce, a généralement une durée de neuf ans, avec une possibilité pour le locataire de résilier à la fin de chaque période de trois ans (bail dit « 3-6-9 »). Avant de signer, elle vérifie : le loyer et son indexation, la répartition des charges et des travaux, la destination autorisée (réparation et vente de vélos), l'accessibilité et les normes.

## Les obligations après la création

- Ouvrir un **compte bancaire professionnel**.
- Souscrire les **assurances** : responsabilité civile professionnelle, assurance du local et du stock.
- Mettre en place la **comptabilité** (avec un expert-comptable pour une société).
- Respecter les **obligations sociales** si elle embauche : déclaration préalable à l'embauche, contrat de travail, visite médicale, registre du personnel.
- Respecter les obligations d'**affichage** et de sécurité pour un local recevant du public.
- Déclarer et payer les **impôts et cotisations** aux échéances.

## À retenir

- Les formalités se font en ligne sur le guichet unique de l'INPI.
- Pour une société : statuts, dépôt du capital, annonce légale, dossier, Kbis.
- Vérifier le nom et éventuellement déposer sa marque ; examiner attentivement le bail commercial.
- Après la création : compte pro, assurances, comptabilité, obligations sociales et fiscales.

## Exercices

### Exercice 1 — Vérifier un bail

Listez cinq points que Nora doit vérifier avant de signer le bail commercial de son atelier.

```solution-text
1. Le montant du loyer, son indexation et le dépôt de garantie.
2. La destination du bail : l'activité de réparation et de vente de vélos doit être autorisée.
3. La répartition des charges, taxes et travaux entre propriétaire et locataire.
4. La durée et les conditions de résiliation (bail 3-6-9).
5. La conformité du local : accessibilité, sécurité pour l'accueil du public, possibilité de stocker
   des vélos et de faire du bruit (outillage).
```
"""

M4_L3 = r"""
## Le lancement commercial

Une entreprise peut avoir un excellent produit et échouer faute de **clients**. Le lancement commercial se prépare avant l'ouverture.

## Créer de l'attente avant l'ouverture

Nora commence à communiquer **deux mois avant** l'ouverture :

- un **compte Instagram** qui montre la transformation des vélos (avant / après), les coulisses des travaux de l'atelier ;
- une **page web** simple avec l'offre, l'adresse, la date d'ouverture et une inscription à la liste d'attente ;
- sa **fiche d'établissement Google** créée dès que possible ;
- des **affiches** chez les commerçants du quartier et dans les associations.

## L'inauguration

Une **inauguration** crée un événement : invitation des voisins, des associations cyclistes, des élus, de la presse locale, des entreprises du quartier. Nora propose un diagnostic gratuit des vélos ce jour-là, et une réduction pour les premiers clients.

## Les premiers clients

Les premiers clients sont précieux : ils donnent des **avis**, recommandent et permettent d'ajuster l'offre. Nora :

- soigne particulièrement chaque prestation ;
- demande systématiquement un **avis Google** aux clients satisfaits ;
- propose une **carte de fidélité** ;
- relance les 15 personnes intéressées lors du test au marché.

## La prospection des entreprises

Pour l'offre aux entreprises, Nora contacte directement les responsables RH et les services généraux des entreprises du quartier, avec une proposition claire : une journée d'atelier sur site par mois, à un tarif forfaitaire, qui encourage les salariés à venir à vélo. Les entreprises qui ont mis en place une démarche de mobilité durable sont des cibles privilégiées.

## Les partenariats

Des **partenariats** amplifient la visibilité : associations de cyclistes, écoles, résidences étudiantes, offices de tourisme, autres commerces complémentaires (un café qui accueille un dépôt de vélos à réparer).

## Mesurer et ajuster

Dès les premières semaines, Nora suit quelques indicateurs : nombre de clients par jour, panier moyen, provenance des clients (comment nous avez-vous connus ?), avis, délais de réparation. Elle compare avec son prévisionnel et **ajuste** : horaires d'ouverture, prix, actions de communication.

## À retenir

- La communication commence avant l'ouverture : réseaux sociaux, page web, fiche Google, affiches.
- Une inauguration crée un événement et attire les premiers clients.
- Les premiers clients sont soignés, sollicités pour des avis et fidélisés.
- Prospection directe des entreprises, partenariats et suivi des indicateurs complètent le lancement.

## Exercices

### Exercice 1 — Plan de lancement

Proposez cinq actions de lancement, avec leur calendrier, pour le café-librairie qui ouvre dans trois mois.

```solution-text
M-3 : créer la fiche Google, un compte Instagram montrant les travaux et le choix des livres.
M-2 : lancer une campagne de financement participatif avec cartes de fidélité en contrepartie.
M-1 : partenariats avec les écoles et associations du quartier ; affiches chez les commerçants.
Ouverture : inauguration avec une rencontre d'auteur local et la presse locale.
M+1 : demander des avis aux premiers clients, lancer un club de lecture mensuel, suivre la fréquentation
et le panier moyen par rapport au prévisionnel.
```
"""

M5_L1 = r"""
## Piloter son entreprise

Une fois l'entreprise lancée, le créateur devient **dirigeant** : il doit piloter l'activité, et pas seulement produire. Beaucoup de créateurs, absorbés par le quotidien, découvrent trop tard une difficulté financière.

## Le tableau de bord

Un **tableau de bord** rassemble chaque mois quelques indicateurs clés, comparés au prévisionnel :

| Indicateur | Prévu (avril) | Réalisé | Écart |
|---|---|---|---|
| Chiffre d'affaires | 8 500 € | 7 900 € | -7 % |
| Nombre de réparations | 150 | 165 | +10 % |
| Panier moyen réparation | 45 € | 38 € | -16 % |
| Vélos vendus | 10 | 8 | -20 % |
| Trésorerie fin de mois | 9 000 € | 7 200 € | -20 % |

L'analyse des écarts guide les décisions : beaucoup de réparations mais un panier moyen plus faible que prévu indique des réparations simples ; Nora décide de proposer systématiquement une révision complète et des accessoires.

## Suivre sa trésorerie

La **trésorerie** est le premier indicateur de survie. Nora la suit **chaque semaine** :

- solde du compte bancaire ;
- encaissements attendus (factures des entreprises clientes) ;
- décaissements prévus (loyer, fournisseurs, salaires, cotisations, remboursement d'emprunt, TVA).

Elle anticipe la saison basse (janvier-février) en constituant une réserve pendant l'été.

## Les délais de paiement

Les entreprises clientes paient souvent à 30 jours. Ce décalage pèse sur la trésorerie. Nora facture dès la prestation, indique clairement l'échéance et relance rapidement en cas de retard. Elle négocie aussi des délais avec ses propres fournisseurs.

## Les obligations comptables et fiscales

- Tenir une **comptabilité** et établir les comptes annuels (avec l'expert-comptable pour une société).
- Déclarer et payer la **TVA** selon le régime de l'entreprise.
- Payer l'**impôt sur les sociétés** (ou l'impôt sur le revenu selon le statut), la **cotisation foncière des entreprises** et les **cotisations sociales**.
- Approuver les comptes et les déposer, selon la forme de la société.

Un **calendrier fiscal et social** évite les oublis et les pénalités.

## Se faire accompagner dans la durée

Les premières années, le dirigeant gagne à rester entouré : expert-comptable, parrain du réseau de prêt d'honneur, club d'entrepreneurs, conseiller bancaire. Les difficultés repérées tôt se traitent beaucoup plus facilement.

## À retenir

- Le créateur devient dirigeant : il pilote l'activité avec un tableau de bord mensuel.
- L'analyse des écarts avec le prévisionnel guide les décisions.
- La trésorerie se suit chaque semaine, en anticipant saisons basses et délais de paiement.
- Calendrier fiscal et social, et accompagnement durable par des experts et des pairs.

## Exercices

### Exercice 1 — Analyser un écart

En juin, le chiffre d'affaires de Roue Libre est conforme au prévisionnel, mais la trésorerie est inférieure de 4 000 € à la prévision. Proposez trois explications possibles et une action pour chacune.

```solution-text
1. Des entreprises clientes n'ont pas encore payé leurs factures : relancer et vérifier les échéances.
2. Un achat de stock plus important que prévu (vélos pour l'été) : vérifier que le stock se vendra et
   ajuster les prochains achats.
3. Une échéance non prévue (TVA, cotisations, assurance annuelle) : mettre à jour le calendrier et le plan
   de trésorerie pour anticiper les prochaines.
```
"""

M5_L2 = r"""
## Faire face aux difficultés

Toute entreprise traverse des difficultés : baisse des ventes, client qui ne paie pas, fournisseur défaillant, problème de santé du dirigeant. Les repérer tôt et réagir vite fait souvent la différence.

## Les signaux d'alerte

- Une trésorerie qui baisse **plusieurs mois de suite**.
- Des retards de paiement des **fournisseurs**, des **cotisations** ou des **impôts**.
- Un chiffre d'affaires durablement inférieur au **seuil de rentabilité**.
- Un découvert bancaire permanent.
- Une dépendance à un **client unique** qui représente une grande part du chiffre d'affaires.

## Les premières mesures

- **Réduire les charges** non indispensables.
- **Relancer les clients** et accélérer les encaissements.
- **Négocier** des délais avec les fournisseurs, un report d'échéances avec la banque, un échéancier avec l'URSSAF ou les impôts (des dispositifs existent pour les entreprises en difficulté passagère).
- **Développer** le chiffre d'affaires : nouvelles offres, nouveaux clients, actions commerciales.

## Demander de l'aide tôt

Des dispositifs accompagnent les dirigeants en difficulté, de manière confidentielle :

- l'**expert-comptable** et le **conseiller bancaire** ;
- les **CCI** et **CMA**, qui proposent souvent un accompagnement des entreprises en difficulté ;
- le **tribunal de commerce** (ou tribunal judiciaire selon l'activité), qui dispose de procédures préventives confidentielles (mandat ad hoc, conciliation) et de dispositifs d'écoute des chefs d'entreprise ;
- des associations d'aide aux dirigeants en difficulté.

Plus la demande d'aide est précoce, plus les solutions sont nombreuses.

## Prendre soin du dirigeant

Le dirigeant est la principale **ressource** de la jeune entreprise. Le surmenage, l'isolement et le stress financier sont fréquents chez les créateurs. Garder du temps de repos, s'entourer, partager ses difficultés avec des pairs et ne pas hésiter à consulter un professionnel de santé si nécessaire fait partie de la bonne gestion de l'entreprise.

## Se développer

Quand l'activité se stabilise, Nora envisage des **étapes de croissance** : embaucher un mécanicien, ouvrir un second atelier, proposer de la location de vélos, développer l'offre aux entreprises. Chaque étape se prépare comme un mini-projet : étude de la demande, prévisionnel, financement. Croître trop vite, sans trésorerie suffisante, est un risque classique.

## À retenir

- Trésorerie en baisse, retards de paiement, chiffre d'affaires sous le seuil sont des signaux d'alerte.
- Réduire les charges, accélérer les encaissements, négocier les échéances, relancer l'activité.
- Demander de l'aide tôt : expert-comptable, banque, CCI, CMA, procédures préventives confidentielles.
- Le dirigeant prend soin de lui ; la croissance se prépare comme un projet.

## Exercices

### Exercice 1 — Réagir à une alerte

Depuis trois mois, la trésorerie du food truck baisse et le dirigeant a payé ses cotisations avec retard. Proposez un plan d'action en quatre points.

```solution-text
1. Faire immédiatement le point avec l'expert-comptable sur la trésorerie et les échéances à venir.
2. Contacter l'URSSAF pour demander un échéancier avant que les retards ne s'aggravent.
3. Réduire les charges non indispensables et analyser les emplacements : abandonner les moins rentables,
   en tester de nouveaux (zones de bureaux, événements privés).
4. Solliciter l'accompagnement de la CCI ou de la CMA et, si la situation persiste, se renseigner sur les
   procédures préventives confidentielles du tribunal.
```
"""

M5_L3 = r"""
## Le mini-projet

Vous allez construire le **dossier de création** d'une entreprise de votre choix : un projet personnel, une idée que vous aimeriez tester, ou Roue Libre. Ce dossier est une version simplifiée d'un business plan. Comptez trois heures environ.

## Étape 1 : le projet et sa validation

- Présentez l'idée, le porteur (compétences, manques, motivations) et le besoin auquel le projet répond.
- Décrivez un **test** réalisé ou prévu (entretiens clients, page d'intérêt, test terrain), avec ses résultats ou les critères de succès.

## Étape 2 : le marché et le modèle

- Segmentez les clients et analysez trois concurrents.
- Remplissez le **Business Model Canvas** (neuf blocs).
- Fixez vos prix en croisant coûts, concurrence et valeur perçue.

## Étape 3 : les chiffres

- Le **plan de financement** initial (besoins et ressources, avec un fonds de roulement).
- Un **compte de résultat** simplifié de la première année.
- Le **seuil de rentabilité** et sa traduction en objectif quotidien ou mensuel.
- Un scénario pessimiste et ses conséquences.

## Étape 4 : le cadre

- Le **statut juridique** retenu et sa justification.
- Les principales **formalités** et obligations.
- Les **financements** visés.

## Étape 5 : le lancement

- Un plan de lancement sur trois mois.
- Le tableau de bord de cinq indicateurs que vous suivrez chaque mois.

## Étape 6 : le pitch

Préparez un pitch de trois minutes : problème, solution, preuve, marché, modèle, équipe, besoins.

## À retenir

- Un dossier de création relie validation, marché, modèle, chiffres, cadre juridique et lancement.
- Les chiffres reposent sur des hypothèses justifiées et un scénario pessimiste.
- Le pitch synthétise le projet pour convaincre.

## Corrigé indicatif

```solution-text
Un dossier réussi contient : un besoin démontré par au moins un test concret ; des clients segmentés et une
analyse honnête des concurrents ; un canvas cohérent avec une proposition de valeur claire ; des prix
justifiés ; un plan de financement équilibré incluant un fonds de roulement ; un compte de résultat sans
coût oublié (assurances, comptable, cotisations) ; un seuil de rentabilité traduit en objectif concret ;
un scénario pessimiste avec des mesures ; un statut justifié par la situation ; un plan de lancement et
un tableau de bord. Erreurs fréquentes : chiffre d'affaires non justifié, oubli du fonds de roulement,
« pas de concurrents ».
```

Bravo : vous disposez maintenant d'une méthode complète pour transformer une idée en entreprise.
"""

QUIZ_M1 = [
    ("single", "Qu'est-ce qui donne de la valeur à une idée d'entreprise ?", None,
     ["Son originalité seule", "Un besoin réel de clients prêts à payer", "Un beau logo", "Un nom court"], [1],
     "Sans clients prêts à payer, même une idée brillante ne fait pas une entreprise."),
    ("multiple", "Quelles sont des sources d'idées d'entreprise ?", None,
     ["Un problème vécu", "Une compétence maîtrisée", "La reprise d'une entreprise existante", "Copier une marque protégée"], [0, 1, 2],
     "Problèmes, compétences, évolutions sociales et reprises sont des sources légitimes."),
    ("single", "Pourquoi identifier ses manques en tant que porteur de projet ?", None,
     ["Pour renoncer", "Pour les combler par la formation, un associé ou un accompagnement", "Pour les cacher aux banques", "Par obligation légale"], [1],
     "Connaître ses manques permet d'y répondre avant qu'ils ne deviennent un problème."),
    ("single", "Quelle question d'entretien client est la plus fiable ?", None,
     ["« Achèteriez-vous mon produit ? »", "« La dernière fois que vous avez eu ce problème, qu'avez-vous fait ? »",
      "« Trouvez-vous l'idée bonne ? »", "« Me soutiendriez-vous ? »"], [1],
     "Le comportement réel passé est plus fiable que les intentions déclarées."),
    ("single", "Quel est le signal le plus fiable de la demande ?", None,
     ["Un « j'aime » sur les réseaux", "Une précommande ou un acompte", "Un avis favorable d'un proche", "Une intention déclarée"], [1],
     "Quand le client paie, l'intérêt est réel."),
    ("single", "Qu'est-ce qu'un pivot ?", None,
     ["Un outil de mécanique", "Une évolution de l'idée suite aux tests", "Un statut juridique", "Une aide publique"], [1],
     "Les tests peuvent révéler un besoin différent qui fait évoluer le projet."),
    ("single", "Où trouver des données gratuites sur la population et les entreprises d'un territoire ?", None,
     ["À l'INSEE", "Chez un concurrent", "Sur un forum", "Nulle part"], [0],
     "L'INSEE publie de nombreuses données ; CCI, CMA et fédérations complètent."),
    ("single", "Les trottinettes en libre-service sont pour un atelier vélo des concurrents :", None,
     ["Directs", "Indirects", "Inexistants", "Partenaires obligatoires"], [1],
     "Ils répondent au même besoin de mobilité d'une autre façon."),
    ("multiple", "Comment estimer un chiffre d'affaires ?", None,
     ["Par le marché (clients potentiels x part captable x dépense)", "Par la capacité de production",
      "En retenant l'estimation la plus prudente", "En prenant le chiffre le plus élevé possible"], [0, 1, 2],
     "On croise les méthodes et on retient une hypothèse prudente avec une montée en puissance."),
    ("true_false", "Les projets accompagnés par un réseau de création résistent généralement mieux.", None,
     ["Vrai", "Faux"], [0],
     "Vrai : l'accompagnement aide à éviter les erreurs fréquentes et à mieux préparer le projet."),
]

QUIZ_M2 = [
    ("single", "Que décrit le modèle économique ?", None,
     ["Le logo", "Comment l'entreprise crée de la valeur et gagne de l'argent", "Le statut juridique", "Le règlement intérieur"], [1],
     "Le Business Model Canvas le résume en neuf blocs."),
    ("single", "Combien de blocs compte le Business Model Canvas ?", None,
     ["Trois", "Neuf", "Douze", "Vingt"], [1],
     "Segments, proposition de valeur, canaux, relation, revenus, ressources, activités, partenaires, coûts."),
    ("single", "Pourquoi des revenus récurrents sont-ils précieux ?", None,
     ["Ils sont plus élevés", "Ils stabilisent la trésorerie", "Ils évitent les impôts", "Ils remplacent les clients"], [1],
     "Les abonnements apportent des encaissements réguliers et prévisibles."),
    ("single", "Que donne l'approche du prix par les coûts ?", None,
     ["Un prix plafond", "Un prix plancher", "Le prix du concurrent", "La valeur perçue"], [1],
     "En dessous du coût de revient majoré de la marge, on perd de l'argent."),
    ("single", "Coût de revient 42 €, marge de 20 % du prix : quel prix HT ?", None,
     ["50,40 €", "52,50 €", "62 €", "42,20 €"], [1],
     "Prix = coût / (1 - taux de marge) = 42 / 0,8 = 52,50 €."),
    ("single", "Comment affiche-t-on les prix aux particuliers ?", None,
     ["Hors taxes", "Toutes taxes comprises", "Sans prix", "En dollars"], [1],
     "Les prix affichés aux consommateurs sont TTC ; on raisonne en HT avec les professionnels."),
    ("single", "Quelle est la différence entre taux de marge et taux de marque ?", None,
     ["Aucune", "Marge rapportée au coût d'achat ou au prix de vente", "L'un concerne la TVA", "L'un concerne les salaires"], [1],
     "Taux de marge : marge / coût d'achat ; taux de marque : marge / prix de vente."),
    ("single", "Quelle partie du business plan est souvent la seule lue en entier ?", None,
     ["Les annexes", "Le résumé", "Le compte de résultat", "Le CV"], [1],
     "Le résumé se rédige en dernier et se soigne particulièrement."),
    ("multiple", "Que regarde un banquier dans un business plan ?", None,
     ["Le réalisme des hypothèses", "L'apport personnel", "La capacité de remboursement", "La couleur du document"], [0, 1, 2],
     "Il cherche à savoir si l'entreprise pourra rembourser."),
    ("single", "Que pensent les financeurs de « nous n'avons pas de concurrents » ?", None,
     ["C'est rassurant", "C'est inquiétant : soit le marché n'existe pas, soit l'analyse est insuffisante", "C'est obligatoire", "C'est sans importance"], [1],
     "Une analyse honnête de la concurrence crédibilise le projet."),
]

QUIZ_M3 = [
    ("single", "À quoi sert le fonds de roulement dans le plan de financement ?", None,
     ["À payer les vacances", "À financer le décalage entre dépenses et encaissements des premiers mois",
      "À rembourser l'apport", "À acheter des actions"], [1],
     "L'oublier est une cause fréquente de difficultés au démarrage."),
    ("single", "Matériel de 12 000 € amorti sur 5 ans : quel amortissement annuel ?", None,
     ["1 200 €", "2 400 €", "6 000 €", "12 000 €"], [1],
     "Le coût est réparti sur la durée d'utilisation : 12 000 / 5 = 2 400 € par an."),
    ("single", "Pourquoi un plan de trésorerie en plus du compte de résultat ?", None,
     ["Pour doubler le travail", "Parce qu'un résultat positif n'empêche pas une caisse vide certains mois",
      "Par obligation fiscale", "Pour calculer la TVA"], [1],
     "Saisonnalité et décalages de paiement peuvent vider la trésorerie."),
    ("single", "Lequel est une charge fixe ?", None,
     ["Les pièces détachées", "Le loyer", "Les commissions de paiement", "L'achat de vélos à revendre"], [1],
     "Le loyer ne dépend pas du niveau d'activité."),
    ("single", "Charges fixes 50 000 €, charges variables 35 % : quel seuil de rentabilité ?", None,
     ["50 000 €", "Environ 76 900 €", "135 000 €", "17 500 €"], [1],
     "50 000 / (1 - 0,35) = 50 000 / 0,65 ≈ 76 900 €."),
    ("single", "À quoi sert le scénario pessimiste ?", None,
     ["À décourager les financeurs", "À vérifier que l'entreprise peut survivre à un démarrage lent", "À rien", "À calculer la TVA"], [1],
     "Il prépare les mesures à prendre si les ventes sont inférieures aux prévisions."),
    ("single", "Qu'est-ce qu'un prêt d'honneur ?", None,
     ["Un prêt bancaire à taux élevé", "Un prêt personnel à taux zéro, sans garantie, accordé au créateur",
      "Une subvention à rembourser", "Un don d'un proche"], [1],
     "Il renforce les fonds propres et rassure la banque, souvent avec un parrainage."),
    ("single", "Pourquoi l'apport personnel est-il important ?", None,
     ["Il remplace tous les autres financements", "Il montre l'engagement et facilite les autres financements", "Il est obligatoire pour tous les statuts", "Il est déductible"], [1],
     "Les banques attendent souvent un apport significatif."),
    ("multiple", "Quelles sont des sources de financement possibles ?", None,
     ["Prêt bancaire", "Financement participatif", "Aides publiques", "Les acomptes non versés de clients hypothétiques"], [0, 1, 2],
     "On combine souvent apport, prêt d'honneur, prêt bancaire, aides et financement participatif."),
    ("true_false", "Les conditions des aides à la création restent identiques d'une année sur l'autre.", None,
     ["Vrai", "Faux"], [1],
     "Faux : elles évoluent ; on vérifie auprès des organismes et des sites officiels."),
]

QUIZ_M4 = [
    ("single", "Que détermine le statut juridique ?", None,
     ["La couleur de l'enseigne", "La responsabilité, le régime social, la fiscalité et les formalités", "Le prix des produits", "Le nombre de clients"], [1],
     "Le choix dépend du projet, des associés et de la situation personnelle."),
    ("single", "Le président d'une SASU relève du régime :", None,
     ["Des travailleurs indépendants", "Des assimilés salariés", "Des fonctionnaires", "Des étudiants"], [1],
     "Il bénéficie d'une protection proche des salariés, hors assurance chômage."),
    ("single", "Quelle est une limite de la micro-entreprise ?", None,
     ["Des formalités complexes", "Les charges ne sont pas déductibles", "Elle est réservée aux sociétés", "Elle impose un capital élevé"], [1],
     "Les cotisations portent sur le chiffre d'affaires, même si les achats sont importants."),
    ("single", "Dans une société comme la SAS, la responsabilité des associés est en principe :", None,
     ["Illimitée", "Limitée à leurs apports", "Inexistante", "Partagée avec l'État"], [1],
     "Sauf faute de gestion ou caution personnelle donnée à la banque."),
    ("single", "Où effectue-t-on les formalités de création ?", None,
     ["À la mairie", "Sur le guichet unique géré par l'INPI", "Au commissariat", "À la poste"], [1],
     "Depuis 2023, toutes les formalités passent par le guichet unique en ligne."),
    ("multiple", "Quelles étapes concernent la création d'une société ?", None,
     ["Rédiger les statuts", "Déposer le capital", "Publier une annonce légale", "Obtenir un permis de conduire"], [0, 1, 2],
     "Puis dépôt du dossier et obtention du Kbis."),
    ("single", "Pourquoi vérifier le nom avant de le choisir ?", None,
     ["Par superstition", "Pour éviter d'utiliser une marque déjà protégée", "Par obligation fiscale", "Pour payer moins d'impôts"], [1],
     "Une recherche INPI et un dépôt de marque protègent l'entreprise."),
    ("single", "Quelle est la durée habituelle d'un bail commercial ?", None,
     ["Un an", "Neuf ans, résiliable par le locataire tous les trois ans", "Trois mois", "À vie"], [1],
     "C'est le bail dit « 3-6-9 », encadré par le Code de commerce."),
    ("single", "Quand commencer à communiquer sur une ouverture ?", None,
     ["Le jour de l'ouverture", "Plusieurs semaines avant", "Un an après", "Jamais"], [1],
     "Créer de l'attente avant l'ouverture attire les premiers clients."),
    ("single", "Pourquoi demander des avis aux premiers clients ?", None,
     ["Par politesse uniquement", "Pour renforcer la visibilité et la confiance", "Par obligation légale", "Pour les facturer"], [1],
     "Les avis en ligne influencent fortement les futurs clients."),
]

QUIZ_M5 = [
    ("single", "À quoi sert un tableau de bord mensuel ?", None,
     ["À décorer le bureau", "À comparer le réalisé au prévisionnel et décider", "À remplacer la comptabilité", "À calculer les salaires"], [1],
     "L'analyse des écarts guide les décisions."),
    ("single", "À quelle fréquence suivre sa trésorerie ?", None,
     ["Une fois par an", "Chaque semaine", "Jamais", "Tous les cinq ans"], [1],
     "La trésorerie est le premier indicateur de survie d'une jeune entreprise."),
    ("single", "Beaucoup de réparations mais un panier moyen faible : quelle action ?", None,
     ["Fermer", "Proposer davantage de révisions complètes et d'accessoires", "Baisser les prix", "Arrêter les réparations"], [1],
     "On agit sur le panier moyen avec des ventes additionnelles."),
    ("multiple", "Quels sont des signaux d'alerte ?", None,
     ["Trésorerie en baisse plusieurs mois", "Retards de paiement des cotisations", "Dépendance à un client unique", "Un avis positif"], [0, 1, 2],
     "Ces signaux appellent une réaction rapide."),
    ("single", "Que faire en cas de difficulté à payer ses cotisations ?", None,
     ["Ne rien dire", "Contacter l'URSSAF pour demander un échéancier", "Fermer l'entreprise", "Changer de banque"], [1],
     "Des solutions existent pour les difficultés passagères, à condition d'agir tôt."),
    ("single", "Les procédures préventives du tribunal de commerce sont :", None,
     ["Publiques et humiliantes", "Confidentielles, comme le mandat ad hoc ou la conciliation", "Réservées aux grandes entreprises", "Des sanctions"], [1],
     "Elles aident le dirigeant à négocier avec ses créanciers avant une situation critique."),
    ("single", "Quand demander de l'aide ?", None,
     ["Le plus tard possible", "Le plus tôt possible", "Jamais", "Après la faillite"], [1],
     "Plus la demande est précoce, plus les solutions sont nombreuses."),
    ("single", "Pourquoi le dirigeant doit-il prendre soin de lui ?", None,
     ["Ce n'est pas utile", "Il est la principale ressource de la jeune entreprise", "Par obligation légale", "Pour éviter les impôts"], [1],
     "Surmenage et isolement fragilisent l'entreprise ; s'entourer fait partie de la bonne gestion."),
    ("single", "Quel est un risque classique de la croissance ?", None,
     ["Croître trop vite sans trésorerie suffisante", "Avoir trop de clients satisfaits", "Payer ses fournisseurs à l'heure", "Embaucher un expert-comptable"], [0],
     "Chaque étape de croissance se prépare comme un projet, avec son financement."),
    ("single", "Que doit contenir le scénario pessimiste du dossier de création ?", None,
     ["Rien de particulier", "Ses conséquences et les mesures à prendre", "Uniquement des chiffres optimistes", "Le logo"], [1],
     "Il montre la capacité du projet à résister à un démarrage difficile."),
]

MODULES = [
    {"position": 1, "title": "De l'idée au projet", "status": "published",
     "description": "Idée, porteur de projet, validation et étude de marché.",
     "lessons": [
         ("idee-porteur", "L'idée et le porteur de projet", "Sources d'idées, cohérence, accompagnement.", M1_L1, 30),
         ("valider", "Valider son idée", "Entretiens clients, tests, MVP, pivot.", M1_L2, 30),
         ("etude-marche", "L'étude de marché", "Données, clients, concurrents, chiffre d'affaires.", M1_L3, 35),
     ], "quiz": ("Quiz — De l'idée au projet", QUIZ_M1)},
    {"position": 2, "title": "Modèle économique et business plan", "status": "published",
     "description": "Business Model Canvas, prix et business plan.",
     "lessons": [
         ("modele-economique", "Le modèle économique", "Business Model Canvas, proposition de valeur.", M2_L1, 30),
         ("prix", "Fixer ses prix", "Coûts, concurrence, valeur, TVA, marges.", M2_L2, 35),
         ("business-plan", "Le business plan", "Structure, financeurs, pitch.", M2_L3, 30),
     ], "quiz": ("Quiz — Modèle économique et business plan", QUIZ_M2)},
    {"position": 3, "title": "Chiffres et financement", "status": "published",
     "description": "Prévisionnel, seuil de rentabilité et financements.",
     "lessons": [
         ("previsionnel", "Le prévisionnel financier", "Plan de financement, résultat, trésorerie.", M3_L1, 35),
         ("seuil", "Le seuil de rentabilité", "Charges fixes et variables, scénarios.", M3_L2, 30),
         ("financer", "Financer son projet", "Apport, prêt d'honneur, banque, aides.", M3_L3, 30),
     ], "quiz": ("Quiz — Chiffres et financement", QUIZ_M3)},
    {"position": 4, "title": "Créer et lancer", "status": "published",
     "description": "Statut juridique, formalités et lancement commercial.",
     "lessons": [
         ("statut", "Choisir son statut", "EI, micro, EURL, SASU, SARL, SAS.", M4_L1, 35),
         ("formalites", "Les formalités", "Guichet unique, nom, bail, obligations.", M4_L2, 30),
         ("lancement", "Le lancement commercial", "Avant l'ouverture, premiers clients.", M4_L3, 30),
     ], "quiz": ("Quiz — Créer et lancer", QUIZ_M4)},
    {"position": 5, "title": "Piloter et durer", "status": "published",
     "description": "Tableau de bord, difficultés, croissance et mini-projet.",
     "lessons": [
         ("piloter", "Piloter son entreprise", "Tableau de bord, trésorerie, obligations.", M5_L1, 30),
         ("difficultes", "Faire face aux difficultés", "Alertes, mesures, aides, croissance.", M5_L2, 30),
         ("mini-projet", "Mini-projet : votre dossier de création", "Un business plan simplifié.", M5_L3, 50),
     ], "quiz": ("Quiz — Piloter et durer", QUIZ_M5)},
]
