"""Modules 3 à 5 de la formation « L'IA au travail » (voir ia_au_travail.py)."""

# ---------------------------------------------------------------------------
# Module 3 — Écrire et communiquer avec l'IA
# ---------------------------------------------------------------------------
M3_L1 = r"""
## Le premier jet, votre meilleur allié

L'email est la tâche où l'IA fait gagner le plus de temps. La méthode d'Inès : elle écrit en vrac **ce qu'elle veut dire**, puis demande à l'IA **comment le dire**.

```text
Notes : livraison des chaises reportée, fournisseur en retard, nouvelle date le 18,
désolée, on offre la livraison, rappeler si problème.

Consigne : À partir de ces notes, rédige un email au client (entreprise, relation
cordiale). Ton professionnel et chaleureux, 7 lignes maximum, avec un objet clair.
```

Le fond vient d'Inès, la forme vient de l'IA : c'est la bonne répartition.

## Les situations délicates

Pour un refus, une réclamation ou une mauvaise nouvelle, l'IA aide à trouver la bonne distance. Inès doit refuser un geste commercial :

```text
Un client demande un remboursement complet pour un écran livré avec une rayure.
Notre politique : remplacement gratuit ou avoir de 20 %, pas de remboursement après
14 jours (il est à 30 jours). Rédige une réponse qui refuse le remboursement, propose
les deux solutions, reconnaît le désagrément, sans se justifier à l'excès.
```

Elle demande ensuite : « Relis cette réponse comme le client mécontent : qu'est-ce qui pourrait l'agacer ? » La critique fait souvent apparaître une phrase maladroite.

## Ce qu'il faut toujours vérifier

- Les **engagements** : une IA peut promettre « un remboursement sous 48 h » que personne n'a validé.
- Les **noms, montants, dates et références** : à recopier depuis vos documents, jamais à laisser inventer.
- La **formule de politesse** : adaptée à la relation (on n'écrit pas « Bien à vous » à un collègue proche, ni « À plus » à un nouveau client).
- Le **style maison** : si votre entreprise tutoie ses clients ou signe d'une manière particulière, précisez-le.

## Répondre plus vite à des emails reçus

Inès colle un email reçu (anonymisé si besoin) et demande :

```text
Voici un email reçu. 1) Résume la demande en une phrase. 2) Liste les questions
auxquelles je dois répondre. 3) Propose une réponse de 6 lignes, en laissant entre
crochets les informations que je dois compléter.
```

Les crochets évitent que l'IA invente une date de livraison ou un prix.

## À retenir

- Vous apportez le fond, l'IA propose la forme.
- Pour une situation délicate, faites relire la réponse du point de vue du destinataire.
- Vérifiez engagements, montants, dates et formule de politesse.
- Laissez des crochets pour les informations à remplir vous-même.

## Exercices

### Exercice 1 — Des notes à l'email

Écrivez la consigne qui transforme ces notes en email : « réunion budget déplacée jeudi 14 h, salle B, apporter chiffres T3, prévenir Marc absent ».

```solution-text
« À partir de ces notes, rédige un email à l'équipe (une dizaine de collègues) pour annoncer
que la réunion budget est déplacée au jeudi 14 h en salle B. Demande d'apporter les chiffres
du troisième trimestre. Ton simple et direct, 5 lignes, avec un objet. »
L'information sur Marc ne concerne pas toute l'équipe : Inès le prévient à part.
```
"""

