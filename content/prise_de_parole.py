"""Contenu de la formation « Prise de parole et présentations » (SMK Academy).

Fil rouge : Mehdi, technicien de maintenance devenu chef d'équipe dans une entreprise de logistique,
qui doit désormais animer des réunions, présenter des résultats et parler devant la direction.
`scripts/build_seed.py --content prise_de_parole --json` produit content/build/prise-de-parole.json.
"""

COURSE = {
    "slug": "prise-de-parole",
    "title": "Prise de parole et présentations",
    "subtitle": "Parler avec aisance.",
    "description": (
        "Structurez un message clair, gérez le trac, maîtrisez votre voix et votre posture, captez "
        "l'attention, répondez aux questions et animez des réunions, en salle comme en visio. Vous "
        "suivez Mehdi, nouveau chef d'équipe qui doit apprendre à prendre la parole. Chaque leçon "
        "propose des exercices corrigés et chaque module se termine par un quiz noté sur 20."
    ),
    "category": "Management et RH",
    "category_slug": "management-rh",
    "topic": "Communication",
    "cover_label": "Oral",
    "level": "debutant",
    "duration_minutes": 240,
    "objectives": [
        "Structurer un message clair et adapté à son public",
        "Gérer le trac et gagner en assurance",
        "Utiliser sa voix, son regard et sa posture",
        "Répondre aux questions et aux objections",
        "Animer une réunion, en présentiel comme à distance",
    ],
    "prerequisites": ["Aucun prérequis"],
    "status": "published",
    "is_premium": True,
    "position": 85,
}

M1_L1 = r"""
## Partir du public

Une prise de parole réussie ne commence pas par « qu'est-ce que je veux dire ? » mais par « **qui** va m'écouter, et que doit-il retenir ? ». Le même sujet se présente très différemment à la direction, à son équipe ou à des clients.

Mehdi vient d'être nommé chef d'une équipe de huit techniciens dans un entrepôt. Lundi, il doit présenter en dix minutes au comité de direction un projet de réorganisation des horaires de maintenance.

## Les trois questions de préparation

1. **Qui est le public ?** Ce qu'il sait déjà, ce qui l'intéresse, ses inquiétudes possibles. La direction s'intéresse aux coûts, aux risques et aux résultats ; elle n'a pas besoin du détail technique des machines.
2. **Quel est l'objectif ?** Informer, convaincre, obtenir une décision, former, motiver ? Mehdi veut **obtenir l'accord** de la direction.
3. **Quel est le message principal ?** Une seule phrase que le public doit retenir.

```text
Message principal de Mehdi : « En décalant la maintenance préventive la nuit, nous réduisons
de 30 % les arrêts de production en journée, sans coût supplémentaire. »
```

Si vous ne pouvez pas résumer votre message en une phrase, votre public ne le pourra pas non plus.

## Le contexte

- **Durée** : dix minutes ne permettent pas de tout dire ; il faut choisir.
- **Lieu** : salle de réunion, amphithéâtre, visioconférence, atelier bruyant.
- **Moment** : un lundi matin après un week-end chargé ou en fin de journée, l'attention n'est pas la même.
- **Supports** : diapositives, tableau blanc, document distribué, aucun support.

## Choisir ce que l'on ne dira pas

Le réflexe du débutant est de tout dire pour montrer son travail. Le public retient en général **trois idées** au maximum. Mehdi a dix arguments ; il garde les trois qui comptent pour la direction (moins d'arrêts, coût nul, sécurité préservée) et met les autres en annexe, prêts pour les questions.

## À retenir

- On part du public : ce qu'il sait, ce qui l'intéresse, ce qui l'inquiète.
- On fixe l'objectif : informer, convaincre, obtenir une décision, former, motiver.
- Le message principal tient en une phrase.
- On choisit trois idées et on garde le reste pour les questions.

## Exercices

### Exercice 1 — Adapter le message

Mehdi doit présenter le même projet de maintenance de nuit à son équipe de techniciens. Quel est le message principal adapté à ce public et quelles inquiétudes doit-il anticiper ?

```solution-text
Message possible : « La maintenance préventive passe la nuit, avec des équipes volontaires, une prime de
nuit et un planning connu un mois à l'avance. »
Inquiétudes à anticiper : impact sur la vie personnelle, rémunération, volontariat ou obligation, sécurité
du travail de nuit, rotation entre les techniciens. Le message porte sur ce qui change pour eux, pas sur
les gains de production qui intéressent la direction.
```
"""

M1_L2 = r"""
## Une structure qui guide le public

À l'oral, le public ne peut pas revenir en arrière comme dans un texte. La **structure** doit donc être simple et annoncée. La plus universelle : **introduction, développement, conclusion**.

## L'introduction (10 à 15 % du temps)

Elle a trois fonctions :

1. **Capter l'attention** avec une accroche : une question, un chiffre frappant, une anecdote, une situation concrète.
2. **Annoncer le sujet et l'enjeu** : pourquoi le public doit-il écouter ?
3. **Annoncer le plan** : « Je vais vous présenter le constat, notre proposition, puis ce que nous vous demandons. »

```text
« Le mois dernier, la ligne 2 s'est arrêtée onze fois en pleine journée pour de la
maintenance. Onze fois, c'est 22 heures de production perdues. Je vais vous montrer
comment les éviter sans dépenser un euro de plus : d'abord le constat, puis notre
proposition, enfin la décision que nous attendons de vous. »
```

## Le développement (70 à 80 % du temps)

Trois parties au maximum, dans un ordre logique. Quelques plans classiques :

| Plan | Usage |
|---|---|
| Problème, causes, solution | Proposer un changement |
| Situation, complication, résolution | Raconter une évolution |
| Passé, présent, futur | Faire un bilan et des perspectives |
| Avantages, inconvénients, recommandation | Aider à décider |

Chaque partie défend **une idée**, illustrée par un exemple ou un chiffre. Les **transitions** relient les parties : « Voilà pour le constat. Que proposons-nous ? »

## La conclusion (10 % du temps)

On ne finit jamais par « voilà, c'est tout » ou « des questions ? ». La conclusion :

- **résume** les idées clés en une ou deux phrases ;
- **rappelle le message principal** ;
- **appelle à l'action** : « Nous vous demandons de valider le test de trois mois sur la ligne 2. »

Le public retient particulièrement le début et la fin : ce sont les moments à soigner en priorité.

## La règle des trois

Trois idées, trois exemples, trois arguments : le chiffre trois structure naturellement un discours et se retient facilement. Au-delà, le public se perd.

## À retenir

- Introduction : accroche, enjeu, annonce du plan.
- Développement : trois parties au plus, une idée chacune, reliées par des transitions.
- Conclusion : résumé, message principal, appel à l'action.
- Le début et la fin sont les moments les plus retenus ; la règle des trois aide à structurer.

## Exercices

### Exercice 1 — Rédiger une accroche et une conclusion

Mehdi présente à son équipe les résultats sécurité du trimestre : zéro accident, contre trois au trimestre précédent. Rédigez une accroche et une conclusion.

```solution-text
Accroche : « Il y a trois mois, trois d'entre nous ont été blessés. Ce trimestre : zéro accident.
Je vais vous expliquer ce qui a changé et ce que nous devons garder. »
Conclusion : « Zéro accident, ce n'est pas de la chance : c'est la vérification des protections avant
chaque intervention et le signalement des presque-accidents. Continuons : dès demain, chacun signale
au moins une situation à risque cette semaine. »
```
"""

