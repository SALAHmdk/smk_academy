"""Contenu de la formation « Accueil client et tourisme » (SMK Academy).

Fil rouge : Sofia, réceptionniste à l'« Hôtel des Remparts », hôtel trois étoiles de 40 chambres à
Carcassonne, ville très touristique qui accueille une clientèle française et internationale. Elle gère
l'accueil physique et téléphonique, les réservations, les demandes et les réclamations.
`scripts/build_seed.py --content accueil_tourisme --json` produit content/build/accueil-tourisme.json.
"""

COURSE = {
    "slug": "accueil-tourisme",
    "title": "Accueil client et tourisme",
    "subtitle": "Les bons réflexes de l'accueil.",
    "description": (
        "Développez les compétences essentielles de l'accueil : posture professionnelle, accueil physique "
        "et téléphonique, communication écrite, découverte des besoins, conseil et information touristique, "
        "traitement des réclamations, situations multilingues et interculturelles, accessibilité et "
        "fidélisation. Vous suivez Sofia, réceptionniste dans un hôtel d'une ville touristique. Chaque "
        "leçon propose des exercices corrigés et chaque module se termine par un quiz noté sur 20."
    ),
    "category": "Business et entrepreneuriat",
    "category_slug": "business-entrepreneuriat",
    "topic": "Tourisme",
    "cover_label": "Tour",
    "level": "debutant",
    "duration_minutes": 300,
    "objectives": [
        "Adopter une posture d'accueil professionnelle",
        "Accueillir un client en face à face, au téléphone et par écrit",
        "Conseiller et informer les visiteurs",
        "Traiter une réclamation avec méthode",
        "Communiquer en situation multilingue et interculturelle",
    ],
    "prerequisites": ["Aucun prérequis"],
    "status": "published",
    "is_premium": True,
    "position": 90,
}

M1_L1 = r"""
## L'importance de l'accueil

L'**accueil** est le premier contact entre un client et un établissement. En quelques secondes, le client se forge une **première impression** qui influence toute son expérience : un accueil chaleureux fait oublier une chambre un peu petite ; un accueil froid gâche un séjour dans une chambre parfaite.

À l'Hôtel des Remparts, Sofia est souvent la première et la dernière personne que voient les clients. Elle représente l'image de tout l'établissement.

## Les enjeux de l'accueil

- **La satisfaction** du client et son envie de revenir.
- **La réputation** : les clients partagent leur expérience sur les plateformes d'avis, qui influencent fortement les futurs clients dans le tourisme.
- **Le chiffre d'affaires** : un client bien accueilli consomme davantage (petit-déjeuner, bar, prolongation) et recommande l'établissement.
- **L'ambiance de travail** : un accueil de qualité crée des relations plus sereines.

## Les métiers de l'accueil dans le tourisme

| Métier | Missions |
|---|---|
| **Réceptionniste** | Arrivées et départs, réservations, facturation, informations |
| **Concierge** | Services personnalisés : réservations de restaurants, spectacles, transports |
| **Agent d'accueil touristique** | Information des visiteurs dans un office de tourisme |
| **Guide-conférencier** | Visites commentées (métier réglementé pour certains sites) |
| **Hôte ou hôtesse d'accueil** | Accueil dans les musées, sites, salons, événements |
| **Agent de réservation** | Gestion des réservations à distance |

Les compétences abordées dans cette formation sont communes à tous ces métiers, et utiles dans tout métier en contact avec la clientèle.

## Les qualités attendues

- **Le sens du service** : aimer aider et faire plaisir.
- **L'écoute** et l'**empathie** : comprendre les besoins et les émotions du client.
- **La patience** et la **maîtrise de soi**, même face à un client difficile.
- **La rigueur** : réservations, facturation, informations exactes.
- **La réactivité** et l'**adaptabilité** : imprévus, demandes inhabituelles.
- **La discrétion** : respect de la vie privée des clients.
- **Les langues** et l'**ouverture culturelle**.
- **La connaissance** de l'établissement et de la région.

## Le client au centre

Chaque client est unique : un couple en voyage de noces, une famille avec de jeunes enfants, un commercial en déplacement, un groupe de randonneurs, une personne en situation de handicap. Sofia adapte son accueil à chacun, tout en garantissant à tous la même qualité de service et le même respect, **sans discrimination**.

## À retenir

- L'accueil crée la première impression, qui influence toute l'expérience du client.
- Il conditionne la satisfaction, la réputation en ligne et le chiffre d'affaires.
- Sens du service, écoute, patience, rigueur, réactivité, discrétion et ouverture culturelle sont essentiels.
- Chaque client est unique ; on adapte l'accueil sans jamais discriminer.

## Exercices

### Exercice 1 — Identifier des besoins

Pour chacun de ces clients, indiquez une attente probable : (a) un commercial qui arrive à 22 h après une journée de réunions ; (b) une famille avec deux jeunes enfants ; (c) un couple de touristes japonais qui visite la Cité pour la première fois.

```solution-text
(a) Un enregistrement rapide et efficace, une chambre calme, éventuellement une solution pour dîner
    tardivement et un petit-déjeuner tôt le lendemain.
(b) Des informations sur les équipements pour enfants (lit bébé, chaise haute), les activités familiales
    et la sécurité, avec un accueil patient et souriant.
(c) Des informations claires sur la visite de la Cité (horaires, itinéraire, points d'intérêt), si
    possible en anglais ou avec des documents traduits, et une attention à leurs habitudes culturelles.
```
"""

M1_L2 = r"""
## La posture professionnelle

La **posture** désigne l'ensemble des attitudes, gestes et comportements qui montrent au client qu'il est le bienvenu et entre de bonnes mains.

## La communication non verbale

Une grande partie du message passe par le **non-verbal** :

| Élément | Attitude positive | Attitude à éviter |
|---|---|---|
| **Regard** | Regarder le client, établir le contact visuel | Fixer son écran, regarder ailleurs |
| **Sourire** | Sourire sincère dès l'arrivée du client | Visage fermé, sourire forcé |
| **Posture** | Debout ou assis droit, ouvert, face au client | Avachi, bras croisés, dos tourné |
| **Gestes** | Gestes ouverts, montrer avec la main ouverte | Pointer du doigt, gestes brusques |
| **Distance** | Distance confortable, adaptée à la culture du client | Trop près ou trop loin |
| **Voix** | Ton chaleureux, débit posé, volume adapté | Ton sec, débit rapide, voix trop forte |

Le **sourire** s'entend même au téléphone : la voix devient plus chaleureuse.

## La présentation

- **Tenue** propre, soignée, conforme aux règles de l'établissement (uniforme, badge avec prénom).
- **Hygiène** irréprochable.
- **Poste de travail** rangé : un comptoir encombré donne une impression de désordre.

## Les règles de la règle des « 4 × 20 »

Une règle souvent citée dans les métiers de l'accueil rappelle l'importance des premiers instants : les **20 premières secondes**, les **20 premiers mots**, les **20 premiers gestes** et les **20 centimètres** du visage (le sourire et le regard). C'est un moyen mnémotechnique : tout se joue dans les premiers instants.

## Le langage professionnel

- **Vouvoiement** par défaut, sauf usage particulier de l'établissement.
- Formules de **politesse** : bonjour, s'il vous plaît, merci, je vous en prie, au revoir.
- Un vocabulaire **positif** : « Je vais me renseigner » plutôt que « Je ne sais pas » ; « Votre chambre sera prête à 15 h » plutôt que « Votre chambre n'est pas prête ».
- Éviter le **jargon** (« votre late check-out est confirmé » → « vous pourrez libérer la chambre à 14 h »).
- Éviter les formules **familières** (« pas de souci », « ça marche ») dans un cadre professionnel exigeant.

```text
À éviter : « C'est pas possible, le restaurant est complet. »
Préférable : « Le restaurant est complet ce soir. Je peux vous proposer une table demain à 20 h,
ou vous conseiller une excellente adresse à cinq minutes à pied. »
```

## La gestion du stress

Les périodes d'affluence (arrivées de groupes, départs du matin) sont stressantes. Sofia reste **calme** : elle respire, traite les clients un par un, salue d'un regard ou d'un mot ceux qui attendent (« Je suis à vous dans un instant ») et demande de l'aide si nécessaire. Elle ne montre jamais son agacement au client.

## La discrétion et la confidentialité

Sofia ne divulgue jamais le **numéro de chambre** d'un client à voix haute ou à un tiers, ni la présence d'un client à l'hôtel. Elle protège les **données personnelles** des clients (fiches, documents d'identité, moyens de paiement), conformément au RGPD.

## À retenir

- Le non-verbal (regard, sourire, posture, gestes, voix) transmet une grande partie du message.
- Tenue soignée, hygiène et poste de travail rangé participent à l'image.
- Le langage professionnel est poli, positif, clair et sans jargon.
- On reste calme en période d'affluence et on respecte la discrétion et la confidentialité.

## Exercices

### Exercice 1 — Reformuler positivement

Reformulez ces phrases de façon positive et professionnelle : (a) « Je ne sais pas » ; (b) « Ce n'est pas mon travail » ; (c) « Vous devez attendre » ; (d) « Pas de souci ».

```solution-text
(a) « Je vais me renseigner et je reviens vers vous tout de suite. »
(b) « Je vais vous mettre en relation avec la personne qui pourra vous aider. »
(c) « Je suis à vous dans un instant, merci de votre patience. »
(d) « Avec plaisir » ou « Bien sûr, je m'en occupe. »
```
"""