M3_L2 = r"""
## Résumer, c'est choisir

Un bon résumé ne raccourcit pas seulement : il **sélectionne** ce qui compte pour un lecteur donné. La même réunion se résume différemment pour la direction (décisions, budget), pour l'équipe (actions, échéances) ou pour un client (ce qui le concerne).

```text
Voici le compte rendu brut de la réunion de lundi. Rédige un résumé pour la directrice
qui n'y était pas : 1) les 3 décisions prises, 2) les points de désaccord, 3) un tableau
des actions avec responsable et échéance. 150 mots maximum hors tableau.
```

## Les documents longs

Pour un rapport de vingt pages, procédez par **couches** :

1. « Donne la structure du document : titres des parties en une ligne chacune. »
2. « Résume la partie 3 en 10 lignes. »
3. « Quels chiffres clés apparaissent dans ce document ? Indique la page ou la section. »

Demander **où** se trouve chaque information permet de la vérifier en quelques secondes dans l'original. Si l'assistant ne peut pas citer l'endroit, méfiance : il a peut-être comblé un trou.

## Les pièges du résumé

- **L'omission** : une réserve importante (« sous réserve de l'accord du client ») disparaît du résumé, qui devient trompeur.
- **L'ajout** : l'IA complète avec des généralités qui ne figurent pas dans le texte.
- **La déformation** : « envisager une hausse » devient « une hausse est décidée ».

Pour un document qui engage (contrat, décision RH, compte rendu officiel), comparez toujours le résumé aux passages clés de l'original.

## Synthétiser plusieurs sources

Inès doit comparer trois devis de traiteur. Elle colle les trois textes et demande :

```text
Compare ces trois devis dans un tableau : prix total TTC, nombre de personnes,
ce qui est inclus, ce qui est en option, conditions d'annulation. Signale toute
information manquante par « non précisé » au lieu de la deviner.
```

La dernière phrase est essentielle : sans elle, l'IA pourrait supposer que le service est inclus chez les trois traiteurs.

## À retenir

- Résumer, c'est sélectionner pour un lecteur précis.
- Pour un long document, procédez par couches et demandez où se trouve chaque information.
- Surveillez omissions, ajouts et déformations.
- Faites écrire « non précisé » au lieu de laisser deviner.

## Exercices

### Exercice 2 — Repérer une déformation

Un résumé produit par l'IA indique : « Le comité a validé le recrutement de deux développeurs. » Le compte rendu original dit : « Le comité est favorable au recrutement de deux développeurs, sous réserve de la signature du contrat avec le client Nova. » Quel est le problème et quelle consigne l'aurait évité ?

```solution-text
Le résumé transforme un avis favorable conditionnel en décision ferme : la condition a disparu.
Consigne préventive : « Conserve toutes les conditions et réserves (sous réserve de, si, à
condition que) et distingue les décisions prises des simples avis. »
```
"""

M3_L3 = r"""
## Traduire avec l'IA

Les assistants traduisent bien les textes courants, souvent mieux qu'un traducteur automatique classique, car on peut **préciser le contexte** :

```text
Traduis cet email en anglais britannique pour un fournisseur avec qui nous travaillons
depuis deux ans. Ton cordial et professionnel. Conserve les montants en euros et
les dates au format jour mois année écrit en toutes lettres.
```

Pour un texte qui engage juridiquement (contrat, conditions générales, notice de sécurité), la traduction par IA est un **brouillon** : faites-la valider par un professionnel.

## Vérifier une traduction sans parler la langue

Inès ne parle pas allemand mais doit écrire à un client à Munich. Elle utilise la **traduction inverse** :

1. Elle fait traduire son message en allemand.
2. Dans une **nouvelle conversation**, elle demande de retraduire le texte allemand en français.
3. Elle compare : si le sens a changé, elle reformule l'original plus simplement.

Ce contrôle n'est pas parfait, mais il repère les contresens grossiers.

## Adapter le ton et le niveau de langue

Le même message doit parfois exister en plusieurs versions :

| Destinataire | Consigne |
|---|---|
| Direction | « Version synthétique, chiffres en premier, 5 lignes. » |
| Équipe | « Version conviviale, tutoiement, avec les actions de chacun. » |
| Clients | « Version rassurante, sans jargon interne. » |
| Grand public | « Niveau collège, phrases courtes, un exemple concret. » |

L'IA est excellente pour **simplifier** un texte technique, ce que l'on appelle parfois le **FALC** (facile à lire et à comprendre). Demandez : « Réécris ce texte pour qu'un lecteur qui n'est pas du métier le comprenne, sans perdre d'information importante. »

## Garder sa propre voix

Un texte entièrement produit par l'IA se reconnaît : formules toutes faites, enthousiasme uniforme, mêmes structures. Pour garder votre style :

- donnez un **exemple** de texte que vous avez écrit ;
- supprimez les adjectifs superflus (« incroyable », « essentiel », « crucial ») ;
- relisez à voix haute : une phrase que vous ne diriez jamais doit être réécrite.

## À retenir

- Précisez le contexte et le destinataire pour une traduction juste.
- La traduction inverse repère les contresens grossiers.
- Un texte qui engage juridiquement doit être validé par un professionnel.
- Gardez votre voix : exemple personnel, moins d'adjectifs, lecture à voix haute.

## Exercices

### Exercice 3 — Adapter une note technique

Rédigez une consigne qui adapte une note interne technique (« migration du serveur de messagerie samedi de 8 h à 12 h, coupure du service ») pour l'ensemble des salariés.

```solution-text
« Réécris cette information pour tous les salariés, qui ne sont pas informaticiens :
expliquer simplement que la messagerie sera indisponible samedi de 8 h à 12 h pour une
opération de maintenance, ce qu'ils doivent faire (rien, ou sauvegarder un brouillon),
et qui contacter en cas de problème. Ton rassurant, 5 lignes, sans jargon technique. »
```
"""