M1_L3 = r"""
## Illustrer pour convaincre

Un discours composé uniquement d'idées abstraites ennuie et convainc peu. Les **illustrations** rendent le message concret et mémorable.

## Les exemples concrets

« Nous perdons du temps » ne frappe personne. « Jeudi dernier, Julien a attendu 45 minutes une pièce de rechange rangée dans le mauvais entrepôt » parle à tout le monde. Un exemple précis, avec des noms (anonymisés si besoin), des lieux et des chiffres, vaut mieux que dix généralités.

## Les chiffres

Les chiffres convainquent, à condition d'être **peu nombreux** et **parlants** :

- arrondir : « près d'un tiers » plutôt que « 31,7 % » ;
- comparer : « 22 heures perdues, soit presque trois jours de production » ;
- ramener à l'échelle humaine : « l'équivalent du salaire annuel d'un technicien ».

Un seul chiffre clé par idée suffit souvent. Trop de chiffres noient le message.

## Les histoires

Le cerveau retient mieux les **histoires** que les listes. Une histoire courte suit un schéma simple : une situation, un problème, une action, un résultat.

```text
« En mars, à 14 h, la ligne 2 s'arrête : courroie usée. Production bloquée, camions qui
attendent, client furieux. Nous avons changé la courroie en deux heures. Si nous l'avions
contrôlée la nuit précédente, rien de tout cela ne serait arrivé. C'est exactement ce que
propose la maintenance de nuit. »
```

## Les comparaisons et les images

Une comparaison rend une idée complexe accessible : « La maintenance préventive, c'est comme le contrôle technique d'une voiture : mieux vaut une heure au garage qu'une panne sur l'autoroute. » Choisissez des images issues de l'univers du public.

## Les supports visuels

Un support visuel (diapositive, schéma au tableau, objet réel) aide la compréhension, à condition de **soutenir** le discours sans le remplacer. Mehdi apporte la courroie usée en réunion : l'objet frappe plus qu'une photo. Pour les diapositives, la formation **Word, PowerPoint et Google Workspace** donne les règles de conception.

## Vérifier ses sources

Un chiffre faux ou une anecdote inventée ruine la crédibilité si quelqu'un le relève. Mehdi vérifie chaque chiffre dans le logiciel de maintenance et garde ses sources à portée de main pour les questions.

## À retenir

- Un exemple précis vaut mieux que dix généralités.
- Peu de chiffres, arrondis, comparés et ramenés à l'échelle humaine.
- Une histoire courte : situation, problème, action, résultat.
- Comparaisons tirées de l'univers du public, supports qui soutiennent le discours, sources vérifiées.

## Exercices

### Exercice 1 — Rendre concret

Transformez cette phrase abstraite en illustration concrète : « Le rangement des pièces de rechange n'est pas optimal et génère des pertes de temps. »

```solution-text
« La semaine dernière, Julien a cherché 45 minutes un roulement de 20 euros, rangé dans l'entrepôt B
au lieu de l'entrepôt A. Pendant ce temps, la ligne 3 était arrêtée. Multipliez par une dizaine de
recherches par semaine : c'est presque une journée de travail perdue chaque semaine. »
```
"""

M2_L1 = r"""
## Le trac, une réaction normale

Le **trac** est la peur ressentie avant ou pendant une prise de parole : cœur qui bat, mains moites, gorge sèche, trous de mémoire. C'est une réaction physiologique normale : le corps se prépare à un défi en libérant de l'adrénaline. Même les orateurs expérimentés le ressentent.

L'objectif n'est pas de supprimer le trac, mais de le **canaliser**. Une dose modérée d'adrénaline rend plus vif et plus présent.

Mehdi, lui, a les jambes qui tremblent rien qu'en pensant à la réunion de lundi.

## Comprendre ses peurs

Le trac se nourrit souvent de pensées comme :

- « Je vais avoir un trou de mémoire. »
- « Ils vont voir que je suis stressé. »
- « Ils vont me poser une question à laquelle je ne saurai pas répondre. »
- « Je ne suis pas légitime. »

Pour chaque peur, une réponse concrète :

| Peur | Réponse |
|---|---|
| Trou de mémoire | Des notes avec le plan et les mots-clés |
| Le stress se voit | Le public perçoit beaucoup moins le stress qu'on ne le croit |
| Question difficile | « Je ne sais pas, je vérifie et je vous réponds demain » est une réponse professionnelle |
| Pas légitime | On vous a demandé de parler parce que vous connaissez le sujet |

## La préparation, premier antidote

Le meilleur remède au trac est la **préparation**. Un orateur qui connaît son sujet, son plan, son introduction et sa conclusion a beaucoup moins de raisons d'avoir peur.

- **Répéter à voix haute**, au moins trois fois, idéalement debout.
- **Apprendre par cœur l'introduction** : les premières phrases sont les plus stressantes ; une fois lancé, le trac diminue.
- **Se filmer** avec son téléphone pour repérer ses tics.
- **Répéter devant une personne** de confiance.
- **Reconnaître les lieux** à l'avance si possible.

## La visualisation

Visualiser mentalement la présentation qui se passe bien (entrer dans la salle, prononcer l'introduction, voir les visages attentifs, répondre aux questions) prépare le cerveau. Cette technique est utilisée par de nombreux sportifs avant une compétition.

## À retenir

- Le trac est une réaction normale qu'on canalise plutôt qu'on supprime.
- Chaque peur a une réponse concrète.
- La préparation est le premier antidote : répéter, apprendre l'introduction, se filmer.
- La visualisation prépare mentalement le succès.

## Exercices

### Exercice 1 — Plan anti-trac

Mehdi présente lundi à 9 h au comité de direction. Rédigez son plan de préparation de jeudi à lundi.

```solution-text
Jeudi : finaliser le plan, le message principal et rédiger l'introduction et la conclusion mot pour mot.
Vendredi : répéter deux fois à voix haute, debout, chronomètre en main ; apprendre l'introduction par cœur.
Samedi ou dimanche : se filmer une fois et corriger un ou deux tics ; visualiser la présentation réussie.
Lundi matin : arriver tôt, vérifier la salle et le matériel, faire les exercices de respiration, relire
uniquement ses notes de plan. Préparer aussi trois réponses aux questions les plus probables.
```
"""

M2_L2 = r"""
## Agir sur le corps pour calmer l'esprit

Le trac se manifeste dans le corps ; on peut donc agir sur lui **par le corps**. Quelques techniques simples, à pratiquer avant de prendre la parole.

## La respiration

Sous le stress, la respiration devient courte et haute. Une **respiration lente et profonde** apaise le rythme cardiaque.

```text
Respiration en carré (à faire 3 à 5 fois) :
- inspirer par le nez en comptant jusqu'à 4 ;
- bloquer en comptant jusqu'à 4 ;
- expirer par la bouche en comptant jusqu'à 4 ;
- bloquer en comptant jusqu'à 4.
```

Une variante : faire l'expiration plus longue que l'inspiration (inspirer sur 4 temps, expirer sur 6 ou 8), ce qui favorise la détente. Ces exercices se pratiquent discrètement, même assis dans la salle juste avant son tour.

## La détente musculaire

- Contracter fortement les poings, les épaules, les jambes pendant cinq secondes, puis relâcher.
- Faire rouler les épaules, bouger la nuque doucement.
- Secouer les mains et les bras pour évacuer la tension.

## L'échauffement de la voix

Comme un sportif s'échauffe, l'orateur prépare sa voix :

- bâiller pour détendre la gorge ;
- faire vibrer les lèvres (comme un « brrr ») ;
- articuler exagérément quelques phrases ou virelangues (« Un chasseur sachant chasser… ») ;
- boire de l'eau à température ambiante plutôt que glacée.

## L'ancrage et la posture

Debout, les pieds écartés de la largeur des épaules, bien ancrés au sol, le poids réparti sur les deux jambes : cette posture stable donne une sensation de solidité. Mehdi prend cette position avant d'entrer et au début de sa présentation.

## Pendant la prise de parole

- **Ralentir** : le stress accélère le débit ; parler un peu plus lentement que naturellement.
- **Marquer des pauses** : elles permettent de respirer et de réfléchir.
- **Regarder des visages bienveillants** au début : il y en a toujours dans le public.
- **Avoir de l'eau** à portée de main.
- **Accepter les petites erreurs** : un mot qui accroche, une hésitation passent inaperçus si on continue calmement.

## Le trou de mémoire

Si un trou de mémoire survient : respirer, regarder ses notes, reformuler ce qu'on vient de dire (« Je disais donc que… »), ou passer au point suivant. Le public ne connaît pas votre plan : il ne remarque pas l'oubli.

## À retenir

- La respiration lente (en carré, expiration longue) apaise le stress.
- Détente musculaire et échauffement de la voix avant de parler.
- Une posture ancrée donne une sensation de stabilité.
- Ralentir, faire des pauses, accepter les petites erreurs, savoir rebondir après un trou de mémoire.

## Exercices

### Exercice 1 — Routine de cinq minutes

Composez une routine de cinq minutes que Mehdi peut faire dans le couloir avant d'entrer en réunion.

```solution-text
1 minute : respiration en carré, quatre cycles.
1 minute : contracter et relâcher poings et épaules, rouler les épaules, secouer les mains.
1 minute : bâiller, vibrer les lèvres, articuler la première phrase de l'introduction.
1 minute : posture ancrée, pieds à largeur d'épaules, visualiser l'entrée dans la salle et le début réussi.
1 minute : boire un peu d'eau, relire le plan sur ses notes, sourire et entrer.
```
"""