M1_L3 = r"""
## L'accueil physique étape par étape

L'accueil en face à face suit une **démarche** structurée, qui garantit au client une expérience agréable et efficace. On la résume souvent par la méthode des « 5 temps » de l'accueil.

## Les étapes de l'accueil

```text
1. Saluer : sourire, regard, « Bonjour Madame, bienvenue à l'Hôtel des Remparts »
2. Identifier : comprendre qui est le client et ce qu'il souhaite
   « Avez-vous une réservation ? À quel nom, s'il vous plaît ? »
3. Écouter et découvrir : questionner, reformuler les besoins
4. Répondre : apporter la réponse, le service, l'information
5. Conclure et prendre congé : vérifier la satisfaction, souhaiter un bon séjour
   « Avez-vous besoin d'autre chose ? Je vous souhaite un excellent séjour. »
```

## L'arrivée d'un client à l'hôtel (check-in)

```text
Sofia : « Bonjour Monsieur, bienvenue à l'Hôtel des Remparts. »
Client : « Bonjour, j'ai une réservation au nom de Martin. »
Sofia : « Je vous remercie, Monsieur Martin. Je vois une chambre double pour deux nuits, jusqu'à
dimanche. Est-ce bien cela ? »
Client : « Oui. »
Sofia : « Puis-je vous demander une pièce d'identité et une carte bancaire pour la garantie ? »
(Enregistrement)
Sofia : « Votre chambre est la 214, au deuxième étage ; l'ascenseur est sur votre droite. Le
petit-déjeuner est servi de 7 h à 10 h 30 dans la salle du rez-de-chaussée. Le wifi est gratuit,
voici les identifiants. Souhaitez-vous réserver une table pour le dîner ou avez-vous des questions
sur la Cité ? »
Client : « Non merci, c'est parfait. »
Sofia : « Je vous souhaite un excellent séjour. N'hésitez pas à appeler la réception, nous sommes
disponibles 24 heures sur 24. »
```

Sofia donne le numéro de chambre en **montrant la clé** ou en l'écrivant, plutôt qu'en l'annonçant à voix haute devant d'autres clients.

## Le départ (check-out)

Le départ est le **dernier souvenir** du séjour. Sofia :

- salue le client par son nom ;
- demande si le séjour s'est bien passé (et écoute vraiment la réponse) ;
- présente une facture **claire** et explique les éventuels suppléments ;
- propose une aide (taxi, bagages, itinéraire) ;
- remercie et invite à revenir.

## L'attente

Quand plusieurs clients se présentent en même temps :

- **saluer** d'un regard ou d'un mot chaque nouvel arrivant (« Bonjour, je suis à vous dans un instant ») ;
- traiter les clients **dans l'ordre** d'arrivée ;
- s'**excuser** pour l'attente et remercier de la patience ;
- ne pas répondre au téléphone au détriment du client présent (ou alors brièvement, en prenant les coordonnées pour rappeler).

## Les informations clés à connaître

Sofia connaît parfaitement son établissement : types de chambres, tarifs, services (petit-déjeuner, parking, accès pour personnes à mobilité réduite, animaux), horaires, conditions d'annulation, consignes de sécurité. Elle dispose d'un **classeur** ou d'un outil numérique avec toutes les informations utiles.

## À retenir

- L'accueil suit cinq temps : saluer, identifier, écouter et découvrir, répondre, conclure.
- Le check-in combine efficacité, informations pratiques et proposition de services.
- Le check-out est le dernier souvenir : écoute, facture claire, aide et remerciements.
- On salue les clients qui attendent, on les traite dans l'ordre et on connaît parfaitement son établissement.

## Exercices

### Exercice 1 — Compléter un accueil

Un client arrive alors que Sofia est au téléphone avec une personne qui veut réserver. Que doit-elle faire ?

```solution-text
Elle salue immédiatement le client d'un regard et d'un sourire, éventuellement d'un geste indiquant
qu'elle est à lui dans un instant. Si l'appel risque de durer, elle demande poliment à son interlocuteur
téléphonique la permission de le rappeler (en notant ses coordonnées et l'heure du rappel) ou de le mettre
en attente quelques instants, puis s'occupe du client présent. Elle s'excuse auprès du client pour
l'attente et le remercie de sa patience.
```
"""

M2_L1 = r"""
## L'accueil téléphonique

Au téléphone, le client ne voit ni le sourire ni l'expression du visage : tout passe par la **voix** et les **mots**. Un appel bien traité peut déboucher sur une réservation ; un appel mal traité fait fuir le client vers un concurrent.

## Décrocher

- Décrocher **rapidement** (idéalement avant la troisième sonnerie).
- **Sourire** avant de décrocher : il s'entend dans la voix.
- Se présenter avec la **formule d'accueil** de l'établissement :

```text
« Hôtel des Remparts, Sofia à votre service, bonjour. »
```

## Les règles de la communication téléphonique

- Une voix **claire**, un débit **posé**, une bonne **articulation**.
- Un ton **chaleureux** et dynamique.
- Des mots **simples**, des phrases courtes.
- **Écouter** sans interrompre et montrer qu'on écoute (« oui », « je comprends », « bien sûr »).
- **Reformuler** pour vérifier la compréhension.
- Utiliser le **nom** du client.
- Éviter les bruits parasites (mastiquer, taper fort sur le clavier, conversations en arrière-plan).

## Mettre en attente

```text
« Je vais vérifier les disponibilités. Puis-je vous mettre en attente quelques instants ? »
(Attendre la réponse)
« Merci de votre patience, Madame Leroy. J'ai bien une chambre disponible… »
```

On ne laisse jamais un client en attente trop longtemps sans revenir vers lui ; si la recherche prend du temps, on propose de **rappeler**.

## Transférer un appel

Avant de transférer, on **annonce** le transfert au client et on présente brièvement la demande à son collègue pour que le client n'ait pas à tout répéter.

## Prendre un message

Si la personne demandée n'est pas disponible, Sofia prend un **message complet** :

```text
Message pour : M. Garcia (directeur)
De : Mme Dubois, agence de voyages Soleil Tours
Téléphone : 04 00 00 00 00
Date et heure : mardi 10 h 15
Objet : demande de tarif pour un groupe de 25 personnes en mai
Rappel souhaité : aujourd'hui avant 17 h
Pris par : Sofia
```

(Coordonnées fictives.)

## La prise de réservation par téléphone

Sofia suit une démarche structurée : dates, nombre de personnes, type de chambre, besoins particuliers, tarif et conditions (annulation, garantie), coordonnées, récapitulatif, envoi d'une confirmation écrite.

## Conclure l'appel

```text
« Je récapitule : une chambre double du 12 au 14 juin, pour deux personnes, au tarif de … par nuit,
petit-déjeuner inclus. Vous recevrez la confirmation par email dans quelques minutes.
Avez-vous d'autres questions ? Je vous remercie de votre appel, Madame Leroy, et à très bientôt
à l'Hôtel des Remparts. »
```

On laisse le client **raccrocher en premier**.

## À retenir

- Au téléphone, tout passe par la voix et les mots : décrocher vite, sourire, formule d'accueil.
- Voix claire, débit posé, écoute active, reformulation et utilisation du nom du client.
- On demande l'autorisation avant une mise en attente et on annonce les transferts.
- Messages complets, réservations récapitulées et confirmées par écrit ; le client raccroche en premier.

## Exercices

### Exercice 1 — Prendre un message

Un client, M. Nguyen, appelle pour parler au responsable du restaurant, absent. Il souhaite organiser un dîner pour l'anniversaire de sa femme le samedi 20 avril, pour 8 personnes, avec un gâteau. Il est joignable au 06 00 00 00 00 l'après-midi. Rédigez le message.

```solution-text
Message pour : responsable du restaurant
De : M. Nguyen (client)
Téléphone : 06 00 00 00 00, joignable l'après-midi
Date et heure de l'appel : [date, heure]
Objet : demande de réservation pour un dîner d'anniversaire (son épouse), samedi 20 avril, 8 personnes,
avec un gâteau d'anniversaire
Action : rappeler M. Nguyen pour confirmer la disponibilité, le menu et le gâteau
Pris par : Sofia
```
"""

M2_L2 = r"""
## La communication écrite

Une grande partie des échanges avec les clients se fait par **écrit** : emails, messages sur les plateformes de réservation, messageries instantanées, réponses aux avis en ligne. L'écrit laisse une trace : il doit être **soigné**.

## Les règles d'un email professionnel

- Un **objet** clair : « Confirmation de votre réservation du 12 au 14 juin ».
- Une **formule d'appel** adaptée : « Madame, », « Bonjour Madame Leroy, ».
- Un message **structuré** : une idée par paragraphe, phrases courtes.
- Les **informations essentielles** faciles à repérer (dates, prix, horaires).
- Une **formule de politesse** et une **signature** complète (prénom, fonction, établissement, coordonnées).
- Une **relecture** attentive (orthographe, noms, dates, montants).
- Une réponse **rapide** (dans la journée si possible).

## Exemple de confirmation

```text
Objet : Confirmation de votre réservation – Hôtel des Remparts – 12 au 14 juin

Bonjour Madame Leroy,

Nous vous remercions pour votre réservation et avons le plaisir de vous la confirmer :
- Arrivée : mercredi 12 juin (chambre disponible à partir de 15 h)
- Départ : vendredi 14 juin (avant 11 h)
- Chambre double supérieure, vue sur la Cité, pour 2 personnes
- Tarif : … € par nuit, petit-déjeuner inclus (taxe de séjour en supplément)
- Annulation gratuite jusqu'au 10 juin à 18 h

Un parking privé est disponible sur réservation. N'hésitez pas à nous indiquer votre heure d'arrivée
ou toute demande particulière.

Au plaisir de vous accueillir,

Sofia Benali
Réceptionniste – Hôtel des Remparts
[adresse] – [téléphone] – [email]
```

## Répondre à une demande d'information

Sofia répond **précisément** à chaque question posée, dans l'ordre, et anticipe les questions suivantes. Elle évite les réponses trop vagues (« Oui, c'est possible ») qui obligent le client à réécrire.

## Les messageries instantanées

Pour les messages via les plateformes de réservation ou les messageries, le ton peut être un peu moins formel, mais reste **professionnel** : formule de salutation, phrases complètes, pas d'abréviations familières, émojis avec parcimonie.

## Les modèles de réponse

Sofia utilise des **modèles** pour les messages fréquents (confirmation, informations d'accès, demande d'heure d'arrivée, remerciements après le séjour), qu'elle **personnalise** à chaque fois (nom, dates, demandes particulières). Les outils d'IA peuvent aider à rédiger ou traduire, à condition de **relire** et de vérifier toutes les informations.

## Répondre aux avis en ligne

Les avis sur les plateformes influencent fortement les réservations. Sofia (ou la direction) répond :

- aux avis **positifs** : remercier de façon personnalisée ;
- aux avis **négatifs** : remercier, s'excuser si nécessaire, expliquer sans se justifier agressivement, indiquer les mesures prises, inviter à poursuivre l'échange en privé.

```text
« Bonjour Thomas, merci d'avoir pris le temps de partager votre avis. Nous sommes désolés que le bruit
de la rue ait perturbé votre sommeil. Nous avons depuis équipé nos chambres côté rue de doubles vitrages
renforcés, et nous proposons systématiquement les chambres côté cour aux clients qui le souhaitent.
Nous serions heureux de vous accueillir à nouveau. La direction »
```

On ne répond jamais de façon agressive, on ne révèle aucune information personnelle sur le client et on n'achète ni ne rédige de faux avis.

## À retenir

- L'écrit laisse une trace : objet clair, structure, informations repérables, politesse, signature, relecture.
- On répond rapidement et précisément à chaque question, en anticipant les suivantes.
- Les modèles et l'IA aident, à condition de personnaliser et de vérifier.
- On répond aux avis positifs et négatifs avec courtoisie, sans agressivité ni information personnelle.

## Exercices

### Exercice 1 — Répondre à une demande

Une cliente écrit : « Bonjour, peut-on venir avec notre chien ? Y a-t-il un parking ? » L'hôtel accepte les chiens de moins de 10 kg avec un supplément de 10 € par nuit, et dispose d'un parking privé à 12 € par nuit sur réservation. Rédigez la réponse.

```solution-text
« Bonjour Madame,

Merci pour votre message. Nous accueillons avec plaisir les chiens de moins de 10 kg, avec un supplément
de 10 € par nuit. Nous mettons à sa disposition une gamelle sur demande.

Notre parking privé est également disponible au tarif de 12 € par nuit, sur réservation : n'hésitez pas à
nous indiquer vos dates pour que nous vous réservions une place.

Au plaisir de vous accueillir, vous et votre compagnon à quatre pattes.

Sofia Benali – Réception, Hôtel des Remparts »
```
"""