# ---------------------------------------------------------------------------
# Module 4 — Analyser et organiser
# ---------------------------------------------------------------------------
M4_L1 = r"""
## L'IA et les tableaux

Les assistants savent lire un tableau collé ou un fichier joint (selon l'outil et vos droits) et répondre à des questions dessus. Inès colle l'extrait anonymisé des ventes du trimestre :

```text
Voici les ventes par produit et par mois. 1) Quels sont les 3 produits qui progressent
le plus ? 2) Y a-t-il un mois anormal ? 3) Présente la réponse dans un tableau puis
en 3 phrases pour la directrice.
```

L'IA repère vite des tendances et des anomalies. Mais attention aux **calculs** : un modèle de langage peut se tromper sur une somme ou une moyenne, surtout s'il ne s'appuie pas sur un outil de calcul intégré.

## Faire calculer par le tableur, pas par l'IA

La bonne pratique : demander à l'IA **la formule**, et laisser le tableur calculer.

```text
Dans Excel, la colonne B contient les montants et la colonne C le nom du commercial.
Quelle formule donne le total des ventes de « Nadia » ? Explique chaque argument.
```

Réponse attendue : `=SOMME.SI(C:C;"Nadia";B:B)`. Inès vérifie la formule sur trois lignes calculées à la main : si le résultat est juste, elle peut l'étendre en toute confiance. C'est plus fiable qu'un total donné directement par l'IA.

## Classer et nettoyer

L'IA rend de grands services pour remettre de l'ordre :

- classer 200 commentaires clients par thème (livraison, prix, qualité, service) ;
- uniformiser une liste de noms de villes mal orthographiés ;
- transformer un texte en tableau (« extrais nom, date et montant de chaque ligne »).

Sur de gros volumes, vérifiez un **échantillon** : prenez dix lignes au hasard et contrôlez-les.

## Ne pas confondre corrélation et cause

Si l'IA conclut que « les ventes augmentent parce que nous avons publié plus sur LinkedIn », posez la question : est-ce démontré, ou les deux simplement arrivés en même temps ? Demandez-lui : « Quelles autres explications possibles ? » C'est souvent la question la plus utile.

## À retenir

- L'IA repère tendances et anomalies dans un tableau.
- Demandez-lui la formule et laissez le tableur calculer.
- Contrôlez un échantillon sur les gros volumes.
- Une simultanéité n'est pas une cause : demandez d'autres explications.

## Exercices

### Exercice 1 — Compter des factures

Inès veut compter, dans Excel, les factures dont le montant (colonne D) dépasse 1 000 €. Écrivez la consigne à donner à l'IA, puis la formule attendue.

```solution-text
Consigne : « Dans Excel, la colonne D contient des montants de factures. Quelle formule
compte les factures supérieures à 1 000 € ? Explique-la. »
Formule : =NB.SI(D:D;">1000")
On vérifie ensuite sur un petit extrait que le résultat correspond au comptage manuel.
```
"""

M4_L2 = r"""
## Trouver des idées en quantité

Pour un brainstorming, l'IA est un partenaire infatigable. La clé : demander **beaucoup** d'idées, **variées**, puis trier soi-même.

```text
Notre PME veut fidéliser ses clients professionnels. Propose 15 idées, classées en trois
catégories : sans budget, budget inférieur à 1 000 €, budget plus important. Pour chaque
idée, une ligne d'explication.
```

Les premières idées sont souvent banales. Relancez : « Encore 10 idées plus originales, que nos concurrents n'appliquent probablement pas. »

## Croiser les points de vue

Demandez à l'IA d'adopter successivement plusieurs rôles :

```text
Évalue l'idée « programme de parrainage client » successivement comme :
1) le directeur financier, 2) un client fidèle, 3) un commercial. Pour chaque rôle,
deux avantages et deux risques.
```

Cette technique, proche des « chapeaux de Bono », aide à anticiper les objections avant une réunion.

## Construire un plan

Inès doit rédiger un guide d'accueil des nouveaux salariés. Elle demande un **plan**, pas le guide :

```text
Propose le plan d'un guide d'accueil de 6 pages pour une PME de 25 personnes :
5 parties maximum, avec pour chacune les informations indispensables.
Signale ce qui doit absolument être vérifié auprès des RH.
```

Avec le plan validé, elle rédige partie par partie, en fournissant les informations réelles de l'entreprise (horaires, mutuelle, outils).

## Arbitrer : une grille de décision

Pour choisir entre plusieurs options, l'IA peut construire une **grille multicritère** :

```text
Nous hésitons entre trois logiciels de facturation. Critères : prix, facilité d'usage,
intégration avec notre banque, support en français. Construis une grille avec une
pondération que je pourrai modifier, sans attribuer de note : laisse les cases vides.
```

Laisser les cases vides est volontaire : les notes doivent venir de vos essais réels, pas des impressions de l'IA sur des produits qu'elle connaît mal ou de façon datée.

## À retenir

- Demandez beaucoup d'idées, classées, puis relancez pour plus d'originalité.
- Faites évaluer une idée depuis plusieurs rôles.
- Demandez un plan avant le texte complet.
- Remplissez vous-même les notes d'une grille de décision.

## Exercices

### Exercice 2 — Brainstorming encadré

Écrivez une consigne de brainstorming pour trouver des idées d'animation d'un stand de salon professionnel, avec au moins deux contraintes.

```solution-text
« Nous tenons un stand de 9 m² sur un salon professionnel de l'équipement de bureau.
Propose 12 idées d'animation pour attirer les visiteurs, budget total inférieur à 500 €,
réalisables par deux personnes. Classe-les de la plus simple à la plus ambitieuse,
une ligne d'explication chacune. »
```
"""