M2_L3 = r"""
## La confiance se construit

L'assurance à l'oral n'est pas un don : elle se **construit** par la pratique. Chaque prise de parole, même courte, renforce la confiance pour la suivante.

## Commencer petit

Mehdi ne commence pas par une conférence devant cent personnes. Il multiplie les petites occasions :

- prendre la parole une fois à chaque réunion d'équipe ;
- présenter un point de deux minutes au briefing du matin ;
- poser une question lors d'une réunion plus large ;
- animer un quart d'heure sécurité.

Ces petites victoires s'accumulent.

## Changer son discours intérieur

Le discours intérieur influence la performance. On remplace les pensées négatives par des pensées réalistes et encourageantes :

| Pensée négative | Pensée réaliste |
|---|---|
| « Je vais être nul. » | « J'ai préparé, je connais mon sujet. » |
| « Tout le monde va voir que je tremble. » | « Le public se concentre sur ce que je dis, pas sur mes mains. » |
| « Si je me trompe, c'est une catastrophe. » | « Une erreur se corrige, ce n'est pas grave. » |
| « Ils vont me juger. » | « Ils veulent que ma présentation soit utile. » |

## Le public est rarement hostile

La plupart du temps, le public souhaite que l'orateur réussisse : personne n'aime assister à une présentation ratée. Les participants sont souvent préoccupés par leurs propres sujets. Ce constat aide à relativiser l'enjeu.

## Demander des retours

Après chaque prise de parole, Mehdi demande un retour à une personne de confiance, avec deux questions précises :

- « Qu'est-ce qui a bien fonctionné ? »
- « Qu'est-ce que je pourrais améliorer en priorité ? »

Il travaille ensuite **un seul point** à la fois : ralentir le débit, puis regarder davantage le public, puis réduire les « euh ».

## Les tics de langage

Les « euh », « en fait », « du coup », « voilà » sont des tics très répandus. Pour les réduire :

- en prendre conscience (s'enregistrer, compter) ;
- remplacer le tic par un **silence** : une pause paraît plus assurée qu'un « euh » ;
- mieux préparer les transitions, où les tics apparaissent souvent.

## Célébrer les progrès

Noter après chaque prise de parole ce qui s'est bien passé permet de mesurer ses progrès. Au bout de quelques mois, Mehdi constate qu'il anime ses réunions sans y penser la veille.

## À retenir

- L'assurance se construit par la pratique, en commençant par de petites prises de parole.
- Remplacer les pensées négatives par des pensées réalistes.
- Le public souhaite généralement que l'orateur réussisse.
- Demander des retours précis, travailler un point à la fois, remplacer les tics par des silences.

## Exercices

### Exercice 1 — Plan de progression

Proposez à Mehdi un plan de progression sur un mois pour gagner en assurance, avec une action par semaine.

```solution-text
Semaine 1 : prendre la parole deux minutes à chaque briefing du matin pour présenter le planning du jour.
Semaine 2 : animer le quart d'heure sécurité de l'équipe, en s'enregistrant pour repérer ses tics.
Semaine 3 : présenter un point de cinq minutes lors de la réunion des chefs d'équipe, puis demander un
retour précis à un collègue.
Semaine 4 : travailler le point d'amélioration identifié (par exemple remplacer les « euh » par des pauses)
lors de deux nouvelles prises de parole, et noter les progrès constatés.
```
"""

M3_L1 = r"""
## La voix, premier instrument

À l'oral, la **voix** porte le message autant que les mots. Une voix monotone endort, une voix trop rapide perd le public, une voix trop faible n'atteint pas le fond de la salle. Quatre paramètres se travaillent.

## Le volume

Parler assez fort pour être entendu par la **dernière rangée**, sans crier. Le volume vient de la respiration, pas de la gorge : une respiration abdominale (le ventre se gonfle à l'inspiration) donne une voix plus posée et plus puissante, et fatigue moins.

Varier le volume crée du relief : baisser légèrement la voix pour une confidence attire l'attention ; la monter pour un point fort le souligne.

## Le débit

Le stress accélère le débit. Un débit d'environ 130 à 150 mots par minute est souvent cité comme confortable pour une présentation. Ralentir sur les idées importantes, les chiffres et les noms propres. Accélérer légèrement sur les éléments secondaires.

## L'articulation

Bien articuler, c'est prononcer distinctement chaque syllabe, en ouvrant la bouche. C'est essentiel dans une grande salle, en visioconférence ou devant un public dont le français n'est pas la langue maternelle. L'exercice classique : lire un texte à voix haute avec un stylo tenu horizontalement entre les dents, puis le relire sans : l'articulation est nettement plus claire.

## L'intonation et les pauses

L'**intonation** est la mélodie de la voix. Une intonation variée maintient l'attention ; une intonation plate endort. On monte en fin de question, on descend en fin d'affirmation pour paraître sûr de soi.

Les **pauses** sont un outil puissant :

- avant une idée importante, pour créer l'attente ;
- après une idée importante, pour la laisser s'installer ;
- entre deux parties, pour marquer la transition.

```text
« Le mois dernier, la ligne 2 s'est arrêtée... (pause) onze fois. (pause)
Onze fois en pleine journée. »
```

Une pause de deux secondes paraît très longue à l'orateur, mais naturelle au public.

## Entretenir sa voix

Boire de l'eau, éviter de forcer sur une voix enrouée, s'échauffer avant une longue intervention, et faire des pauses lors des journées de réunions.

## À retenir

- Volume suffisant pour la dernière rangée, porté par la respiration abdominale.
- Débit posé, ralenti sur les idées et chiffres importants.
- Articulation claire, intonation variée, affirmation qui descend en fin de phrase.
- Les pauses créent l'attente et laissent s'installer les idées.

## Exercices

### Exercice 1 — Placer les pauses

Indiquez où Mehdi doit placer des pauses et quels mots accentuer dans cette phrase : « Grâce à la maintenance de nuit, nous avons réduit les arrêts de production de trente pour cent, sans dépenser un euro de plus. »

```solution-text
« Grâce à la maintenance de nuit, (pause) nous avons réduit les arrêts de production (pause courte)
de TRENTE pour cent, (pause) sans dépenser UN euro de plus. (pause longue) »
On ralentit et on accentue le chiffre et l'argument du coût, puis on laisse le silence installer l'idée.
```
"""