M2_L3 = r"""
## Découvrir les besoins et conseiller

Accueillir, c'est aussi **conseiller** : aider le client à trouver ce qui lui convient le mieux (une chambre, une activité, un restaurant). Pour bien conseiller, il faut d'abord **découvrir** ses besoins.

## L'écoute active

L'**écoute active** consiste à écouter vraiment, pour comprendre :

- laisser le client **s'exprimer** sans l'interrompre ;
- montrer son attention (regard, hochements de tête, « je vois ») ;
- **reformuler** pour vérifier : « Si je comprends bien, vous cherchez une activité pour vos enfants, en extérieur, pas trop loin ? » ;
- poser des **questions** pour préciser.

## Les types de questions

| Type | Usage | Exemple |
|---|---|---|
| **Questions ouvertes** | Faire parler le client, découvrir ses envies | « Qu'aimez-vous faire en vacances ? » |
| **Questions fermées** | Obtenir une réponse précise (oui/non, choix) | « Préférez-vous une chambre côté cour ? » |
| **Questions alternatives** | Proposer un choix | « Plutôt une visite le matin ou l'après-midi ? » |
| **Questions de précision** | Approfondir | « Quel budget envisagez-vous pour le dîner ? » |

On commence souvent par des questions **ouvertes** pour comprendre, puis on précise avec des questions **fermées**.

## Conseiller

Une fois les besoins compris, Sofia propose **deux ou trois** options adaptées (pas une liste interminable), en expliquant pourquoi elles correspondent au client :

```text
Client : « Nous avons une journée de libre demain, que nous conseillez-vous ? »
Sofia : « Avec plaisir. Qu'aimez-vous : le patrimoine, la nature, la gastronomie ? »
Client : « Plutôt la nature, et nous avons une voiture. »
Sofia : « Dans ce cas, je vous propose deux idées. Les gorges et les châteaux du pays cathare, à
environ une heure de route, avec de belles randonnées et des sites spectaculaires. Ou, plus près,
une balade le long du canal du Midi, idéale si vous voulez une journée plus tranquille. Préférez-vous
une journée sportive ou détente ? »
```

## Valoriser les services de l'établissement

Le conseil est aussi l'occasion de proposer des **services** utiles : réservation d'un dîner, panier pique-nique, location de vélos, petit-déjeuner servi plus tôt pour un départ matinal. Ces propositions doivent **répondre à un besoin réel** du client, et non être des ventes forcées.

## La vente additionnelle avec éthique

Proposer une chambre supérieure (« surclassement ») ou un service supplémentaire est légitime s'il apporte une **vraie valeur** au client : un couple qui fête un anniversaire appréciera une chambre avec vue sur la Cité. Sofia présente les avantages et le prix en toute **transparence**, et respecte le refus sans insister.

## Personnaliser

Les petites attentions font la différence : se souvenir du prénom, de la date d'anniversaire signalée lors de la réservation, d'une préférence exprimée lors d'un séjour précédent (oreiller supplémentaire, chambre calme). Sofia note ces informations dans le fichier client, dans le respect du RGPD (données utiles, pas d'informations sensibles inutiles).

## À retenir

- L'écoute active (laisser parler, montrer son attention, reformuler, questionner) permet de comprendre les besoins.
- Questions ouvertes pour découvrir, fermées et alternatives pour préciser.
- On propose deux ou trois options adaptées et on explique pourquoi elles conviennent.
- La vente additionnelle doit répondre à un besoin réel, en toute transparence ; les attentions personnalisées fidélisent.

## Exercices

### Exercice 1 — Découvrir les besoins

Une cliente demande : « Vous pourriez me conseiller un restaurant pour ce soir ? » Rédigez trois questions que Sofia pose avant de conseiller.

```solution-text
1. Question ouverte : « Avec plaisir ! Quel type de cuisine vous ferait plaisir ce soir ? »
2. Question de précision : « Vous êtes combien et avez-vous un budget en tête ? »
3. Question fermée ou alternative : « Préférez-vous un restaurant dans la Cité médiévale ou plutôt dans
   la ville basse, à quelques minutes à pied ? »
Elle peut aussi demander s'il y a des contraintes alimentaires (végétarien, allergies).
```
"""

M3_L1 = r"""
## L'information touristique

Dans une ville touristique, les clients attendent de l'accueil qu'il soit une véritable **source d'information** : que visiter, comment s'y rendre, où manger, quels événements sont prévus. Une information **fiable** et **personnalisée** est un service très apprécié.

## Connaître son territoire

Sofia développe sa connaissance de la région :

- les **sites incontournables** : la Cité médiévale, le château comtal, les remparts, la basilique, le canal du Midi ;
- les **horaires** et **tarifs** des sites (qui changent selon les saisons) ;
- les **transports** : gare, navettes, bus, parkings, location de vélos, taxis ;
- les **restaurants** et commerces de différents types et budgets ;
- les **événements** : festivals, marchés, spectacles, feux d'artifice ;
- les **activités** : randonnées, visites guidées, dégustations, activités pour enfants ;
- les **services pratiques** : pharmacies, médecins de garde, distributeurs, poste.

Elle visite elle-même les principaux sites et restaurants qu'elle recommande, pour en parler avec conviction.

## Les sources d'information

- L'**office de tourisme** : brochures, plans, agenda, conseils, partenariat avec l'hôtel.
- Les **sites officiels** des monuments et des transports (pour les horaires à jour).
- Les **brochures** et plans à disposition à la réception.
- L'**expérience** de l'équipe et les retours des clients.

Avant de donner une information pratique (horaire, tarif), Sofia la **vérifie**, surtout en période de changement de saison. En cas de doute, elle le dit et propose de se renseigner.

## Bien transmettre l'information

- Adapter l'information au **client** (familles, personnes âgées, sportifs, budget).
- Donner des informations **précises** et **concrètes** : « Le château ouvre à 9 h 30, comptez deux heures de visite ; venez tôt pour éviter l'affluence de la fin de matinée. »
- Utiliser un **plan** et y marquer l'itinéraire.
- Remettre une **trace écrite** (plan annoté, brochure, message) pour que le client n'ait pas à tout retenir.
- Proposer des **alternatives** en cas de mauvais temps.

```text
Itinéraire conseillé pour une demi-journée dans la Cité
1. Entrée par la porte Narbonnaise (10 min à pied depuis l'hôtel)
2. Visite du château comtal et des remparts (environ 1 h 30 à 2 h)
3. Basilique Saint-Nazaire (30 min)
4. Pause déjeuner : liste de trois restaurants à prix variés
5. Retour par les lices (balade entre les deux enceintes)
```

## Les informations pratiques et la sécurité

Sofia informe aussi sur les points de **vigilance** : chaleur l'été (s'hydrater, éviter les heures chaudes), pavés glissants, affluence, vigilance face aux vols dans les zones très fréquentées. Elle connaît les numéros d'**urgence** (le 112, numéro d'urgence européen, ainsi que le 15 pour le SAMU, le 17 pour la police, le 18 pour les pompiers).

## La valorisation du territoire

En recommandant des producteurs, des restaurants et des activités **locales**, Sofia participe au développement du territoire et à un **tourisme responsable** : elle peut suggérer des visites hors des heures de pointe, des transports doux (vélo, navette), des sites moins connus pour répartir la fréquentation.

## À retenir

- L'accueil est une source d'information : sites, horaires, transports, restaurants, événements, activités, services pratiques.
- On s'appuie sur l'office de tourisme et les sources officielles, et on vérifie les informations pratiques.
- L'information est adaptée au client, précise, concrète, avec un plan et une trace écrite.
- On informe sur la sécurité et les urgences, et on valorise un tourisme local et responsable.

## Exercices

### Exercice 1 — Conseiller par mauvais temps

Une famille avec deux enfants de 8 et 11 ans prévoyait une randonnée, mais il pleut toute la journée. Proposez trois idées d'activités et la façon de les présenter.

```solution-text
Sofia présente des alternatives adaptées aux enfants et à la pluie, en vérifiant les horaires :
1. La visite du château comtal, en grande partie couverte, avec un parcours adapté aux enfants ou une
   visite guidée sur les chevaliers.
2. Un musée ou un lieu couvert de la ville (exposition, musée local), avec des activités pour enfants
   si elles existent.
3. Un atelier ou une activité en intérieur (spectacle, atelier de cuisine ou de poterie, selon l'offre
   locale), ou une sortie au cinéma ou à la piscine.
Elle remet un plan annoté avec les adresses, les horaires et un restaurant familial pour le déjeuner.
```
"""