M4_L3 = r"""
## Préparer une réunion

Une réunion efficace se prépare. Inès demande à l'IA un **ordre du jour** à partir de l'objectif :

```text
Réunion d'équipe d'une heure pour décider de l'organisation des congés d'été.
Participants : 8 personnes. Propose un ordre du jour minuté avec, pour chaque point,
l'objectif (informer, débattre ou décider) et le document à préparer.
```

Préciser si chaque point vise à **informer, débattre ou décider** évite les réunions qui se terminent sans conclusion.

## Le compte rendu

Après la réunion, Inès colle ses notes prises en vrac :

```text
Voici mes notes. Rédige le compte rendu : participants, décisions, points en suspens,
tableau des actions (qui, quoi, pour quand). Ne complète pas les échéances manquantes :
écris « à définir ».
```

Certains outils de visioconférence génèrent désormais un résumé automatique. Le principe reste le même : relire avant de diffuser, car une décision mal transcrite devient vite « officielle ».

## Planifier un projet à rebours

Le **rétroplanning** part de la date finale et remonte le temps. L'IA en propose une première version en quelques secondes :

```text
Nous lançons une nouvelle gamme de produits le 15 septembre. Établis un rétroplanning :
étapes, durée estimée de chacune, dépendances (ce qui doit être fini avant), et marque
les étapes critiques. Présente-le dans un tableau du plus lointain au plus proche.
```

Les **durées** proposées sont des estimations génériques : ajustez-les avec l'équipe, qui connaît les délais réels des fournisseurs et des validations internes.

## Suivre les tâches au quotidien

Inès commence sa journée par cette demande, avec la liste de ses tâches :

```text
Voici mes tâches du jour. Classe-les selon l'urgence et l'importance (matrice
d'Eisenhower), propose un ordre de traitement et signale ce que je pourrais déléguer.
```

L'IA ne connaît pas les priorités politiques de l'entreprise : Inès ajuste, mais elle a gagné un point de départ.

## À retenir

- Un ordre du jour précise pour chaque point : informer, débattre ou décider.
- Un compte rendu se relit avant diffusion ; les échéances manquantes restent « à définir ».
- Un rétroplanning de l'IA est un point de départ, à ajuster avec l'équipe.
- La matrice d'Eisenhower aide à ordonner la journée.

## Exercices

### Exercice 3 — Un tableau d'actions fiable

Rédigez la consigne qui transforme des notes de réunion en tableau d'actions, sans risque d'invention.

```solution-text
« À partir de mes notes ci-dessous, crée un tableau des actions avec trois colonnes :
responsable, action, échéance. N'invente aucune information : si le responsable ou
l'échéance n'apparaît pas dans les notes, écris "à définir". Ajoute sous le tableau
la liste des questions restées sans réponse. »
```
"""