M3_L2 = r"""
## Le langage du corps

Le public perçoit l'attitude de l'orateur avant même d'entendre ses mots. La **posture**, les **gestes** et le **regard** renforcent ou affaiblissent le message.

## La posture

Debout, de préférence : on respire mieux, la voix porte davantage et l'on a plus d'énergie.

- Pieds écartés de la largeur des épaules, bien ancrés.
- Dos droit, épaules relâchées, tête droite.
- Éviter de se balancer d'un pied sur l'autre, de s'appuyer sur la table ou de croiser les jambes.
- Se déplacer avec intention (pour se rapprocher du public lors d'une question, pour changer de partie), puis s'arrêter pour parler.

## Les gestes

Les mains accompagnent naturellement la parole. Quelques repères :

- garder les mains **visibles**, à hauteur de la taille, dans une zone entre la taille et les épaules ;
- des gestes **ouverts** (paumes visibles) inspirent confiance ;
- illustrer : compter sur ses doigts pour trois arguments, montrer une taille, une évolution ;
- éviter les gestes parasites : jouer avec un stylo, les mains dans les poches, les bras croisés, se toucher le visage.

Si les mains tremblent ou ne savent pas où se placer, tenir légèrement ses notes ou une télécommande aide.

## Le regard

Le **regard** crée le lien avec le public :

- balayer toute la salle, sans oublier les côtés et le fond ;
- regarder une personne le temps d'une phrase ou d'une idée, puis passer à une autre ;
- ne pas fixer l'écran, ses notes ou le plafond ;
- face à un petit groupe, regarder chacun ; face à un grand public, regarder des zones.

## Le visage et le sourire

Un visage expressif et un sourire sincère, quand le sujet le permet, mettent le public à l'aise. Pour un sujet grave (un accident, une restructuration), l'expression reste sérieuse : la cohérence entre le message et le visage est essentielle.

## La cohérence

Le langage du corps doit être **cohérent** avec les mots. Dire « je suis ravi d'être ici » les bras croisés en regardant ses chaussures sonne faux. Quand les mots et le corps se contredisent, le public croit le corps.

## La tenue

Une tenue adaptée au contexte et au public (ni trop décontractée, ni déguisée) permet d'être à l'aise et crédible. Pour Mehdi, devant la direction : une tenue propre et sobre, celle d'un chef d'équipe, sans chercher à imiter le costume du directeur.

## À retenir

- Debout, ancré, dos droit ; se déplacer avec intention.
- Mains visibles, gestes ouverts et illustratifs, sans gestes parasites.
- Balayer la salle du regard, une personne par idée.
- Expression et tenue cohérentes avec le message et le contexte.

## Exercices

### Exercice 1 — Corriger l'attitude

Lors de sa répétition filmée, Mehdi constate qu'il parle les mains dans les poches, regarde l'écran la plupart du temps et se balance d'avant en arrière. Proposez une correction pour chaque point.

```solution-text
Mains dans les poches : les sortir et les garder à hauteur de taille, en tenant éventuellement ses notes
ou une télécommande ; utiliser des gestes pour compter ses trois arguments.
Regard vers l'écran : connaître ses diapositives, jeter un bref coup d'œil puis se retourner vers le public
pour parler, en regardant une personne par idée.
Balancement : prendre une posture ancrée, pieds à largeur d'épaules, et ne se déplacer qu'avec intention.
```
"""

M3_L3 = r"""
## Capter et garder l'attention

L'attention du public baisse naturellement au fil d'une présentation. Les orateurs efficaces la **relancent** régulièrement.

## Les techniques d'accroche

Pour démarrer, ou relancer l'attention au milieu :

- une **question** au public : « Qui parmi vous a déjà attendu une pièce plus de trente minutes ? » (mains levées) ;
- un **chiffre** surprenant ;
- une **anecdote** vécue ;
- un **objet** montré (la courroie usée) ;
- une **citation** courte et pertinente ;
- une **situation** à imaginer : « Imaginez : jeudi, 14 h, la ligne s'arrête… ».

## Impliquer le public

Un public actif reste attentif :

- poser des questions et attendre réellement les réponses ;
- faire voter à main levée ;
- demander un exemple vécu ;
- proposer un court échange entre voisins (deux minutes) lors d'une formation ;
- utiliser un sondage en ligne en visioconférence.

## Varier le rythme

Toutes les sept à dix minutes environ, changer quelque chose : passer d'une explication à un exemple, d'une diapositive à un schéma au tableau, de l'orateur à une question au public, d'un ton sérieux à une touche d'humour. Ce changement relance l'attention.

## L'humour, avec prudence

L'humour détend et rapproche, à condition d'être :

- **naturel** (ne pas forcer si ce n'est pas son style) ;
- **bienveillant** (jamais aux dépens d'une personne ou d'un groupe) ;
- **adapté** au public et au sujet.

L'autodérision légère fonctionne souvent bien. En cas de doute, on s'abstient.

## Lire les signaux du public

Regards fuyants, téléphones sortis, bâillements : le public décroche. Plutôt que de continuer comme prévu, l'orateur réagit : poser une question, raccourcir une partie, passer à un exemple, proposer une courte pause si la séance est longue.

## Gérer son temps

Dépasser son temps est l'une des fautes les plus mal perçues, surtout devant une direction. Mehdi prévoit :

- une présentation de huit minutes pour un créneau de dix ;
- des parties « accordéon » qu'il peut raccourcir si le temps manque ;
- une montre posée devant lui (ou un chronomètre en mode Présentateur).

S'il manque de temps, il saute directement à la conclusion plutôt que d'accélérer : la conclusion et l'appel à l'action sont essentiels.

## À retenir

- Questions, chiffres, anecdotes, objets et situations captent l'attention.
- Impliquer le public par des questions, des votes et des échanges.
- Varier le rythme toutes les sept à dix minutes ; humour naturel et bienveillant.
- Lire les signaux de décrochage et toujours respecter son temps.

## Exercices

### Exercice 1 — Relancer l'attention

À la cinquième minute de sa présentation à l'équipe, Mehdi voit trois techniciens regarder leur téléphone. Proposez deux façons de relancer l'attention.

```solution-text
1. Poser une question directe et ouverte : « Qui a déjà dû intervenir en urgence en pleine production
   ce mois-ci ? Racontez-nous », puis s'appuyer sur la réponse pour illustrer le point suivant.
2. Changer de support et de rythme : sortir la courroie usée et la faire passer, ou dessiner au tableau
   le nouveau planning, en invitant l'équipe à repérer les créneaux qui posent problème.
```
"""

M4_L1 = r"""
## Les questions, une opportunité

La séance de **questions** fait souvent peur. Pourtant, elle montre que le public s'intéresse au sujet, et elle permet de préciser, de convaincre et de lever les doutes. Elle se prépare.

## Anticiper les questions

Avant sa présentation, Mehdi liste les questions probables, en se mettant à la place de chaque participant :

| Participant | Question probable |
|---|---|
| Directeur financier | « Combien coûte la prime de nuit ? » |
| Responsable production | « Que se passe-t-il si une panne survient malgré tout en journée ? » |
| Responsable RH | « Les techniciens sont-ils volontaires ? Qu'en pense le CSE ? » |
| Directeur de site | « Quand peut-on commencer et comment mesurer le résultat ? » |

Pour chacune, il prépare une réponse courte, avec un chiffre ou une preuve. Les éléments mis en annexe servent ici.

## La méthode pour répondre

1. **Écouter** la question jusqu'au bout, sans interrompre, en regardant la personne.
2. **Remercier ou valoriser** si c'est sincère (« Bonne question, c'est un point important »), sans en faire une formule systématique.
3. **Reformuler** si la question est longue ou si la salle ne l'a pas entendue : cela permet de vérifier la compréhension et de gagner quelques secondes de réflexion.
4. **Répondre** brièvement et précisément.
5. **Vérifier** : « Cela répond-il à votre question ? »

## Répondre à toute la salle

On commence sa réponse en regardant la personne qui a posé la question, puis on élargit le regard à toute la salle : la réponse intéresse tout le monde.

## Quand on ne sait pas

Il est tout à fait acceptable de ne pas connaître une réponse. L'erreur serait d'inventer.

```text
« Je n'ai pas ce chiffre en tête. Je vérifie auprès du service paie et je vous l'envoie
cet après-midi. »
```

Et on **tient sa promesse** : envoyer la réponse dans le délai annoncé renforce la crédibilité.

## Organiser le temps des questions

- Annoncer au début quand les questions seront prises (pendant ou à la fin).
- Prévoir du temps dans son créneau.
- S'il n'y a pas de question, en lancer une soi-même : « On me demande souvent… ».
- Terminer par la **conclusion** et l'appel à l'action, pas par la dernière question : on garde la main sur la fin.

## À retenir

- Les questions montrent l'intérêt du public et se préparent en se mettant à sa place.
- Écouter, valoriser si c'est sincère, reformuler, répondre brièvement, vérifier.
- Répondre en regardant toute la salle.
- Savoir dire « je ne sais pas, je reviens vers vous » et tenir sa promesse ; finir par sa conclusion.

## Exercices

### Exercice 1 — Préparer des réponses

Rédigez la réponse courte de Mehdi à la question du responsable production : « Que se passe-t-il si une panne survient malgré tout en journée ? »

```solution-text
« Une panne imprévue reste possible : la maintenance de nuit concerne la maintenance préventive, pas les
dépannages. Un technicien d'astreinte reste présent en journée pour les urgences, comme aujourd'hui. Notre
objectif est de réduire les arrêts dus à l'entretien programmé, qui représentent plus de la moitié des
arrêts actuels. Cela répond-il à votre question ? »
```
"""