M3_L2 = r"""
## Les réservations et les situations courantes

L'accueil gère de nombreuses **situations courantes** : réservations, modifications, annulations, demandes particulières, oublis d'objets. Les traiter avec méthode évite les erreurs et les mécontentements.

## La prise de réservation

Les informations indispensables :

```text
- Nom et coordonnées du client (téléphone, email)
- Dates d'arrivée et de départ, nombre de nuits
- Nombre de personnes (adultes, enfants et leur âge)
- Type de chambre souhaité
- Demandes particulières (lit bébé, chambre accessible, étage bas, régime alimentaire, animal)
- Tarif, ce qu'il comprend (petit-déjeuner, taxe de séjour en supplément ou non)
- Conditions de garantie, d'annulation et de paiement
- Heure d'arrivée prévue
```

Sofia **récapitule** toujours la réservation au client et lui envoie une **confirmation écrite**.

## Les canaux de réservation

Les réservations arrivent par plusieurs canaux : téléphone, email, site de l'hôtel, plateformes de réservation en ligne, agences de voyages. Le **logiciel de gestion hôtelière** centralise les réservations et les disponibilités pour éviter le **surbooking** (plus de réservations que de chambres disponibles). Sofia vérifie la cohérence des réservations venant de différents canaux.

## Les modifications et annulations

Sofia applique les **conditions** prévues à la réservation (annulation gratuite jusqu'à une date, puis frais), avec clarté et courtoisie. En cas de situation exceptionnelle (maladie, événement grave), elle en réfère à sa hiérarchie, qui peut faire un geste commercial.

## Les demandes particulières

Les clients formulent souvent des demandes : chambre calme, oreiller supplémentaire, réveil, dîner tardif, organisation d'une surprise. Sofia :

- note précisément la demande ;
- transmet aux services concernés (étages, restaurant) ;
- vérifie qu'elle a été réalisée ;
- n'engage pas l'établissement sur ce qu'il ne peut pas garantir (« je note votre souhait d'une chambre avec vue, sous réserve de disponibilité »).

## Le surbooking

Si l'hôtel ne peut pas honorer une réservation (surbooking, panne dans une chambre), Sofia applique la procédure de l'établissement : **relogement** dans un hôtel de catégorie équivalente ou supérieure, prise en charge des frais de transport, excuses sincères, geste commercial. Elle informe le client **dès que possible**, avant son arrivée si elle le peut.

## Les objets trouvés

Les objets oubliés par les clients sont enregistrés (date, lieu, description), conservés selon la procédure de l'établissement et restitués sur justification. Sofia contacte le client si elle peut l'identifier.

## La taxe de séjour

Dans de nombreuses communes, une **taxe de séjour** est perçue auprès des clients, en plus du prix de la chambre, selon des tarifs fixés localement. Sofia l'explique clairement (« la taxe de séjour, reversée à la commune, est de … par adulte et par nuit »), pour éviter les surprises au moment de la facture.

## À retenir

- Une réservation complète comprend les coordonnées, dates, personnes, chambre, demandes, tarif et conditions, puis une confirmation écrite.
- Le logiciel de gestion centralise les canaux et évite le surbooking.
- Modifications et annulations suivent les conditions prévues ; les cas exceptionnels remontent à la hiérarchie.
- Les demandes particulières sont notées, transmises et vérifiées ; la taxe de séjour est expliquée clairement.

## Exercices

### Exercice 1 — Gérer un surbooking

Un client arrive à 21 h avec une réservation confirmée, mais l'hôtel est complet à cause d'une erreur de saisie. Que fait Sofia ?

```solution-text
1. Elle s'excuse sincèrement, explique la situation calmement et assume l'erreur au nom de l'hôtel, sans
   rejeter la faute sur un collègue ou un logiciel.
2. Elle propose immédiatement une solution déjà préparée si possible : une chambre dans un hôtel de
   catégorie équivalente ou supérieure à proximité, avec la prise en charge du transport (taxi).
3. Elle applique le geste commercial prévu par l'établissement (par exemple la nuit offerte ou un
   dédommagement) et propose au client de revenir le lendemain si son séjour continue.
4. Elle informe la direction, note l'incident et vérifie l'origine de l'erreur pour qu'elle ne se
   reproduise pas.
```
"""

M3_L3 = r"""
## L'accessibilité et l'accueil de tous

Accueillir **tous** les clients dans de bonnes conditions, quelles que soient leurs capacités, leur âge ou leur situation, est à la fois une **obligation** et une marque de qualité.

## Le cadre légal

En France, les **établissements recevant du public** (ERP), dont les hôtels, doivent être **accessibles** aux personnes en situation de handicap, selon des règles qui concernent les locaux (accès, circulations, chambres adaptées, sanitaires) et l'information. Le **refus de service** fondé sur le handicap, l'origine, le sexe ou tout autre critère discriminatoire est interdit par la loi. Les chiens guides d'aveugles et chiens d'assistance doivent être acceptés.

## Les différents types de handicap

Le handicap n'est pas seulement moteur :

| Type | Exemples de besoins |
|---|---|
| **Moteur** | Accès de plain-pied ou ascenseur, chambre adaptée, comptoir abaissé |
| **Visuel** | Description orale des lieux, documents en gros caractères, accompagnement, chien guide accepté |
| **Auditif** | Parler face à la personne, articuler, écrire, alarme lumineuse, boucle magnétique |
| **Mental et cognitif** | Langage simple, patience, informations claires et répétées |
| **Psychique** | Calme, bienveillance, respect du rythme |
| **Invisible** | Certaines maladies chroniques ou douleurs qui ne se voient pas |

## Les bons réflexes

- S'adresser **directement** à la personne, et non à son accompagnant.
- **Proposer** son aide, sans l'imposer, et demander comment aider : « Souhaitez-vous que je vous accompagne jusqu'à l'ascenseur ? ».
- Pour une personne aveugle : se présenter, décrire les lieux, proposer son bras (la personne le prend), prévenir avant de partir.
- Pour une personne sourde ou malentendante : se mettre face à elle, en pleine lumière, articuler sans exagérer, écrire si nécessaire, ne pas cacher sa bouche.
- Pour une personne en fauteuil roulant : se placer à sa hauteur pour un échange prolongé, ne pas toucher le fauteuil sans accord.
- Ne jamais **caresser** un chien d'assistance en service.
- Garder un **langage naturel** et respectueux.

## Les autres publics à besoins particuliers

- Les **personnes âgées** : patience, informations claires, aide pour les bagages, chambre proche de l'ascenseur.
- Les **familles** avec de jeunes enfants : équipements (lit bébé, chaise haute), informations sur les activités, sécurité.
- Les **personnes ne parlant pas la langue** (leçon suivante).
- Les clients aux **régimes alimentaires** particuliers (allergies, régimes religieux ou végétariens) : information précise sur les plats et les allergènes, transmission au restaurant.

## L'information sur l'accessibilité

Sofia connaît précisément l'**accessibilité** de l'hôtel (chambres adaptées, équipements, accès) et l'indique honnêtement lors de la réservation, pour éviter les mauvaises surprises. Le **registre public d'accessibilité**, obligatoire dans les ERP, informe le public sur le degré d'accessibilité des prestations.

## La formation

Les personnels en contact avec le public dans certains établissements doivent être formés à l'accueil des personnes en situation de handicap. Au-delà de l'obligation, cette formation donne confiance et évite les maladresses.

## À retenir

- Les établissements recevant du public doivent être accessibles ; toute discrimination dans le service est interdite.
- Le handicap peut être moteur, visuel, auditif, mental, psychique ou invisible.
- On s'adresse directement à la personne, on propose son aide sans l'imposer et on adapte sa communication.
- On informe honnêtement sur l'accessibilité et on prend en compte les besoins de tous les publics.

## Exercices

### Exercice 1 — Accueillir une personne malvoyante

Une cliente malvoyante arrive avec son chien guide pour un séjour de deux nuits. Décrivez l'accueil de Sofia.

```solution-text
Sofia salue la cliente en se présentant par son prénom et sa fonction, et s'adresse directement à elle.
Elle accepte naturellement le chien guide sans le caresser ni le distraire. Elle effectue l'enregistrement
en lisant à voix haute les informations importantes. Elle propose de l'accompagner jusqu'à la chambre en
lui offrant son bras, en décrivant le trajet (ascenseur, nombre de portes, couloir). Dans la chambre, elle
décrit l'agencement (lit, salle de bain, interrupteurs, téléphone, fenêtre) et indique comment joindre la
réception. Elle l'informe du point d'eau et de l'espace où le chien peut sortir, et prévient avant de
quitter la chambre.
```
"""