# ---------------------------------------------------------------------------
# Module 5 — Une IA fiable et responsable
# ---------------------------------------------------------------------------
M5_L1 = r"""
## Pourquoi tout vérifier

Une réponse d'IA peut être fluide, bien structurée, convaincante… et fausse. Les erreurs les plus fréquentes :

- des **sources inventées** (articles, jurisprudences, études qui n'existent pas) ;
- des **chiffres approximatifs ou datés** (taux, seuils, tarifs réglementés) ;
- des **confusions** entre pays (droit américain présenté comme droit français) ;
- des **calculs erronés**.

Un avocat américain a ainsi été sanctionné en 2023 pour avoir cité devant un tribunal des décisions de justice inventées par une IA. La leçon vaut pour tous : **vous signez, vous êtes responsable**.

## La méthode de vérification en quatre gestes

1. **Repérer** les affirmations vérifiables : chiffres, dates, noms, citations, règles.
2. **Remonter à la source primaire** : texte de loi sur legifrance.gouv.fr, fiche pratique sur service-public.fr, site officiel de l'organisme, document interne.
3. **Recouper** : deux sources fiables indépendantes valent mieux qu'une.
4. **Dater** : une information juste en 2024 peut être fausse aujourd'hui.

## Faire travailler l'IA pour la vérification

L'IA peut aussi aider à vérifier, à condition de bien lui demander :

```text
Liste toutes les affirmations factuelles de ton texte précédent (chiffres, dates,
règles) dans un tableau, avec pour chacune le type de source officielle à consulter
pour la vérifier.
```

Les assistants connectés au web affichent parfois leurs sources : **cliquez** sur les liens. Il arrive qu'une source citée existe mais ne dise pas ce que l'IA lui attribue.

## Les signaux d'alerte

Méfiez-vous particulièrement quand la réponse :

- donne un chiffre très précis sans source ;
- cite une étude ou un article avec un titre trop parfait ;
- répond avec assurance à une question très pointue ou très récente ;
- change d'avis dès que vous contestez (« Vous avez raison, c'est en réalité… »).

Ce dernier point est important : un assistant a tendance à **aller dans votre sens**. Si vous suggérez une réponse, il risque de la confirmer. Posez des questions neutres.

## À retenir

- Une réponse fluide peut être fausse : vous signez, vous êtes responsable.
- Repérer, remonter à la source primaire, recouper, dater.
- Cliquez sur les sources citées : elles ne disent pas toujours ce qu'on leur attribue.
- Posez des questions neutres : l'IA tend à aller dans votre sens.

## Exercices

### Exercice 1 — Vérifier une règle

L'IA affirme : « En France, la période d'essai d'un CDI pour un employé est de 2 mois, renouvelable une fois. » Comment Inès vérifie-t-elle cette information ?

```solution-text
Elle consulte la source primaire : le Code du travail sur legifrance.gouv.fr ou la fiche
« Période d'essai » sur service-public.fr. Elle vérifie aussi la convention collective de
l'entreprise, qui peut prévoir des durées plus courtes, et les conditions de renouvellement
(prévu par un accord de branche et par le contrat). Elle ne recopie jamais la règle
directement depuis l'IA.
```
"""

M5_L2 = r"""
## Données personnelles : le RGPD s'applique

Le **RGPD** (règlement général sur la protection des données) s'applique aussi quand vous utilisez une IA. Concrètement :

- ne transmettez à un outil que les données **nécessaires** à la tâche (principe de minimisation) ;
- les données **sensibles** (santé, opinions, origine, vie syndicale…) demandent une prudence maximale ;
- l'outil doit être **autorisé** par l'entreprise, qui doit savoir où partent les données.

La CNIL publie des recommandations sur l'IA : c'est la référence en France pour les bonnes pratiques.

## Décisions et personnes

Une décision qui produit des effets importants sur une personne (recrutement, licenciement, crédit) ne doit pas reposer **uniquement** sur un traitement automatisé : le RGPD donne aux personnes des droits face à ces décisions. Utiliser l'IA pour **aider** à rédiger une offre d'emploi est courant ; la laisser **trier seule** des candidatures pose des problèmes juridiques et de biais.

## Les biais

Un modèle apprend à partir de textes produits par des humains, avec leurs stéréotypes. Il peut par exemple associer certains métiers à un genre. Inès relit donc ses offres d'emploi produites avec l'IA : écriture neutre ou inclusive selon la politique de l'entreprise, aucun critère discriminatoire (âge, origine, situation familiale), qui serait d'ailleurs illégal.

## Droit d'auteur et transparence

- Ne demandez pas à l'IA de **reproduire** un texte protégé (article de presse, livre) pour le diffuser.
- Une image ou un texte générés peuvent ressembler à une œuvre existante : soyez prudent pour un usage commercial.
- Selon le contexte, il est honnête d'**indiquer** qu'un contenu a été produit avec l'aide de l'IA, et c'est parfois obligatoire.

## Le règlement européen sur l'IA

L'Union européenne a adopté en 2024 un règlement sur l'intelligence artificielle (souvent appelé **AI Act**), appliqué progressivement. Il classe les usages par niveau de risque : certains sont interdits, d'autres (comme certains usages en recrutement) sont dits « à haut risque » et très encadrés, et des obligations de transparence s'appliquent par exemple aux contenus générés. Pour un usage bureautique courant, retenez surtout : outil autorisé, données protégées, décision humaine, transparence.

## À retenir

- Le RGPD s'applique : minimisation, prudence sur les données sensibles, outil autorisé.
- Une décision importante sur une personne ne repose pas uniquement sur un traitement automatisé.
- Relisez les contenus pour écarter biais et critères discriminatoires.
- Le règlement européen sur l'IA classe les usages par niveau de risque.

## Exercices

### Exercice 2 — Trier des CV avec l'IA ?

Un manager propose de confier à une IA grand public le tri de 300 CV pour ne garder que les 20 meilleurs. Citez trois problèmes.

```solution-text
1. Données personnelles : les CV contiennent des informations personnelles envoyées à un
   outil non autorisé, sans information des candidats.
2. Décision automatisée : écarter des candidats uniquement par un traitement automatisé
   pose un problème au regard du RGPD et du règlement européen sur l'IA (recrutement = haut risque).
3. Biais : l'IA peut reproduire des discriminations (genre, âge, origine), ce qui est illégal.
```
"""