M4_L2 = r"""
## Les questions difficiles

Certaines questions mettent l'orateur en difficulté : questions hors sujet, agressives, pièges, trop techniques, ou personnes qui monopolisent la parole. Le principe général : **rester calme et courtois**, quelle que soit la forme de la question.

## La question agressive

« Encore un projet de la direction pour nous faire travailler la nuit ! » Le réflexe de se défendre est naturel, mais une réponse sur le même ton envenime la situation.

1. **Accueillir l'émotion** sans la juger : « Je comprends que le travail de nuit inquiète. »
2. **Reformuler en question neutre** : « La question est de savoir si ce sera imposé ou volontaire. »
3. **Répondre sur le fond** : « Le dispositif repose sur le volontariat, avec une prime et une rotation. »
4. Si besoin, **proposer d'en reparler** en dehors de la réunion.

On répond au contenu, pas au ton.

## La question hors sujet

« Et pour le parking, vous comptez faire quelque chose ? » Mehdi reconnaît l'importance du sujet, explique qu'il ne relève pas de la présentation et propose une suite : « C'est un vrai sujet, mais pas celui d'aujourd'hui. Je le note et je le transmets aux services généraux. »

## La question piège ou très technique

Pour une question piège (« Donc vous reconnaissez que l'organisation actuelle était mauvaise ? »), on évite de reprendre les termes négatifs et on reformule positivement : « L'organisation actuelle a fonctionné ; nous proposons de l'améliorer. »

Pour une question très technique devant un public non spécialiste, on donne une réponse courte et on propose d'approfondir en aparté.

## La personne qui monopolise la parole

Un participant enchaîne les questions et les commentaires. Mehdi le remercie, puis ouvre aux autres : « Merci pour ces remarques. Je vous propose qu'on en parle à la fin ; avant, d'autres personnes ont-elles des questions ? »

## Les objections

Une **objection** n'est pas une attaque : c'est un doute légitime qui mérite une réponse. La méthode : écouter, reconnaître ce qui est juste dans l'objection (« Vous avez raison, le travail de nuit est plus fatigant »), puis apporter les éléments qui y répondent (« C'est pourquoi le dispositif limite à deux nuits par semaine et prévoit un repos compensateur »).

## Garder la maîtrise de soi

- Respirer avant de répondre.
- Ne jamais prendre une question comme une attaque personnelle.
- Ne pas se justifier longuement : une réponse courte paraît plus assurée.
- Si l'on s'est trompé, le reconnaître simplement : « Vous avez raison, je corrige ce chiffre. »

## À retenir

- Rester calme et courtois, répondre au contenu et non au ton.
- Question agressive : accueillir l'émotion, reformuler en question neutre, répondre.
- Hors sujet, piège, technique ou monopolisation : reconnaître, recadrer, proposer une suite.
- Une objection est un doute légitime : reconnaître ce qui est juste, puis répondre.

## Exercices

### Exercice 1 — Désamorcer une question agressive

Un technicien lance : « De toute façon, vos réunions ne servent à rien, rien ne change jamais ! » Rédigez la réponse de Mehdi.

```solution-text
« Je comprends la frustration : on a parfois eu l'impression de parler sans voir de changement.
La vraie question, c'est : qu'est-ce qui va concrètement changer cette fois ? Aujourd'hui, nous fixons
trois actions avec un responsable et une date chacune, et je vous ferai le point sur leur avancement à la
réunion du mois prochain. Si une action n'avance pas, je vous le dirai et nous verrons pourquoi. »
```
"""

M4_L3 = r"""
## Animer une réunion efficace

En devenant chef d'équipe, Mehdi anime désormais plusieurs réunions par semaine. Une réunion mal préparée fait perdre du temps à tout le monde ; une réunion bien animée produit des décisions.

## Avant la réunion

- **Se demander si la réunion est utile** : une information simple peut passer par un message.
- Définir l'**objectif** : informer, décider, résoudre un problème, faire le point.
- Inviter les **bonnes personnes**, et seulement elles.
- Envoyer un **ordre du jour** avec la durée de chaque point et les documents à lire.

```text
Réunion d'équipe maintenance - mardi 8 h 30 (30 minutes)
1. Bilan sécurité de la semaine (5 min) - informer
2. Planning de nuit de mars (15 min) - décider
3. Questions diverses (10 min)
À lire avant : le projet de planning (lien)
```

## Pendant la réunion

- **Commencer à l'heure**, rappeler l'objectif et l'ordre du jour.
- **Distribuer la parole** : solliciter les personnes discrètes (« Julien, qu'en penses-tu ? »), canaliser les bavards.
- **Recentrer** quand la discussion dérive : « C'est un sujet important ; je le note pour une prochaine réunion. Revenons au planning. »
- **Reformuler** régulièrement les points d'accord.
- **Gérer le temps** de chaque point.
- **Conclure chaque point** par une décision ou une action claire.

## Les rôles

Dans une réunion importante, on peut répartir les rôles : un **animateur** (Mehdi), un **gardien du temps**, un **secrétaire** qui note les décisions. Cela permet à l'animateur de se concentrer sur les échanges.

## Après la réunion

Envoyer dans les 24 heures un **compte rendu** court :

| Action | Responsable | Échéance |
|---|---|---|
| Afficher le planning de nuit | Mehdi | Vendredi |
| Vérifier le stock de courroies | Julien | Jeudi |
| Proposer deux volontaires supplémentaires | Équipe | Lundi |

Les actions avec un responsable et une date sont la meilleure mesure de l'utilité d'une réunion. À la réunion suivante, on commence par faire le point sur ces actions.

## Les réunions courtes debout

Pour un point quotidien (briefing), une réunion **debout** de dix à quinze minutes, toujours à la même heure, devant le tableau de l'équipe, est très efficace : on partage les priorités et les problèmes, et on traite les sujets longs à part.

## À retenir

- Avant : vérifier l'utilité, fixer l'objectif, inviter les bonnes personnes, envoyer un ordre du jour.
- Pendant : commencer à l'heure, distribuer la parole, recentrer, conclure chaque point par une décision.
- Répartir les rôles d'animateur, gardien du temps et secrétaire.
- Après : un compte rendu avec actions, responsables et échéances, suivi à la réunion suivante.

## Exercices

### Exercice 1 — Recentrer une réunion

Pendant le point « Planning de nuit », la discussion dérive depuis cinq minutes sur le choix du nouveau fournisseur de pièces. Que dit Mehdi ?

```solution-text
« Le choix du fournisseur est un vrai sujet, et je vois que plusieurs d'entre vous ont des avis. Je le note
pour notre réunion de jeudi, avec un temps dédié. Il nous reste dix minutes pour le planning de nuit :
pouvons-nous décider qui fait les nuits de la première semaine de mars ? » Il note le sujet dans le compte
rendu et le met à l'ordre du jour de la réunion suivante.
```
"""