M4_L1 = r"""
## Traiter une réclamation

Même dans un excellent établissement, des **problèmes** surviennent : chambre mal nettoyée, bruit, climatisation en panne, erreur de facturation. Une réclamation bien traitée peut transformer un client mécontent en **client fidèle**.

## Pourquoi les réclamations sont précieuses

- Un client qui se plaint donne une **chance** de corriger le problème avant son départ (et avant un avis négatif).
- Les réclamations révèlent des **dysfonctionnements** à améliorer.
- Beaucoup de clients mécontents ne se plaignent pas : ils ne reviennent simplement pas, et parlent de leur expérience autour d'eux ou en ligne.

## La méthode de traitement d'une réclamation

```text
1. Accueillir et écouter : laisser le client s'exprimer entièrement, sans interrompre
2. Montrer de l'empathie : « Je comprends votre agacement, c'est tout à fait légitime »
3. Reformuler : « Si je comprends bien, la climatisation de votre chambre ne fonctionne pas
   depuis hier soir et vous avez mal dormi »
4. S'excuser au nom de l'établissement : « Je suis sincèrement désolée pour ce désagrément »
5. Proposer une solution concrète et rapide (ou plusieurs au choix)
6. Agir et vérifier : mettre en œuvre, puis s'assurer que le client est satisfait
7. Remercier le client de l'avoir signalé et assurer le suivi (transmettre, noter l'incident)
```

## Exemple

```text
Client : « C'est inadmissible, la climatisation ne marche pas, il faisait 28 degrés dans la chambre,
je n'ai pas fermé l'œil ! »
Sofia : (écoute jusqu'au bout) « Je comprends tout à fait, une nuit sans sommeil avec cette chaleur,
c'est vraiment désagréable. Je suis sincèrement désolée. »
Sofia : « Si je comprends bien, la climatisation de la chambre 214 ne fonctionne pas depuis hier soir ? »
Client : « Exactement. »
Sofia : « Je vous propose deux solutions : je peux vous installer immédiatement dans une autre chambre
climatisée, de catégorie supérieure, ou faire intervenir notre technicien dans la matinée. Et bien sûr,
votre petit-déjeuner de ce matin vous est offert. Que préférez-vous ? »
Client : « Changer de chambre, s'il vous plaît. »
Sofia : « C'est entendu. Je fais transférer vos affaires si vous le souhaitez. Merci de nous l'avoir
signalé. »
(En fin de journée, Sofia vérifie auprès du client que la nouvelle chambre lui convient.)
```

## Les erreurs à éviter

- **Interrompre** ou minimiser (« Ce n'est pas si grave »).
- **Se justifier** longuement ou accuser un collègue, un fournisseur, le client.
- **Promettre** ce qu'on ne peut pas tenir.
- Prendre la critique **personnellement**.
- **Oublier** le suivi.

## Le geste commercial

Selon la gravité, un **geste commercial** peut accompagner la solution : petit-déjeuner offert, surclassement, réduction, nuit offerte. Sofia connaît sa **marge de manœuvre** et en réfère à son responsable au-delà. Le geste ne remplace pas la résolution du problème.

## Le suivi

Sofia **enregistre** chaque réclamation (date, client, problème, solution, geste) dans le registre prévu. La direction analyse ces informations pour corriger les problèmes récurrents (une climatisation qui tombe souvent en panne doit être remplacée).

## À retenir

- Une réclamation est une chance de corriger un problème et de fidéliser le client.
- Méthode : écouter, montrer de l'empathie, reformuler, s'excuser, proposer une solution, agir et vérifier, remercier et suivre.
- On évite d'interrompre, de minimiser, de se justifier, d'accuser ou de promettre l'impossible.
- Le geste commercial accompagne la solution ; chaque réclamation est enregistrée et analysée.

## Exercices

### Exercice 1 — Traiter une réclamation

Une cliente se plaint au départ que le petit-déjeuner n'était plus approvisionné à 10 h (plus de pain, plus de café). Rédigez la réponse de Sofia en suivant la méthode.

```solution-text
Écoute sans interrompre, puis : « Je comprends votre déception, arriver au petit-déjeuner et trouver un
buffet vide, ce n'est vraiment pas agréable. Si je comprends bien, à 10 h, il n'y avait plus de pain ni
de café ? Je suis sincèrement désolée, ce n'est pas le service que nous voulons offrir, d'autant que le
petit-déjeuner est servi jusqu'à 10 h 30. Je vous propose de vous rembourser ce petit-déjeuner. Je
transmets votre remarque au responsable de la restauration aujourd'hui même pour que le buffet soit
réapprovisionné jusqu'à la fermeture. Merci beaucoup de nous l'avoir signalé. » Elle enregistre ensuite
la réclamation dans le registre.
```
"""

M4_L2 = r"""
## Gérer les clients difficiles

Certains clients sont **difficiles** : impatients, agressifs, exigeants, de mauvaise foi. Garder son **calme** et sa **professionnalité** est essentiel, pour le client, pour l'établissement et pour soi-même.

## Comprendre l'émotion

Derrière un comportement difficile, il y a souvent une **émotion** : fatigue d'un long voyage, stress, déception, peur (un vol, un problème de santé), sentiment d'injustice. Comprendre l'émotion aide à ne pas prendre l'agressivité personnellement et à trouver la bonne réponse.

## Les techniques de désamorçage

- **Rester calme** : respirer, parler doucement, avec un débit posé (une voix calme apaise souvent l'interlocuteur).
- **Écouter** jusqu'au bout : un client qui a pu tout dire se calme souvent.
- **Accueillir l'émotion** : « Je vois que vous êtes très contrarié, et je le comprends. »
- **Ne pas contre-attaquer** ni hausser le ton.
- **Recentrer sur la solution** : « Voyons ensemble ce que je peux faire pour vous. »
- **S'isoler** : proposer de poursuivre l'échange dans un endroit plus calme, à l'écart des autres clients.
- Utiliser le **« nous »** plutôt que le « vous » accusateur.

## Les différents profils

| Profil | Attitude de Sofia |
|---|---|
| **Le client pressé** | Efficacité, informations essentielles, rapidité |
| **Le client bavard** | Écoute bienveillante, puis recentrage poli sur l'objet |
| **Le client exigeant** | Rigueur, précision, propositions de qualité |
| **Le client méfiant** | Transparence, informations écrites, preuves |
| **Le client agressif** | Calme, fermeté polie, recherche de solution, limites claires |

## Poser des limites

Le respect doit être **réciproque**. Si un client devient insultant, menaçant ou violent, Sofia :

1. rappelle calmement le cadre : « Je souhaite vous aider, mais je ne peux pas accepter d'être insultée. » ;
2. propose de poursuivre plus tard ou avec un responsable ;
3. **appelle** son responsable ou un collègue ;
4. en cas de menace ou de violence, se met en sécurité et contacte les **secours** ou la **police** (17 ou 112).

L'établissement doit protéger ses salariés. Sofia signale tout incident à sa hiérarchie.

## La mauvaise foi

Certains clients tentent d'obtenir des avantages injustifiés (réduction pour un problème inexistant, menace d'avis négatif). Sofia reste **courtoise et factuelle**, vérifie les faits, applique les règles de l'établissement et en réfère à sa hiérarchie si nécessaire. Elle ne cède pas au chantage mais traite toujours sérieusement les problèmes réels.

## Prendre soin de soi

Les situations difficiles sont éprouvantes. Après un échange tendu, Sofia prend un moment pour **souffler**, en parle avec un collègue ou son responsable, et se rappelle que l'agressivité visait la situation, pas sa personne. Une équipe soudée et des procédures claires aident à faire face.

## À retenir

- Derrière un comportement difficile se cache souvent une émotion : fatigue, stress, déception, peur.
- Rester calme, écouter, accueillir l'émotion, ne pas contre-attaquer, recentrer sur la solution et s'isoler si besoin.
- Chaque profil appelle une attitude adaptée.
- Le respect est réciproque : on pose des limites, on appelle de l'aide et on prend soin de soi.

## Exercices

### Exercice 1 — Désamorcer une situation

Un client arrive à minuit, épuisé, et s'énerve parce que sa réservation n'apparaît pas dans le système. Il crie devant d'autres clients. Que fait Sofia ?

```solution-text
Elle reste calme et parle d'une voix posée : « Je comprends, après un long voyage, c'est la dernière
chose dont vous aviez besoin. Je vais tout faire pour régler cela rapidement. » Elle lui propose de
s'asseoir à l'écart et éventuellement un verre d'eau. Elle demande l'email de confirmation pour retrouver
la réservation (autre nom, autre date, plateforme). Si la réservation est introuvable mais qu'une chambre
est libre, elle l'installe immédiatement et règle la question administrative le lendemain. Si l'hôtel est
complet, elle applique la procédure de relogement. Elle reste courtoise sans hausser le ton et, si le
client devient insultant, rappelle calmement le cadre et appelle le veilleur de nuit ou son responsable.
```
"""