M5_L3 = r"""
## Le mini-projet

Vous allez organiser **une semaine de travail type** avec l'aide d'un assistant, comme Inès, en appliquant tout ce que vous avez appris. Prévoyez environ une heure.

## Étape 1 : inventaire

Listez dix tâches réelles de votre semaine (ou de celle d'Inès si vous n'êtes pas en poste) : emails, comptes rendus, tableaux, recherches, présentations. Pour chacune, notez le temps habituel.

## Étape 2 : tri

Classez chaque tâche dans l'une des trois catégories vues au module 1 :

| Catégorie | Exemple |
|---|---|
| L'IA aide beaucoup | Premier jet d'email, résumé, plan |
| L'IA aide avec vérification stricte | Chiffres, règles juridiques, traduction engageante |
| L'IA ne doit pas intervenir | Décision sur une personne, données sensibles non autorisées |

## Étape 3 : consignes

Pour les trois tâches où l'IA aide le plus, rédigez une consigne **RCTF** réutilisable avec des zones entre crochets, puis testez-la. Exemple d'Inès :

```text
Tu es assistante de gestion. Voici les notes de la réunion [nom] du [date].
Rédige le compte rendu : participants, décisions, points en suspens, tableau des actions
(qui, quoi, pour quand). N'invente aucune information : écris « à définir » si besoin.
150 mots maximum hors tableau.
```

## Étape 4 : vérification et mesure

Pour chaque résultat, appliquez la grille de relecture : exactitude, ton, naturel, données protégées. Notez le temps réel passé **relecture comprise** et comparez avec le temps habituel.

## Étape 5 : votre charte personnelle

Terminez par cinq règles personnelles, par exemple :

```text
1. Je n'envoie jamais un texte de l'IA sans l'avoir relu entièrement.
2. Je ne colle aucune donnée personnelle ou confidentielle dans un outil non autorisé.
3. Je vérifie tout chiffre ou toute règle à la source officielle.
4. Je garde les décisions qui concernent des personnes.
5. Je conserve mes meilleures consignes dans ma bibliothèque.
```

## À retenir

- Triez vos tâches : forte aide, aide avec vérification, pas d'IA.
- Des consignes RCTF réutilisables font gagner du temps chaque semaine.
- Mesurez le gain relecture comprise et fixez-vous des règles personnelles.

## Corrigé indicatif

```solution-text
Un résultat réussi comporte : 10 tâches avec leur temps habituel ; un tri argumenté en
3 catégories ; 3 consignes RCTF avec crochets, testées ; un tableau avant/après qui inclut
la relecture (un gain de 30 à 50 % sur les tâches rédactionnelles est fréquent, un gain nul
ou négatif sur les tâches de vérification est normal) ; 5 règles personnelles concrètes.
```

Bravo : vous savez maintenant utiliser l'IA comme un véritable assistant, efficace et maîtrisé.
"""