M5_L1 = r"""
## Prendre la parole à distance

La visioconférence est devenue un mode de réunion courant. Elle demande des adaptations : le public voit l'orateur en petit, est souvent distrait par d'autres fenêtres, et les signaux non verbaux passent moins bien.

## Préparer son environnement

- **Connexion** : tester la connexion et privilégier une connexion filaire si possible.
- **Caméra** : à hauteur des yeux (surélever l'ordinateur portable), visage bien cadré, à environ un bras de distance.
- **Lumière** : face à une fenêtre ou à une lampe, jamais à contre-jour.
- **Son** : un casque ou des écouteurs avec micro améliorent nettement la qualité ; couper les notifications.
- **Fond** : neutre et rangé, ou un fond flou si nécessaire.
- **Tenue** : la même que pour une réunion en présentiel.

## Captiver à travers l'écran

- **Regarder la caméra** quand on parle : c'est l'équivalent du regard dans les yeux. Placer ses notes près de la caméra aide.
- Garder une voix **énergique** et **variée** : l'écran aplatit l'énergie.
- Faire des **phrases courtes** et marquer des pauses : le décalage de transmission peut couper la parole.
- **Interagir souvent** : interpeller les participants par leur prénom, utiliser la discussion écrite, un sondage, les réactions.
- Demander aux participants d'**allumer leur caméra** quand c'est possible et pertinent, sans l'imposer brutalement.

## Partager un support

- Partager uniquement la **fenêtre** utile, pas tout l'écran (pour éviter d'afficher des emails ou des notifications).
- Fermer les applications inutiles.
- Vérifier régulièrement que le partage fonctionne : « Vous voyez bien la diapositive du planning ? »
- Arrêter le partage pendant les échanges pour revenir aux visages.

## Gérer les incidents

Coupure de connexion, son qui grésille, participant qui oublie de couper son micro : on garde son calme, on prévoit un **plan B** (numéro de téléphone pour rejoindre en audio, support envoyé à l'avance en PDF) et on désigne quelqu'un pour suivre la discussion écrite.

## La réunion hybride

Une partie des participants est en salle, une autre à distance. Le risque : oublier les participants à distance. Mehdi leur donne la parole en premier à chaque point, s'assure qu'ils entendent bien ceux de la salle et utilise un tableau numérique visible par tous plutôt qu'un tableau blanc que seule la salle voit.

## À retenir

- Préparer connexion, caméra à hauteur des yeux, lumière de face, son et fond.
- Regarder la caméra, voix énergique, phrases courtes, interactions fréquentes.
- Partager uniquement la fenêtre utile et revenir aux visages pendant les échanges.
- Prévoir un plan B ; en hybride, donner la priorité aux participants à distance.

## Exercices

### Exercice 1 — Checklist de visioconférence

Mehdi présente demain en visio le bilan sécurité au directeur régional. Rédigez sa checklist de préparation en six points.

```solution-text
1. Tester la connexion, la caméra et le micro avec l'outil de visio la veille.
2. Placer la caméra à hauteur des yeux, s'installer face à la lumière, fond neutre.
3. Utiliser un casque avec micro et couper toutes les notifications.
4. Préparer le partage de la seule fenêtre du diaporama et fermer les applications inutiles.
5. Envoyer le support en PDF à l'avance (plan B) et noter un numéro pour rejoindre par téléphone.
6. Placer ses notes près de la caméra pour garder le regard vers l'objectif.
```
"""

M5_L2 = r"""
## Les prises de parole particulières

Au-delà des présentations et des réunions, Mehdi rencontre d'autres situations de prise de parole.

## Le pitch : se présenter en une minute

Le **pitch** est une présentation très courte (30 secondes à deux minutes) : se présenter lors d'un événement, présenter un projet à un décideur croisé dans un couloir (on parle de « pitch d'ascenseur »), ou se présenter en entretien.

```text
Structure en quatre temps :
1. Qui je suis : « Je suis Mehdi, chef d'équipe maintenance à l'entrepôt de Lyon. »
2. Le problème : « Nos arrêts de production pour maintenance coûtent 22 heures par mois. »
3. La solution : « Nous proposons de faire la maintenance préventive la nuit. »
4. L'appel à l'action : « Pourrais-je vous présenter le projet dix minutes la semaine prochaine ? »
```

Un pitch se répète jusqu'à pouvoir le dire naturellement, sans paraître récité.

## L'improvisation

On demande parfois de parler sans préparation : « Mehdi, tu peux nous dire où en est la ligne 2 ? ». Une structure simple aide à improviser :

- **Passé, présent, futur** : ce qui s'est passé, où on en est, ce qui va se passer.
- **Point, raison, exemple, point** : donner son avis, l'expliquer, l'illustrer, le rappeler.

Prendre deux secondes pour respirer et choisir sa structure avant de parler.

## L'entretien d'embauche ou d'évaluation

Les mêmes principes s'appliquent : préparer les questions probables, structurer ses réponses avec des exemples concrets (la méthode **STAR** : situation, tâche, action, résultat), soigner sa posture et son regard, et préparer ses propres questions.

## Le discours d'occasion

Accueillir un nouveau collègue, souhaiter une bonne retraite, féliciter l'équipe : un discours court (une à trois minutes), personnel et sincère, avec une anecdote et un message chaleureux, vaut mieux qu'un long discours convenu. On évite l'humour aux dépens de la personne.

## Annoncer une mauvaise nouvelle

Annoncer un changement difficile (suppression de la prime, réorganisation) demande une préparation particulière :

1. annoncer la nouvelle **clairement et rapidement**, sans détour excessif ;
2. **expliquer** les raisons, honnêtement ;
3. laisser de la place aux **réactions** et les écouter ;
4. présenter les **mesures d'accompagnement** et la suite ;
5. rester **disponible** pour des échanges individuels.

Le ton est sérieux et respectueux. On ne minimise pas l'impact pour les personnes.

## À retenir

- Le pitch se structure en quatre temps : qui je suis, problème, solution, appel à l'action.
- Pour improviser : passé, présent, futur, ou point, raison, exemple, point.
- En entretien, la méthode STAR structure les exemples.
- Discours d'occasion court et sincère ; mauvaise nouvelle annoncée clairement, expliquée, avec écoute et accompagnement.

## Exercices

### Exercice 1 — Improviser

En pleine réunion, le directeur demande à Mehdi : « Où en est le remplacement de la machine d'emballage ? » Rédigez une réponse improvisée d'une trentaine de secondes avec la structure passé, présent, futur.

```solution-text
« Le mois dernier, nous avons validé le choix de la nouvelle machine avec le fournisseur. Aujourd'hui,
la livraison est confirmée pour le 12 avril et l'équipe a suivi la formation théorique. Ensuite, nous
prévoyons l'installation un week-end pour ne pas arrêter la production, puis deux semaines de rodage
avec le technicien du fournisseur. »
```
"""

M5_L3 = r"""
## Le mini-projet

Vous allez préparer, répéter et évaluer **une présentation de cinq minutes** sur un sujet professionnel de votre choix : présenter un projet, un bilan, une proposition d'amélioration, ou le projet de maintenance de nuit de Mehdi. Comptez environ deux heures.

## Étape 1 : préparation du message

- Public, objectif et message principal en une phrase.
- Trois idées maximum, avec pour chacune un exemple ou un chiffre.
- Les questions probables et vos réponses courtes.

## Étape 2 : structure

Rédigez :

- une **introduction** mot pour mot (accroche, enjeu, plan) ;
- les **transitions** entre les parties ;
- une **conclusion** mot pour mot (résumé, message, appel à l'action).

Pour le développement, n'écrivez que des **mots-clés** sur une fiche : vous parlerez, sans lire.

## Étape 3 : support

Préparez trois à cinq diapositives (titres-messages, peu de texte) ou un objet, un schéma, ou aucun support si c'est plus adapté.

## Étape 4 : répétitions

- Répétez trois fois à voix haute, debout, chronomètre en main.
- Filmez la troisième répétition.
- Pratiquez votre routine anti-trac avant la répétition filmée.

## Étape 5 : auto-évaluation

En regardant la vidéo, évaluez-vous de 1 à 4 sur dix critères :

```text
1. Message principal clair         6. Regard vers le public (caméra)
2. Accroche efficace               7. Gestes ouverts, posture ancrée
3. Structure annoncée et suivie    8. Peu de tics de langage
4. Exemples concrets               9. Temps respecté (5 minutes)
5. Voix : volume, débit, pauses    10. Conclusion avec appel à l'action
```

Choisissez **un** point d'amélioration prioritaire et refaites une répétition en vous concentrant uniquement sur ce point.

## À retenir

- Une présentation réussie se prépare : message, structure, support, réponses aux questions.
- Introduction et conclusion s'écrivent mot pour mot ; le développement se parle à partir de mots-clés.
- Répéter, se filmer, s'évaluer et travailler un point à la fois.

## Corrigé indicatif

```solution-text
Une présentation réussie contient : un message principal compréhensible en une phrase ; une accroche
concrète (chiffre, anecdote, question) ; un plan annoncé en trois parties maximum avec des transitions ;
au moins un exemple précis par idée ; une conclusion qui résume et appelle à une action précise ;
le temps respecté. À la vidéo, les progrès les plus rapides viennent en général du débit (ralentir),
des pauses à la place des « euh » et du regard vers le public plutôt que vers l'écran.
```

Bravo : vous disposez maintenant d'une méthode complète pour prendre la parole avec aisance.
"""