M4_L3 = r"""
## La qualité de service et la fidélisation

La **qualité de service** ne repose pas sur un seul moment, mais sur l'ensemble du **parcours client** : de la réservation à l'avis laissé après le départ. Un service régulièrement excellent crée la **fidélité**.

## Le parcours client

```text
Avant le séjour : recherche, réservation, confirmation, message de bienvenue
Arrivée : accueil, enregistrement, découverte de la chambre
Pendant le séjour : services, conseils, gestion des demandes et des problèmes
Départ : check-out, facture, au revoir
Après le séjour : remerciements, demande d'avis, offres pour revenir
```

À chaque étape, Sofia se demande : comment rendre ce moment agréable ? Où le client risque-t-il d'être déçu ?

## Les moments de vérité

Les **moments de vérité** sont les instants où le client juge la qualité de l'établissement : le premier contact, l'arrivée dans la chambre, la résolution d'un problème, le moment de la facture. Les soigner particulièrement a un impact fort sur la satisfaction.

## Les normes de service

Pour garantir une qualité **constante**, quel que soit le membre de l'équipe présent, l'établissement définit des **normes de service** :

- décrocher avant la troisième sonnerie ;
- accueillir chaque client dans les 30 secondes suivant son arrivée au comptoir ;
- répondre aux emails dans la journée ;
- traiter une demande d'entretien (ampoule, serviette) dans un délai défini ;
- vérifier la satisfaction lors de chaque départ.

Ces normes s'inscrivent souvent dans des démarches **qualité** ou des labels (classement en étoiles, labels qualité et environnementaux du tourisme), qui encadrent les prestations.

## Mesurer la satisfaction

- **Questionnaires** de satisfaction après le séjour.
- **Avis en ligne** sur les plateformes, suivis et analysés.
- **Indicateurs** : note moyenne, taux de clients revenant, taux de recommandation.
- **Retours directs** recueillis à l'accueil.

L'équipe analyse ces données régulièrement pour améliorer le service.

## Fidéliser

- **Reconnaître** les clients qui reviennent (« Bon retour parmi nous, Monsieur Martin ! »).
- Se souvenir de leurs **préférences** (dans le respect du RGPD).
- Proposer des **avantages** aux clients fidèles (tarif préférentiel, surclassement selon disponibilité, programme de fidélité).
- Garder le **contact** (email de remerciement, newsletter avec les événements de la saison, avec consentement pour la prospection).
- Encourager les **avis** des clients satisfaits.

## La relation avec les partenaires

L'accueil travaille aussi avec des **partenaires** : office de tourisme, restaurants, guides, transporteurs, sites touristiques. De bonnes relations permettent d'offrir un meilleur service (réservations prioritaires, informations à jour, recommandations croisées).

## Le travail en équipe

La qualité de service est une affaire **collective** : réception, étages, restaurant, maintenance. Sofia transmet les informations utiles lors des **relèves** (cahier de liaison ou outil numérique : arrivées particulières, demandes en cours, problèmes signalés) pour que le client n'ait jamais à répéter sa demande.

## À retenir

- La qualité de service couvre tout le parcours client, avant, pendant et après le séjour.
- Les moments de vérité (premier contact, chambre, problème, facture) méritent une attention particulière.
- Des normes de service garantissent une qualité constante ; on mesure la satisfaction pour s'améliorer.
- La fidélisation repose sur la reconnaissance, les préférences, les avantages et le contact ; la qualité est collective.

## Exercices

### Exercice 1 — Fidéliser un client

M. et Mme Rossi séjournent à l'hôtel pour la troisième fois. Ils avaient demandé la dernière fois une chambre côté cour et du lait d'amande au petit-déjeuner. Que peut faire Sofia pour les fidéliser ?

```solution-text
Avant leur arrivée, vérifier dans leur fiche leurs préférences et leur attribuer une chambre côté cour ;
prévenir le service du petit-déjeuner pour le lait d'amande. À l'arrivée, les accueillir par leur nom
(« Bon retour parmi nous, Monsieur et Madame Rossi ! »), proposer un surclassement si une chambre
supérieure est disponible, ou une petite attention (mot de bienvenue, boisson offerte). Pendant le séjour,
leur proposer les événements de la saison. Au départ, les remercier de leur fidélité, leur présenter les
avantages du programme de fidélité s'il existe, et les inviter à revenir.
```
"""

M5_L1 = r"""
## L'accueil multilingue

Dans une ville touristique comme Carcassonne, Sofia accueille des clients du monde entier : Espagnols, Britanniques, Allemands, Italiens, Américains, Japonais, Chinois… Savoir communiquer dans plusieurs langues, ou au moins se faire comprendre, est un atout majeur.

## L'anglais, langue de communication internationale

L'**anglais** est la langue la plus utilisée avec les touristes étrangers. Sofia maîtrise les phrases essentielles de l'accueil :

```text
Accueillir : « Good evening, welcome to the Hôtel des Remparts. How may I help you? »
Réservation : « Do you have a reservation? Under which name, please? »
Pièces : « May I have your passport and a credit card, please? »
Chambre : « Your room is on the second floor. The lift is on your right. »
Petit-déjeuner : « Breakfast is served from 7 to 10:30 a.m. in the dining room. »
Wifi : « Here is the wifi password. »
Aide : « If you need anything, please call reception. We are available 24 hours a day. »
S'excuser : « I'm very sorry for the inconvenience. »
Conclure : « Enjoy your stay! »
```

## Les autres langues

Selon la clientèle de l'établissement, d'autres langues sont utiles. Pour Carcassonne, l'**espagnol** est précieux (proximité de l'Espagne), ainsi que l'**allemand** ou l'**italien**. Même quelques mots dans la langue du client (« Buenas tardes », « Guten Abend », « Benvenuti ») créent une connexion chaleureuse.

## Quand on ne parle pas la langue du client

- Rester **souriant** et patient : le non-verbal est universel.
- Parler **lentement**, avec des phrases **courtes** et des mots **simples**, sans crier.
- Utiliser des **gestes**, des **pictogrammes**, un **plan** annoté.
- **Écrire** les informations clés (horaires, chiffres, adresse) : les chiffres sont compris dans toutes les langues.
- Utiliser des **documents traduits** (fiches d'information, menus, consignes de sécurité).
- Utiliser un **outil de traduction** (application sur téléphone ou tablette) pour les échanges plus complexes, en vérifiant la compréhension et en restant prudent avec les informations sensibles.
- Faire appel à un **collègue** qui parle la langue.

## Les fiches pratiques traduites

L'Hôtel des Remparts dispose de **fiches** en plusieurs langues : informations sur l'hôtel, plan de la ville, consignes de sécurité incendie, horaires des sites, numéros d'urgence. Les traductions sont relues par une personne qui maîtrise la langue, pour éviter les erreurs.

## Vérifier la compréhension

Avec un client qui parle mal la langue de l'échange, Sofia **vérifie** la compréhension des informations importantes (heure du départ, montant de la facture) en les répétant, en les écrivant ou en faisant reformuler, sans être condescendante.

## Développer ses compétences

Sofia continue à progresser : cours de langues, applications, échanges avec les clients, lexique professionnel personnel. Le **compte personnel de formation** peut financer des formations certifiantes en langues.

## À retenir

- L'anglais est la langue internationale de l'accueil ; on en maîtrise les phrases essentielles.
- D'autres langues sont utiles selon la clientèle ; quelques mots dans la langue du client créent du lien.
- Sans langue commune : sourire, phrases simples, gestes, écrit, documents traduits, outils de traduction, collègues.
- On vérifie la compréhension des informations importantes et on continue à progresser.

## Exercices

### Exercice 1 — Accueillir en anglais

Traduisez en anglais l'échange suivant : « Bonjour, bienvenue. Avez-vous une réservation ? Votre chambre est au troisième étage. Le petit-déjeuner est servi de 7 h à 10 h 30. Bon séjour ! »

```solution-text
« Good morning (or Good afternoon / Good evening), welcome. Do you have a reservation? Your room is on
the third floor. Breakfast is served from 7 to 10:30 a.m. Enjoy your stay! »
```
"""

M5_L2 = r"""
## La communication interculturelle

Les clients étrangers n'ont pas seulement une autre langue : ils ont parfois d'autres **codes culturels**, d'autres habitudes, d'autres attentes. Les connaître aide à éviter les malentendus et à offrir un accueil adapté, sans tomber dans les **stéréotypes**.

## Les différences culturelles

Les cultures peuvent différer sur de nombreux points :

| Domaine | Exemples de variations |
|---|---|
| **Salutations** | Poignée de main, inclinaison, bise, simple salut verbal |
| **Distance** | Certaines cultures préfèrent une distance plus grande entre les personnes |
| **Contact visuel** | Signe de franchise pour les uns, d'insistance pour les autres |
| **Rapport au temps** | Ponctualité stricte ou plus souple |
| **Communication** | Directe (on dit les choses explicitement) ou indirecte (on évite le « non » direct) |
| **Repas** | Horaires, habitudes (petit-déjeuner salé ou sucré), régimes alimentaires |
| **Pourboire** | Usage très variable d'un pays à l'autre |

Par exemple, des clients habitués à dîner tard (comme en Espagne) peuvent être surpris par des cuisines qui ferment tôt ; d'autres, habitués à dîner tôt, apprécieront qu'on leur indique les restaurants ouverts dès 18 h 30.

## Éviter les stéréotypes

Ces tendances sont des **repères**, pas des vérités sur chaque individu. Chaque client est unique : Sofia observe, écoute et s'adapte à la personne qu'elle a en face d'elle, au lieu de supposer ses goûts à partir de sa nationalité. Elle ne fait jamais de remarque ou de plaisanterie sur l'origine, la religion ou les habitudes d'un client.

## Adapter son accueil

- **Observer** comment le client salue et s'adapter (tendre la main s'il la tend).
- **Expliquer** les usages locaux quand c'est utile (horaires des repas, jours de fermeture des commerces, pourboire non obligatoire en France car le service est compris dans les prix).
- **Proposer** sans imposer (petit-déjeuner adapté, informations sur les lieux de culte, régimes alimentaires).
- Rester **neutre** et respectueux sur les sujets sensibles (religion, politique).

## Les malentendus

Un malentendu peut naître d'un geste, d'un mot ou d'une habitude. Exemples :

- un client qui ne dit pas clairement qu'il est mécontent, par politesse, mais ne reviendra pas : Sofia pose des questions ouvertes au départ pour recueillir un retour sincère ;
- un geste anodin en France mais impoli ailleurs : dans le doute, Sofia privilégie les gestes simples et ouverts.

En cas de malentendu, elle **clarifie** avec bienveillance et s'excuse si nécessaire.

## Valoriser la culture locale

Les touristes viennent aussi découvrir la culture **française** et **occitane** : gastronomie (cassoulet, vins du Languedoc), histoire (les cathares, la Cité médiévale), fêtes locales. Sofia partage ces richesses avec enthousiasme et pédagogie, en adaptant ses explications aux connaissances du client.

## À retenir

- Les codes culturels varient : salutations, distance, regard, temps, communication, repas, pourboire.
- Ces tendances sont des repères ; chaque client est unique et on évite les stéréotypes.
- On observe, on explique les usages locaux, on propose sans imposer et on reste neutre sur les sujets sensibles.
- On clarifie les malentendus avec bienveillance et on valorise la culture locale.

## Exercices

### Exercice 1 — Expliquer un usage local

Un client américain demande à Sofia combien il doit laisser de pourboire au restaurant. Que lui répond-elle ?

```solution-text
« In France, the service charge is already included in restaurant prices, so a tip is not compulsory.
If you were particularly happy with the service, you can leave a little extra, for example a few euros or
rounding up the bill, but it is entirely up to you. » (En France, le service est compris dans les prix :
le pourboire n'est pas obligatoire ; on peut laisser quelques euros ou arrondir l'addition si l'on a été
particulièrement satisfait, mais c'est un choix libre.)
```
"""