# ---------------------------------------------------------------------------
# Quiz
# ---------------------------------------------------------------------------
QUIZ_M3 = [
    ("single", "Quelle répartition du travail est recommandée pour un email ?", None,
     ["L'IA choisit le fond et la forme", "Vous donnez le fond, l'IA propose la forme",
      "L'IA envoie directement l'email", "Vous écrivez tout, l'IA ne sert qu'à l'orthographe"], [1],
     "Vous apportez les informations et l'intention ; l'IA propose la formulation, que vous relisez."),
    ("single", "Pourquoi laisser des crochets dans une réponse proposée par l'IA ?", None,
     ["Pour décorer le texte", "Pour éviter qu'elle invente des informations comme une date ou un prix",
      "Pour raccourcir l'email", "Pour traduire plus tard"], [1],
     "Les crochets signalent les informations que vous devez compléter vous-même au lieu de les laisser inventer."),
    ("multiple", "Que faut-il toujours vérifier dans un email rédigé avec l'IA ?", None,
     ["Les engagements pris au nom de l'entreprise", "Les montants et les dates", "La formule de politesse",
      "La police de caractères de l'assistant"], [0, 1, 2],
     "Engagements, données chiffrées et ton de la formule de politesse doivent être relus avant tout envoi."),
    ("single", "Qu'est-ce qu'un bon résumé ?", None,
     ["Le texte original raccourci au hasard", "Une sélection de ce qui compte pour un lecteur donné",
      "Une liste de tous les mots-clés", "Une traduction"], [1],
     "Résumer, c'est choisir : la même réunion se résume différemment pour la direction, l'équipe ou un client."),
    ("single", "Pourquoi demander à l'IA où se trouve une information dans un long document ?", None,
     ["Pour gagner de la place", "Pour pouvoir la vérifier rapidement dans l'original",
      "Pour qu'elle réponde plus vite", "Pour traduire le document"], [1],
     "Indiquer la section ou la page permet de contrôler l'information ; si l'IA ne peut pas la situer, méfiance."),
    ("multiple", "Quels sont les pièges d'un résumé par IA ?", None,
     ["L'omission d'une réserve", "L'ajout de généralités absentes du texte", "La déformation d'un avis en décision",
      "Un résumé trop bien orthographié"], [0, 1, 2],
     "Omission, ajout et déformation peuvent rendre un résumé trompeur, surtout pour un document qui engage."),
    ("single", "Comparer trois devis : quelle précision évite les suppositions ?", None,
     ["« Fais vite »", "« Écris non précisé si une information manque »", "« Sois créatif »",
      "« Utilise des emojis »"], [1],
     "Sans cette précision, l'IA peut supposer qu'une prestation est incluse alors que le devis ne le dit pas."),
    ("single", "À quoi sert la traduction inverse ?", None,
     ["À traduire plus vite", "À repérer les contresens en retraduisant vers la langue d'origine",
      "À choisir la meilleure langue", "À éviter la relecture"], [1],
     "Retraduire dans une nouvelle conversation et comparer avec l'original fait apparaître les contresens grossiers."),
    ("true_false", "Une traduction par IA d'un contrat peut être signée sans relecture professionnelle.", None,
     ["Vrai", "Faux"], [1],
     "Faux : pour un texte qui engage juridiquement, la traduction par IA reste un brouillon à faire valider."),
    ("multiple", "Comment garder sa propre voix dans un texte produit avec l'IA ?", None,
     ["Donner un exemple de texte écrit par soi", "Supprimer les adjectifs superflus", "Relire à voix haute",
      "Accepter toutes les formules proposées"], [0, 1, 2],
     "Un exemple personnel, la chasse aux adjectifs creux et la lecture à voix haute rendent le texte naturel."),
]

QUIZ_M4 = [
    ("single", "Pour un calcul dans un tableur, quelle est la meilleure pratique ?", None,
     ["Demander le résultat à l'IA", "Demander la formule à l'IA et laisser le tableur calculer",
      "Calculer de tête", "Arrondir les montants"], [1],
     "Le tableur calcule sans erreur ; l'IA est utile pour proposer et expliquer la formule, à tester sur un extrait."),
    ("single", "Quelle formule Excel totalise les montants de la colonne B pour « Nadia » en colonne C ?", None,
     ['=SOMME.SI(C:C;"Nadia";B:B)', '=NB.SI(B:B;"Nadia")', '=SOMME(B:B;"Nadia")', '=MOYENNE.SI(C:C;"Nadia")'], [0],
     "SOMME.SI prend la plage du critère, le critère, puis la plage à additionner : =SOMME.SI(C:C;\"Nadia\";B:B)."),
    ("single", "Comment contrôler un classement de 200 commentaires réalisé par l'IA ?", None,
     ["Tout accepter", "Vérifier un échantillon pris au hasard", "Refaire tout à la main", "Ne rien vérifier"], [1],
     "Contrôler une dizaine de lignes tirées au hasard permet d'estimer la fiabilité du classement."),
    ("single", "L'IA conclut qu'une hausse des ventes est due aux publications LinkedIn. Quelle question poser ?", None,
     ["« Peux-tu le dire plus fort ? »", "« Quelles autres explications possibles ? »",
      "« Combien de posts publier ? »", "« Est-ce une bonne nouvelle ? »"], [1],
     "Deux phénomènes simultanés ne prouvent pas une cause ; demander d'autres explications évite une conclusion hâtive."),
    ("multiple", "Pour un brainstorming efficace avec l'IA, il faut :", None,
     ["Demander beaucoup d'idées", "Les faire classer en catégories", "Relancer pour des idées plus originales",
      "Garder les trois premières sans trier"], [0, 1, 2],
     "La quantité, les catégories et les relances donnent de la variété ; c'est ensuite à vous de trier."),
    ("single", "Faire évaluer une idée par plusieurs rôles (financier, client, commercial) permet de :", None,
     ["Gagner du temps de rédaction", "Anticiper les objections et les risques",
      "Éviter de prendre une décision", "Traduire l'idée"], [1],
     "Changer de point de vue fait apparaître avantages et risques que l'on n'aurait pas vus seul."),
    ("single", "Pourquoi laisser vides les notes d'une grille de comparaison de logiciels ?", None,
     ["Pour gagner de la place", "Parce que les notes doivent venir de vos essais réels",
      "Parce que l'IA ne sait pas faire de tableaux", "Pour la cacher à la direction"], [1],
     "L'IA connaît mal ou de façon datée les produits ; les notes doivent refléter vos tests concrets."),
    ("single", "Dans un ordre du jour, à quoi sert de préciser « informer, débattre ou décider » ?", None,
     ["À allonger la réunion", "À éviter les réunions sans conclusion", "À choisir la salle",
      "À remplacer le compte rendu"], [1],
     "Savoir ce que chaque point doit produire permet de terminer la réunion avec des décisions claires."),
    ("true_false", "Les durées d'un rétroplanning proposées par l'IA peuvent être reprises sans ajustement.", None,
     ["Vrai", "Faux"], [1],
     "Faux : ce sont des estimations génériques, à ajuster avec l'équipe qui connaît les délais réels."),
    ("single", "Qu'est-ce que la matrice d'Eisenhower ?", None,
     ["Un tableau croisé dynamique", "Un classement des tâches selon l'urgence et l'importance",
      "Un modèle de compte rendu", "Une méthode de traduction"], [1],
     "Elle croise urgence et importance pour décider quoi faire, planifier, déléguer ou abandonner."),
]