QUIZ_M1 = [
    ("single", "Par quoi commence la préparation d'une prise de parole ?", None,
     ["Le choix des diapositives", "L'analyse du public et de l'objectif", "La police de caractères", "Les blagues"], [1],
     "On part de qui écoute et de ce qu'il doit retenir avant de choisir quoi dire."),
    ("single", "En combien de phrases doit tenir le message principal ?", None,
     ["Une", "Cinq", "Dix", "Autant que nécessaire"], [0],
     "Si l'orateur ne peut pas le résumer en une phrase, le public ne le pourra pas non plus."),
    ("single", "Combien d'idées un public retient-il généralement ?", None,
     ["Une vingtaine", "Environ trois", "Aucune", "Toutes"], [1],
     "On garde trois idées et on réserve le reste pour les questions."),
    ("multiple", "Quelles sont les fonctions de l'introduction ?", None,
     ["Capter l'attention", "Annoncer l'enjeu", "Annoncer le plan", "Lire toutes les annexes"], [0, 1, 2],
     "L'introduction accroche, explique pourquoi écouter et annonce le déroulé."),
    ("single", "Comment ne faut-il pas conclure ?", None,
     ["Par un résumé", "Par un appel à l'action", "Par « voilà, c'est tout »", "Par le message principal"], [2],
     "La conclusion résume, rappelle le message et appelle à une action précise."),
    ("single", "Quel plan convient pour proposer un changement ?", None,
     ["Problème, causes, solution", "Alphabétique", "Aléatoire", "Chronologie de sa carrière"], [0],
     "Ce plan mène logiquement du constat à la proposition."),
    ("single", "Quels moments d'une présentation le public retient-il le mieux ?", None,
     ["Le milieu", "Le début et la fin", "Les annexes", "Les transitions"], [1],
     "Introduction et conclusion méritent donc le plus de soin."),
    ("single", "Comment rendre un chiffre parlant ?", None,
     ["Donner trois décimales", "L'arrondir et le comparer à une réalité concrète", "Le répéter dix fois", "Le cacher"], [1],
     "« Près d'un tiers » ou « presque trois jours de production » marquent davantage."),
    ("single", "Quelle est la structure d'une histoire courte ?", None,
     ["Situation, problème, action, résultat", "Titre, sommaire, annexe", "Question, réponse, question", "Début, fin"], [0],
     "Ce schéma simple rend l'histoire mémorable et utile au message."),
    ("true_false", "Inventer une anecdote est acceptable si elle illustre bien le propos.", None,
     ["Vrai", "Faux"], [1],
     "Faux : une anecdote ou un chiffre inventés ruinent la crédibilité s'ils sont découverts."),
]

QUIZ_M2 = [
    ("single", "Qu'est-ce que le trac ?", None,
     ["Une maladie grave", "Une réaction physiologique normale face à un défi", "Un manque de compétence", "Un défaut rare"], [1],
     "Le corps libère de l'adrénaline ; même les orateurs expérimentés le ressentent."),
    ("single", "Quel est le premier antidote au trac ?", None,
     ["L'improvisation totale", "La préparation", "Éviter de parler", "Boire un café"], [1],
     "Connaître son sujet, son plan, son introduction et sa conclusion réduit fortement la peur."),
    ("single", "Que faut-il apprendre par cœur ?", None,
     ["Toute la présentation", "L'introduction", "Les annexes", "Rien"], [1],
     "Les premières phrases sont les plus stressantes ; une fois lancé, le trac diminue."),
    ("single", "Comment se pratique la respiration en carré ?", None,
     ["Inspirer, bloquer, expirer, bloquer sur 4 temps chacun", "Respirer très vite", "Retenir son souffle une minute", "Souffler dans un sac"], [0],
     "Ces cycles lents apaisent le rythme cardiaque."),
    ("multiple", "Comment échauffer sa voix ?", None,
     ["Bâiller", "Faire vibrer les lèvres", "Articuler des virelangues", "Boire de l'eau glacée"], [0, 1, 2],
     "On préfère l'eau à température ambiante ; bâillements, vibrations et articulation préparent la voix."),
    ("single", "Un trou de mémoire survient. Que faire ?", None,
     ["S'excuser longuement", "Respirer, regarder ses notes, reformuler ou passer au point suivant", "Quitter la salle", "Improviser un autre sujet"], [1],
     "Le public ne connaît pas votre plan et remarque rarement l'oubli."),
    ("single", "Le stress tend à :", None,
     ["Ralentir le débit", "Accélérer le débit", "Supprimer la voix", "Améliorer l'articulation"], [1],
     "Il faut volontairement ralentir et marquer des pauses."),
    ("single", "Comment remplacer un tic de langage comme « euh » ?", None,
     ["Par un autre mot", "Par un silence", "En parlant plus vite", "En toussant"], [1],
     "Une pause paraît plus assurée qu'un « euh »."),
    ("single", "Comment construire l'assurance à l'oral ?", None,
     ["Attendre d'être prêt", "Multiplier les petites prises de parole", "Ne parler qu'en grand public", "Lire ses notes"], [1],
     "Chaque petite victoire renforce la confiance pour la suivante."),
    ("true_false", "Le public souhaite généralement que l'orateur réussisse.", None,
     ["Vrai", "Faux"], [0],
     "Vrai : personne n'aime assister à une présentation ratée ; ce constat aide à relativiser."),
]

QUIZ_M3 = [
    ("single", "D'où doit venir le volume de la voix ?", None,
     ["De la gorge", "De la respiration abdominale", "Des épaules", "Du nez"], [1],
     "Une respiration abdominale donne une voix posée et puissante sans forcer."),
    ("single", "Quand faut-il ralentir le débit ?", None,
     ["Sur les éléments secondaires", "Sur les idées, chiffres et noms importants", "Jamais", "En conclusion uniquement"], [1],
     "Ralentir sur l'essentiel aide le public à le retenir."),
    ("single", "À quoi sert une pause après une idée importante ?", None,
     ["À chercher ses notes", "À laisser l'idée s'installer", "À montrer qu'on a oublié", "À rien"], [1],
     "Le silence donne du poids à ce qui vient d'être dit."),
    ("single", "Pour paraître sûr de soi, l'intonation en fin d'affirmation doit :", None,
     ["Monter", "Descendre", "Rester plate", "Disparaître"], [1],
     "Une intonation qui monte en fin d'affirmation donne l'impression d'une question ou d'un doute."),
    ("multiple", "Quels gestes renforcent le message ?", None,
     ["Mains visibles", "Gestes ouverts, paumes visibles", "Compter ses arguments sur ses doigts", "Mains dans les poches"], [0, 1, 2],
     "Les mains dans les poches, les bras croisés ou un stylo manipulé sont des gestes parasites."),
    ("single", "Comment utiliser son regard face à un public ?", None,
     ["Fixer l'écran", "Balayer la salle et regarder une personne par idée", "Regarder le plafond", "Fixer une seule personne"], [1],
     "Le regard crée le lien avec tout le public, y compris les côtés et le fond."),
    ("single", "Quand les mots et le corps se contredisent, le public croit :", None,
     ["Les mots", "Le corps", "Les diapositives", "Personne"], [1],
     "La cohérence entre message, gestes et expression est essentielle."),
    ("single", "Toutes les combien de minutes environ faut-il relancer l'attention ?", None,
     ["Toutes les 30 secondes", "Toutes les 7 à 10 minutes", "Toutes les heures", "Jamais"], [1],
     "Changer de rythme ou de support relance l'attention qui baisse naturellement."),
    ("single", "Quel humour éviter ?", None,
     ["L'autodérision légère", "L'humour aux dépens d'une personne ou d'un groupe", "Une anecdote amusante liée au sujet", "Un sourire"], [1],
     "L'humour doit rester naturel, bienveillant et adapté au public."),
    ("single", "Le temps manque. Que faire ?", None,
     ["Accélérer fortement", "Sauter à la conclusion et à l'appel à l'action", "Dépasser largement", "S'arrêter sans conclure"], [1],
     "La conclusion est essentielle ; on raccourcit le développement plutôt que de la sacrifier."),
]