M5_L3 = r"""
## Le mini-projet

Vous allez construire le **guide d'accueil** de l'Hôtel des Remparts (ou d'un établissement touristique de votre choix) et vous entraîner à plusieurs situations. Comptez deux heures environ.

## Étape 1 : les standards d'accueil

Rédigez les **standards** de l'établissement :

- formule d'accueil physique et téléphonique ;
- règles de posture et de langage (cinq règles) ;
- normes de service (délais de réponse, accueil au comptoir).

## Étape 2 : les scripts

Rédigez les **scripts** de trois situations :

- l'arrivée d'un client avec réservation ;
- une prise de réservation par téléphone ;
- un départ avec facturation.

## Étape 3 : l'information touristique

Préparez une **fiche** d'information touristique : trois sites, deux activités par mauvais temps, trois restaurants de budgets différents, les transports et les numéros d'urgence.

## Étape 4 : les réclamations

Rédigez la réponse à **deux réclamations** (une sur la chambre, une sur la facture) en suivant la méthode, puis la réponse à un **avis négatif** en ligne.

## Étape 5 : l'accueil de tous

Rédigez les **bons réflexes** pour accueillir une personne en fauteuil roulant, une personne sourde et une famille avec un bébé.

## Étape 6 : l'accueil multilingue

Traduisez en anglais les dix phrases essentielles de l'accueil et listez trois outils pour communiquer sans langue commune.

## À retenir

- Un guide d'accueil formalise les standards, les scripts et les informations utiles.
- Il prépare l'équipe aux situations courantes et difficiles.
- Il garantit une qualité constante et l'accueil de tous les publics.

## Exercices

### Exercice 1 — Corrigé indicatif du mini-projet

Vérifiez votre guide d'accueil à l'aide de cette liste de critères.

```solution-text
Un guide réussi contient : des formules d'accueil claires (« Hôtel des Remparts, Sofia à votre service,
bonjour ») ; des règles de posture et de langage positif (sourire, regard, vouvoiement, pas de jargon ni
de formules familières) ; des normes de service mesurables ; des scripts qui suivent les cinq temps de
l'accueil, récapitulent les informations et respectent la confidentialité (numéro de chambre non annoncé
à voix haute) ; une fiche touristique vérifiée et adaptée à différents publics ; des réponses aux
réclamations qui écoutent, reformulent, s'excusent, proposent une solution et assurent le suivi ; une
réponse courtoise à l'avis négatif sans information personnelle ; des réflexes d'accessibilité
respectueux (s'adresser à la personne, proposer son aide) ; des phrases en anglais correctes et des
outils pour communiquer sans langue commune.
```

Bravo : vous maîtrisez les bons réflexes de l'accueil pour offrir à chaque client une expérience mémorable.
"""

QUIZ_M1 = [
    ("single", "Pourquoi l'accueil est-il si important ?", None,
     ["Il est obligatoire", "Il crée la première impression qui influence toute l'expérience", "Il remplace le confort de la chambre", "Il n'a pas d'importance"], [1],
     "La première impression se forge en quelques secondes."),
    ("multiple", "Quelles qualités sont attendues dans les métiers de l'accueil ?", None,
     ["Le sens du service", "L'écoute et l'empathie", "La discrétion", "L'impatience"], [0, 1, 2],
     "La patience et la maîtrise de soi sont au contraire essentielles."),
    ("single", "Peut-on adapter la qualité du service selon l'origine d'un client ?", None,
     ["Oui", "Non, tous les clients reçoivent la même qualité de service, sans discrimination", "Seulement le week-end", "Seulement pour les groupes"], [1],
     "On adapte l'accueil aux besoins de chacun, jamais par discrimination."),
    ("single", "Quelle attitude non verbale est positive ?", None,
     ["Les bras croisés", "Le regard et le sourire sincère", "Fixer son écran", "Pointer du doigt"], [1],
     "Le non-verbal transmet une grande partie du message."),
    ("single", "Comment reformuler « Je ne sais pas » ?", None,
     ["« Aucune idée »", "« Je vais me renseigner et je reviens vers vous »", "« Ce n'est pas mon problème »", "« Demandez ailleurs »"], [1],
     "Le langage positif rassure le client."),
    ("single", "Que faire du numéro de chambre d'un client ?", None,
     ["L'annoncer à voix haute", "Le montrer ou l'écrire discrètement, sans le communiquer à des tiers", "Le publier", "Le donner à quiconque le demande"], [1],
     "La discrétion protège la sécurité et la vie privée des clients."),
    ("single", "Quelles sont les cinq étapes de l'accueil ?", None,
     ["Saluer, identifier, écouter et découvrir, répondre, conclure", "Facturer, encaisser, partir", "Attendre, ignorer, répondre", "Téléphoner, écrire, fermer"], [0],
     "Cette démarche garantit une expérience agréable et efficace."),
    ("single", "Que faire quand un client arrive alors qu'on est occupé ?", None,
     ["L'ignorer", "Le saluer d'un regard ou d'un mot et lui indiquer qu'on est à lui dans un instant", "Lui demander de revenir plus tard", "Le servir avant les autres"], [1],
     "On traite ensuite les clients dans l'ordre d'arrivée."),
    ("single", "Pourquoi le check-out est-il important ?", None,
     ["Il ne l'est pas", "C'est le dernier souvenir du séjour", "Il remplace le check-in", "Il est facultatif"], [1],
     "Écoute, facture claire et remerciements laissent une bonne impression finale."),
    ("true_false", "Une tenue soignée et un poste de travail rangé participent à l'image de l'établissement.", None,
     ["Vrai", "Faux"], [0],
     "Vrai : un comptoir encombré donne une impression de désordre."),
]

QUIZ_M2 = [
    ("single", "Pourquoi sourire avant de décrocher ?", None,
     ["Par habitude", "Le sourire s'entend dans la voix", "Pour la caméra", "C'est obligatoire"], [1],
     "La voix devient plus chaleureuse."),
    ("single", "Avant de mettre un client en attente, il faut :", None,
     ["Raccrocher", "Lui demander son autorisation", "Ne rien dire", "Changer de voix"], [1],
     "On ne le laisse jamais en attente trop longtemps sans revenir vers lui."),
    ("multiple", "Que contient un message téléphonique complet ?", None,
     ["Le destinataire et l'appelant", "Les coordonnées et l'objet", "L'action attendue", "L'humeur de la réceptionniste"], [0, 1, 2],
     "La date, l'heure et le nom de la personne qui a pris le message complètent le message."),
    ("single", "Qui raccroche en premier à la fin d'un appel ?", None,
     ["La réceptionniste", "Le client", "Le premier qui le souhaite", "Personne"], [1],
     "C'est une marque de politesse et de disponibilité."),
    ("single", "Quel objet choisir pour un email de confirmation ?", None,
     ["« Info »", "« Confirmation de votre réservation du 12 au 14 juin »", "« Bonjour »", "Pas d'objet"], [1],
     "Un objet clair permet au client de retrouver facilement le message."),
    ("single", "Comment répondre à un avis négatif en ligne ?", None,
     ["De façon agressive", "Remercier, s'excuser si besoin, expliquer les mesures prises, sans information personnelle", "Le supprimer", "Ne jamais répondre"], [1],
     "La réponse est lue par les futurs clients."),
    ("single", "Comment utiliser des modèles de réponse ?", None,
     ["Les envoyer tels quels", "Les personnaliser à chaque fois et vérifier les informations", "Ne jamais en utiliser", "Les copier depuis un concurrent"], [1],
     "L'IA peut aussi aider, à condition de relire."),
    ("single", "Quelle question est ouverte ?", None,
     ["« Voulez-vous une chambre côté cour ? »", "« Qu'aimez-vous faire en vacances ? »", "« Avez-vous une voiture ? »", "« Est-ce pour deux nuits ? »"], [1],
     "Les questions ouvertes font parler le client et révèlent ses envies."),
    ("single", "Combien d'options proposer lors d'un conseil ?", None,
     ["Une liste interminable", "Deux ou trois options adaptées", "Aucune", "Une seule, sans explication"], [1],
     "On explique pourquoi chaque option correspond au client."),
    ("true_false", "Proposer une chambre supérieure est légitime si cela répond à un besoin réel du client et que le prix est transparent.", None,
     ["Vrai", "Faux"], [0],
     "Vrai : on respecte aussi le refus du client sans insister."),
]

QUIZ_M3 = [
    ("single", "Que faire avant de donner un horaire d'ouverture d'un site ?", None,
     ["Le deviner", "Le vérifier sur une source officielle ou auprès de l'office de tourisme", "Donner celui de l'année dernière", "Ne jamais répondre"], [1],
     "Les horaires changent souvent selon les saisons."),
    ("single", "Pourquoi remettre une trace écrite au client ?", None,
     ["Pour l'occuper", "Pour qu'il n'ait pas à tout retenir", "Par obligation légale", "Pour économiser du papier"], [1],
     "Un plan annoté ou une brochure facilite son séjour."),
    ("single", "Quel est le numéro d'urgence européen ?", None,
     ["15", "112", "911", "3615"], [1],
     "En France, le 15 (SAMU), le 17 (police) et le 18 (pompiers) existent aussi."),
    ("multiple", "Que contient une réservation complète ?", None,
     ["Les dates et le nombre de personnes", "Le tarif et les conditions d'annulation", "Les demandes particulières", "La profession des parents du client"], [0, 1, 2],
     "Une confirmation écrite est ensuite envoyée au client."),
    ("single", "À quoi sert le logiciel de gestion hôtelière ?", None,
     ["À jouer", "À centraliser réservations et disponibilités pour éviter le surbooking", "À remplacer l'accueil", "À écrire des avis"], [1],
     "Les réservations arrivent par de nombreux canaux."),
    ("single", "Que faire en cas de surbooking ?", None,
     ["Refuser le client sans solution", "Reloger le client dans un établissement équivalent, s'excuser et faire un geste", "Accuser le logiciel", "Le faire attendre toute la nuit"], [1],
     "On informe le client dès que possible, idéalement avant son arrivée."),
    ("single", "Comment présenter une demande qu'on ne peut garantir ?", None,
     ["La promettre", "La noter « sous réserve de disponibilité »", "L'ignorer", "La refuser systématiquement"], [1],
     "On n'engage pas l'établissement sur ce qu'il ne peut pas garantir."),
    ("single", "À qui s'adresser quand une personne en situation de handicap est accompagnée ?", None,
     ["À l'accompagnant uniquement", "Directement à la personne", "À personne", "Au chien guide"], [1],
     "C'est une marque de respect élémentaire."),
    ("single", "Un hôtel peut-il refuser un chien guide d'aveugle ?", None,
     ["Oui, librement", "Non, les chiens guides et d'assistance doivent être acceptés", "Seulement en été", "Seulement le soir"], [1],
     "Le refus constituerait une discrimination liée au handicap."),
    ("true_false", "Pour échanger avec une personne sourde ou malentendante, il faut se placer face à elle et articuler sans exagérer.", None,
     ["Vrai", "Faux"], [0],
     "Vrai : on peut aussi écrire et on évite de cacher sa bouche."),
]