QUIZ_M5 = [
    ("multiple", "Quelles erreurs une IA commet-elle fréquemment ?", None,
     ["Inventer des sources", "Donner des chiffres datés", "Confondre droit étranger et droit français",
      "Refuser systématiquement de répondre"], [0, 1, 2],
     "Sources inventées, chiffres datés et confusions entre pays sont les erreurs les plus courantes."),
    ("single", "Où vérifier une règle du Code du travail ?", None,
     ["Dans la réponse de l'IA", "Sur legifrance.gouv.fr ou service-public.fr", "Sur un forum", "Sur un réseau social"], [1],
     "La source primaire (Légifrance) ou la fiche officielle (service-public.fr) fait foi, avec la convention collective."),
    ("single", "Que signifie recouper une information ?", None,
     ["La raccourcir", "La confirmer avec deux sources fiables indépendantes", "La traduire", "La supprimer"], [1],
     "Recouper, c'est vérifier qu'au moins deux sources fiables et indépendantes disent la même chose."),
    ("true_false", "Si un assistant cite un lien, l'information est forcément exacte.", None,
     ["Vrai", "Faux"], [1],
     "Faux : la source peut exister sans dire ce que l'IA lui attribue ; il faut cliquer et lire."),
    ("single", "Pourquoi poser des questions neutres à l'IA ?", None,
     ["Pour qu'elle réponde plus vite", "Parce qu'elle a tendance à aller dans votre sens",
      "Pour économiser des mots", "Par politesse"], [1],
     "Un assistant tend à confirmer ce que vous suggérez ; une question neutre limite ce biais de complaisance."),
    ("single", "Selon le principe de minimisation du RGPD, on transmet à un outil :", None,
     ["Toutes les données disponibles", "Uniquement les données nécessaires à la tâche", "Les données anonymes seulement le lundi",
      "Les données des clients étrangers"], [1],
     "La minimisation impose de ne traiter que les données strictement nécessaires à l'objectif poursuivi."),
    ("single", "Peut-on confier seul à une IA le tri final des candidatures ?", None,
     ["Oui, c'est plus objectif", "Non, la décision doit rester humaine et ce traitement est très encadré",
      "Oui, si les CV sont en PDF", "Oui, pour moins de 100 CV"], [1],
     "Le RGPD protège contre les décisions uniquement automatisées et le recrutement est un usage à haut risque."),
    ("multiple", "Comment limiter les biais dans une offre d'emploi rédigée avec l'IA ?", None,
     ["Relire la neutralité du vocabulaire", "Supprimer tout critère discriminatoire", "Respecter la politique de l'entreprise",
      "Publier sans relecture"], [0, 1, 2],
     "L'IA reproduit des stéréotypes : relecture, suppression des critères illégaux et politique interne sont nécessaires."),
    ("single", "Comment le règlement européen sur l'IA classe-t-il les usages ?", None,
     ["Par prix", "Par niveau de risque", "Par pays", "Par langue"], [1],
     "L'AI Act classe les usages par niveau de risque : interdits, à haut risque, soumis à transparence, minimes."),
    ("multiple", "Quelles règles figurent dans une bonne charte personnelle d'usage de l'IA ?", None,
     ["Relire tout texte avant envoi", "Ne pas coller de données confidentielles dans un outil non autorisé",
      "Vérifier les chiffres à la source", "Laisser l'IA décider pour les personnes"], [0, 1, 2],
     "Relecture, protection des données et vérification à la source ; les décisions sur les personnes restent humaines."),
]