QUIZ_M4 = [
    ("single", "Comment préparer la séance de questions ?", None,
     ["En espérant qu'il n'y en ait pas", "En anticipant les questions de chaque participant", "En refusant les questions", "En apprenant des blagues"], [1],
     "Se mettre à la place de chaque participant permet de préparer des réponses courtes et précises."),
    ("multiple", "Quelles sont les étapes pour répondre à une question ?", None,
     ["Écouter jusqu'au bout", "Reformuler si nécessaire", "Répondre brièvement puis vérifier", "Interrompre dès qu'on a compris"], [0, 1, 2],
     "Écouter, reformuler, répondre brièvement, vérifier."),
    ("single", "Que faire quand on ne connaît pas la réponse ?", None,
     ["Inventer", "Dire qu'on vérifie et revenir vers la personne", "Changer de sujet", "Ignorer la question"], [1],
     "Et tenir sa promesse dans le délai annoncé : la crédibilité en sort renforcée."),
    ("single", "Par quoi terminer la présentation ?", None,
     ["Par la dernière question", "Par la conclusion et l'appel à l'action", "Par un silence", "Par les annexes"], [1],
     "On garde la main sur la fin en revenant à son message."),
    ("single", "Face à une question agressive, on répond :", None,
     ["Sur le même ton", "Au contenu, pas au ton", "Par une contre-attaque", "En quittant la salle"], [1],
     "Accueillir l'émotion, reformuler en question neutre et répondre sur le fond."),
    ("single", "Comment traiter une question hors sujet ?", None,
     ["Y répondre longuement", "Reconnaître le sujet, recadrer et proposer une suite", "Se moquer de la question", "L'ignorer"], [1],
     "On note le sujet et on propose de le traiter ailleurs."),
    ("single", "Une objection est :", None,
     ["Une attaque personnelle", "Un doute légitime qui mérite une réponse", "Une perte de temps", "Une insulte"], [1],
     "On reconnaît ce qui est juste dans l'objection, puis on apporte les éléments de réponse."),
    ("single", "Quelle action vient avant la réunion ?", None,
     ["Rédiger le compte rendu", "Envoyer un ordre du jour avec les durées", "Distribuer les actions", "Faire le bilan"], [1],
     "L'ordre du jour permet aux participants de se préparer."),
    ("single", "Comment conclure chaque point de réunion ?", None,
     ["Par une décision ou une action claire", "Par un vote obligatoire", "Sans conclusion", "Par une pause café"], [0],
     "Les décisions et actions sont la mesure de l'utilité d'une réunion."),
    ("single", "Que contient un bon compte rendu ?", None,
     ["Toutes les paroles prononcées", "Les actions avec responsable et échéance", "Uniquement la liste des présents", "Des opinions personnelles"], [1],
     "Un compte rendu court centré sur les décisions et actions, envoyé sous 24 heures."),
]

QUIZ_M5 = [
    ("single", "Où placer la caméra en visioconférence ?", None,
     ["Sous le menton", "À hauteur des yeux", "Au plafond", "Derrière soi"], [1],
     "Une caméra à hauteur des yeux donne un cadrage naturel et un regard direct."),
    ("single", "Où regarder quand on parle en visio ?", None,
     ["Son propre visage à l'écran", "La caméra", "Le clavier", "Une autre fenêtre"], [1],
     "Regarder la caméra équivaut à regarder les participants dans les yeux."),
    ("single", "Que partager pendant une présentation à distance ?", None,
     ["Tout l'écran avec les emails", "Uniquement la fenêtre utile", "Rien", "Son bureau personnel"], [1],
     "Partager une fenêtre évite d'afficher des notifications ou des informations confidentielles."),
    ("multiple", "Que prévoir comme plan B en visio ?", None,
     ["Un numéro pour rejoindre par téléphone", "Le support envoyé en PDF à l'avance", "Une personne qui suit la discussion écrite", "Aucun"], [0, 1, 2],
     "Un incident technique se gère calmement si un plan B est prêt."),
    ("single", "En réunion hybride, à qui donner la parole en premier ?", None,
     ["À la salle", "Aux participants à distance", "Au plus ancien", "À personne"], [1],
     "Les participants à distance risquent d'être oubliés ; on les sollicite en priorité."),
    ("single", "Quelle est la structure d'un pitch ?", None,
     ["Qui je suis, problème, solution, appel à l'action", "Historique complet de l'entreprise", "Liste de compétences", "Question, silence"], [0],
     "En moins de deux minutes, on va droit à l'essentiel et on demande une suite."),
    ("single", "Quelle structure aide à improviser ?", None,
     ["Passé, présent, futur", "Introduction de dix minutes", "Liste aléatoire", "Lecture des notes"], [0],
     "Une structure simple choisie en deux secondes organise une réponse improvisée."),
    ("single", "Que signifie STAR en entretien ?", None,
     ["Situation, tâche, action, résultat", "Style, ton, accent, rythme", "Salaire, temps, avantages, retraite", "Sourire, tenue, attitude, regard"], [0],
     "La méthode STAR structure des exemples concrets et convaincants."),
    ("single", "Comment annoncer une mauvaise nouvelle ?", None,
     ["Par un long détour", "Clairement, avec les raisons, l'écoute des réactions et l'accompagnement", "En minimisant l'impact", "Par email sans explication"], [1],
     "La clarté, l'honnêteté et l'écoute respectent les personnes concernées."),
    ("single", "Après l'auto-évaluation filmée, que faire ?", None,
     ["Tout changer d'un coup", "Choisir un point prioritaire et le travailler", "Arrêter les répétitions", "Ne rien changer"], [1],
     "Travailler un point à la fois permet des progrès rapides et durables."),
]

MODULES = [
    {"position": 1, "title": "Construire son message", "status": "published",
     "description": "Public, objectif, structure et illustrations.",
     "lessons": [
         ("public-objectif", "Partir du public", "Objectif, message principal, choix des idées.", M1_L1, 15),
         ("structure", "Structurer son intervention", "Introduction, développement, conclusion.", M1_L2, 15),
         ("illustrer", "Illustrer pour convaincre", "Exemples, chiffres, histoires.", M1_L3, 15),
     ], "quiz": ("Quiz — Construire son message", QUIZ_M1)},
    {"position": 2, "title": "Gérer le trac", "status": "published",
     "description": "Comprendre le trac, techniques corporelles et confiance.",
     "lessons": [
         ("comprendre-trac", "Comprendre et préparer", "Peurs, préparation, visualisation.", M2_L1, 15),
         ("techniques-corps", "Respiration et détente", "Respirer, se détendre, rebondir.", M2_L2, 15),
         ("confiance", "Construire sa confiance", "Pratique, discours intérieur, retours.", M2_L3, 15),
     ], "quiz": ("Quiz — Gérer le trac", QUIZ_M2)},
    {"position": 3, "title": "Voix, corps et attention", "status": "published",
     "description": "Voix, langage du corps et maintien de l'attention.",
     "lessons": [
         ("voix", "La voix", "Volume, débit, articulation, pauses.", M3_L1, 15),
         ("corps", "Le langage du corps", "Posture, gestes, regard.", M3_L2, 15),
         ("attention", "Capter l'attention", "Accroches, interaction, temps.", M3_L3, 15),
     ], "quiz": ("Quiz — Voix, corps et attention", QUIZ_M3)},
    {"position": 4, "title": "Questions et réunions", "status": "published",
     "description": "Répondre aux questions, aux objections et animer des réunions.",
     "lessons": [
         ("questions", "Répondre aux questions", "Anticiper, méthode, savoir dire je ne sais pas.", M4_L1, 15),
         ("questions-difficiles", "Les questions difficiles", "Agressivité, hors sujet, objections.", M4_L2, 15),
         ("animer-reunion", "Animer une réunion", "Avant, pendant, après.", M4_L3, 15),
     ], "quiz": ("Quiz — Questions et réunions", QUIZ_M4)},
    {"position": 5, "title": "Situations particulières", "status": "published",
     "description": "Visioconférence, pitch, improvisation et mini-projet.",
     "lessons": [
         ("visio", "Parler à distance", "Visioconférence et réunions hybrides.", M5_L1, 15),
         ("situations", "Pitch, improvisation et annonces", "Se présenter, improviser, annoncer.", M5_L2, 15),
         ("mini-projet", "Mini-projet : votre présentation", "Préparer, répéter, s'évaluer.", M5_L3, 30),
     ], "quiz": ("Quiz — Situations particulières", QUIZ_M5)},
]