QUIZ_M4 = [
    ("single", "Pourquoi une réclamation est-elle une chance ?", None,
     ["Elle ne l'est pas", "Elle permet de corriger le problème et de fidéliser le client", "Elle rapporte de l'argent", "Elle évite le travail"], [1],
     "Beaucoup de clients mécontents ne se plaignent pas et ne reviennent pas."),
    ("single", "Quelle est la première étape du traitement d'une réclamation ?", None,
     ["Proposer un geste commercial", "Écouter le client sans l'interrompre", "Se justifier", "Appeler la police"], [1],
     "Un client qui a pu tout dire est plus réceptif à la solution."),
    ("multiple", "Quelles sont des erreurs à éviter face à une réclamation ?", None,
     ["Minimiser le problème", "Accuser un collègue", "Promettre l'impossible", "Reformuler la demande"], [0, 1, 2],
     "La reformulation est au contraire une étape essentielle."),
    ("single", "Le geste commercial :", None,
     ["Remplace la résolution du problème", "Accompagne la solution, dans la limite de sa marge de manœuvre", "Est toujours une nuit offerte", "Est interdit"], [1],
     "Au-delà de sa marge, on en réfère à son responsable."),
    ("single", "Pourquoi enregistrer chaque réclamation ?", None,
     ["Pour sanctionner les clients", "Pour analyser et corriger les problèmes récurrents", "Par habitude", "Pour la publier"], [1],
     "Une panne récurrente révélée par les réclamations doit être traitée à la source."),
    ("single", "Que se cache-t-il souvent derrière un comportement difficile ?", None,
     ["De la méchanceté pure", "Une émotion : fatigue, stress, déception, peur", "Un jeu", "Rien"], [1],
     "Comprendre l'émotion aide à ne pas prendre l'agressivité personnellement."),
    ("single", "Comment désamorcer un client en colère ?", None,
     ["Hausser le ton", "Rester calme, écouter, accueillir l'émotion et recentrer sur la solution", "L'ignorer", "Le contredire point par point"], [1],
     "Proposer de s'isoler à l'écart des autres clients aide aussi."),
    ("single", "Que faire si un client devient insultant ?", None,
     ["Tout accepter", "Rappeler calmement le cadre et faire appel à un responsable", "L'insulter en retour", "Partir sans rien dire"], [1],
     "En cas de menace ou de violence, on se met en sécurité et on contacte les secours."),
    ("single", "Que sont les moments de vérité ?", None,
     ["Les moments où l'on dit la vérité", "Les instants où le client juge la qualité de l'établissement", "Les inventaires", "Les réunions d'équipe"], [1],
     "Le premier contact, la chambre, un problème, la facture en font partie."),
    ("true_false", "La qualité de service est l'affaire de toute l'équipe, pas seulement de la réception.", None,
     ["Vrai", "Faux"], [0],
     "Vrai : les relèves transmettent les informations pour que le client n'ait jamais à se répéter."),
]

QUIZ_M5 = [
    ("single", "Quelle est la langue la plus utilisée avec les touristes étrangers ?", None,
     ["Le latin", "L'anglais", "Le russe", "Le grec"], [1],
     "D'autres langues sont utiles selon la clientèle de l'établissement."),
    ("single", "Comment dire « Bon séjour » en anglais ?", None,
     ["« Good stay »", "« Enjoy your stay! »", "« Nice sleep »", "« Goodbye room »"], [1],
     "C'est la formule courante pour conclure l'accueil."),
    ("multiple", "Comment communiquer sans langue commune ?", None,
     ["Parler lentement avec des mots simples", "Écrire les chiffres et informations clés", "Utiliser un plan et des pictogrammes", "Crier plus fort"], [0, 1, 2],
     "Les outils de traduction et les collègues peuvent aussi aider."),
    ("single", "Pourquoi faire relire les fiches traduites ?", None,
     ["Par décoration", "Pour éviter les erreurs de traduction", "Par obligation légale", "Pour les allonger"], [1],
     "Une erreur sur une consigne de sécurité pourrait avoir des conséquences."),
    ("single", "Comment vérifier qu'un client étranger a compris une information importante ?", None,
     ["Supposer qu'il a compris", "La répéter, l'écrire ou faire reformuler sans condescendance", "Parler plus vite", "Ne rien vérifier"], [1],
     "L'heure de départ ou le montant de la facture doivent être bien compris."),
    ("single", "Comment utiliser les repères culturels ?", None,
     ["Comme des vérités sur chaque individu", "Comme des repères, en s'adaptant à la personne en face de soi", "Pour faire des plaisanteries", "Pour choisir à la place du client"], [1],
     "Chaque client est unique : on évite les stéréotypes."),
    ("single", "Le pourboire est-il obligatoire au restaurant en France ?", None,
     ["Oui, 20 % obligatoires", "Non, le service est compris dans les prix", "Oui, 10 % minimum", "Seulement le dimanche"], [1],
     "Laisser un pourboire reste un choix libre du client satisfait."),
    ("single", "Que faire face à un malentendu culturel ?", None,
     ["L'ignorer", "Clarifier avec bienveillance et s'excuser si nécessaire", "Se moquer", "Refuser de servir le client"], [1],
     "Dans le doute, on privilégie les gestes simples et ouverts."),
    ("single", "Comment aborder les sujets religieux ou politiques avec les clients ?", None,
     ["En donnant son avis", "En restant neutre et respectueux", "En plaisantant", "En les imposant"], [1],
     "On propose des informations utiles (lieux de culte, régimes) sans jugement."),
    ("true_false", "Quelques mots dans la langue du client peuvent créer une connexion chaleureuse.", None,
     ["Vrai", "Faux"], [0],
     "Vrai : même un simple « Buenas tardes » est souvent très apprécié."),
]

MODULES = [
    {"position": 1, "title": "Les fondamentaux de l'accueil", "status": "published",
     "description": "Enjeux, posture professionnelle et accueil physique.",
     "lessons": [
         ("importance", "L'importance de l'accueil", "Enjeux, métiers, qualités.", M1_L1, 20),
         ("posture", "La posture professionnelle", "Non-verbal, langage, discrétion.", M1_L2, 20),
         ("accueil-physique", "L'accueil physique étape par étape", "Cinq temps, check-in, check-out.", M1_L3, 20),
     ], "quiz": ("Quiz — Les fondamentaux de l'accueil", QUIZ_M1)},
    {"position": 2, "title": "Communiquer avec le client", "status": "published",
     "description": "Téléphone, écrit, découverte des besoins et conseil.",
     "lessons": [
         ("telephone", "L'accueil téléphonique", "Décrocher, attente, message, réservation.", M2_L1, 20),
         ("ecrit", "La communication écrite", "Emails, messages, avis en ligne.", M2_L2, 20),
         ("conseil", "Découvrir les besoins et conseiller", "Écoute active, questions, conseil.", M2_L3, 20),
     ], "quiz": ("Quiz — Communiquer avec le client", QUIZ_M2)},
    {"position": 3, "title": "Informer et servir", "status": "published",
     "description": "Information touristique, réservations et accessibilité.",
     "lessons": [
         ("information", "L'information touristique", "Territoire, sources, itinéraires.", M3_L1, 20),
         ("reservations", "Réservations et situations courantes", "Réservation, surbooking, demandes.", M3_L2, 20),
         ("accessibilite", "L'accessibilité et l'accueil de tous", "Handicap, bons réflexes, publics.", M3_L3, 20),
     ], "quiz": ("Quiz — Informer et servir", QUIZ_M3)},
    {"position": 4, "title": "Réclamations et qualité", "status": "published",
     "description": "Réclamations, clients difficiles et qualité de service.",
     "lessons": [
         ("reclamations", "Traiter une réclamation", "Méthode, geste commercial, suivi.", M4_L1, 20),
         ("clients-difficiles", "Gérer les clients difficiles", "Émotions, désamorçage, limites.", M4_L2, 20),
         ("qualite", "Qualité de service et fidélisation", "Parcours, normes, fidélité.", M4_L3, 20),
     ], "quiz": ("Quiz — Réclamations et qualité", QUIZ_M4)},
    {"position": 5, "title": "L'accueil international", "status": "published",
     "description": "Accueil multilingue, interculturel et mini-projet.",
     "lessons": [
         ("multilingue", "L'accueil multilingue", "Anglais, autres langues, outils.", M5_L1, 20),
         ("interculturel", "La communication interculturelle", "Codes culturels, stéréotypes, usages.", M5_L2, 20),
         ("mini-projet", "Mini-projet : votre guide d'accueil", "Standards, scripts, situations.", M5_L3, 35),
     ], "quiz": ("Quiz — L'accueil international", QUIZ_M5)},
]
