"""Contenu de la formation « Tableau » (SMK Academy).

Source de vérité du contenu pédagogique. `scripts/build_seed.py --content tableau` le transforme
en migration SQL idempotente (ou en JSON avec --json).

Toute la formation s'appuie sur le même jeu de données : les 22 lignes de commande de Nova Bureau,
distributeur fictif de matériel de bureau (2025-2026), données en entier dans la leçon 1, complétées
par les petites tables Objectifs et Retours (leçon 3).

Tableau n'est pas exécutable ici : les manipulations d'interface sont décrites pas à pas et les
formules Tableau (```text) ont été relues, pas exécutées. Chaque résultat chiffré a été recalculé
avec pandas : blocs ```python suivis de leur sortie ```text réelle (vérifiés par
scripts/check_code_blocks.py) et harnais séparé pour les chiffres cités en prose (voir
content/reports/tableau.md).

Markdown : blocs ```text pour les formules et les résultats, ```python pour les vérifications
facultatives avec pandas, ```solution-text pour les corrections (affichées repliées).
"""

import importlib.util as _ilu
from pathlib import Path as _Path

_spec = _ilu.spec_from_file_location("tableau_m3_m5", _Path(__file__).with_name("tableau_m3_m5.py"))
_m35 = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_m35)

COURSE = {
    "slug": "tableau",
    "title": "Tableau",
    "subtitle": "Explorer et visualiser des données.",
    "description": (
        "Apprenez à analyser des données avec Tableau, de la connexion à une source jusqu'au tableau de bord "
        "interactif publié. Un seul jeu de données, les ventes d'un distributeur fictif de matériel de bureau, "
        "vous accompagne tout au long de la formation : relations et jointures, filtres, champs calculés, "
        "calculs de table, expressions LOD, paramètres, cartes et tableaux de bord. Chaque leçon propose des "
        "exercices corrigés et chaque module se termine par un quiz noté sur 20."
    ),
    "category": "Business Intelligence",
    "category_slug": "business-intelligence",
    "topic": "Tableau",
    "cover_label": "Tb",
    "level": "intermediaire",
    "duration_minutes": 480,
    "objectives": [
        "Connecter des sources de données et les modéliser (relations, jointures, unions, extraits)",
        "Construire des visualisations justes avec les filtres, les champs calculés, les calculs de table et les expressions LOD",
        "Assembler un tableau de bord interactif, puis le publier et le partager",
    ],
    "prerequisites": [
        "Excel : savoir lire un tableau de données, écrire des formules simples et utiliser un tableau croisé dynamique",
        "Avoir accès à Tableau Desktop ou à l'application gratuite Tableau Public pour pratiquer",
    ],
    "status": "published",
    "is_premium": False,
    "position": 52,
}

# ---------------------------------------------------------------------------
# Module 1 — Découvrir Tableau et se connecter aux données
# ---------------------------------------------------------------------------
M1_L1 = r"""
## Qu'est-ce que Tableau ?

Tableau est un logiciel d'**analyse visuelle** : vous faites glisser des champs (les colonnes de vos données) sur des zones de l'écran, et Tableau génère la requête, agrège les résultats et dessine aussitôt un graphique. Vous explorez par essais successifs, sans écrire de code, puis assemblez les meilleures vues en **tableaux de bord** interactifs.

L'éditeur, Tableau Software, appartient au groupe Salesforce depuis 2019.

> Cette formation utilise **Tableau en français** ; l'équivalent anglais est indiqué entre parenthèses quand il aide à suivre un tutoriel en anglais. L'interface évolue d'une version à l'autre : si un libellé diffère légèrement chez vous, cherchez le terme le plus proche. Chaque manipulation est décrite pas à pas, sans capture.

## La gamme Tableau

Tableau n'est pas un seul logiciel mais une famille de produits qui se complètent.

| Produit | Rôle | Où il s'exécute |
|---|---|---|
| **Tableau Desktop** | créer des classeurs : connexions, feuilles, tableaux de bord | application installée (Windows, macOS) |
| **Tableau Public** | version gratuite pour créer et publier des visualisations **publiques** | application installée + site Tableau Public |
| **Tableau Cloud** | partager, actualiser et consulter les contenus publiés, dans le navigateur | service hébergé par l'éditeur (anciennement *Tableau Online*) |
| **Tableau Server** | même rôle que Tableau Cloud, mais installé sur vos propres serveurs | infrastructure de votre organisation |
| **Tableau Prep Builder** | préparer et nettoyer les données avec des *flux* visuels | application installée |

Quelques précisions importantes :

- **Tableau Public** enregistre vos classeurs sur un site **visible par tout le monde**, données comprises : parfait pour apprendre ou pour un portfolio, jamais pour des données confidentielles. Il accepte moins de types de sources que Tableau Desktop.
- **Tableau Cloud** et **Tableau Server** permettent aussi de modifier une vue dans le navigateur, de planifier l'actualisation des données et de gérer les droits ; une application mobile permet de consulter les contenus publiés.

> Les noms des éditions, les licences et les fonctionnalités incluses changent régulièrement : consultez le site de l'éditeur avant tout achat. Cette formation ne donne aucun prix.

**Si vous connaissez Power BI** : Tableau Desktop joue le rôle de Power BI Desktop, Tableau Cloud celui du service Power BI, Tableau Prep celui de Power Query (en outil séparé). Les différences de logique seront signalées au passage.

## Les fichiers de Tableau

| Extension | Contenu |
|---|---|
| `.twb` | **classeur** (*workbook*) : feuilles, tableaux de bord, calculs… mais **pas** les données |
| `.twbx` | **classeur empaqueté** (*packaged workbook*) : le classeur **plus** une copie des données locales (extraits, fichiers) |
| `.hyper` | **extrait** de données, au format du moteur Hyper de Tableau |
| `.tds` / `.tdsx` | source de données enregistrée seule (simple ou empaquetée) |

Pour envoyer un classeur à un collègue qui n'a pas accès à vos fichiers, utilisez donc un `.twbx`.

## Le tour de l'interface

**1. La page de démarrage.** À gauche, le volet **Se connecter** (*Connect*) liste les types de sources : **À un fichier** (Microsoft Excel, Fichier texte, JSON…) et **À un serveur** (bases de données, services en ligne). Au centre, les classeurs récents.

**2. La page Source de données.** Après la connexion, vous arrivez sur l'onglet **Source de données** (en bas à gauche). Vous y choisissez les tables, les reliez entre elles et contrôlez un aperçu des lignes (leçons 2 et 3).

**3. L'espace de travail d'une feuille.** Cliquez sur l'onglet **Feuille 1**. Vous voyez :

- à gauche, le volet **Données** : la liste des champs de la source, avec une icône de type (`Abc` pour du texte, `#` pour un nombre, un calendrier pour une date, un globe pour un champ géographique). Juste à côté, l'onglet **Analyse** propose des lignes de référence, des moyennes, des prévisions ;
- en haut, les **étagères** **Colonnes** et **Lignes** (*Columns*, *Rows*) ;
- à gauche de la vue, les **fiches** **Pages**, **Filtres** et **Repères** (*Marks*) ;
- au centre, la **vue** (le graphique) ;
- en haut à droite, le bouton **Montre-moi** (*Show Me*), qui suggère des types de graphiques adaptés aux champs sélectionnés ;
- en bas, les onglets : source de données, feuilles, et trois petites icônes pour créer une **nouvelle feuille de calcul**, un **nouveau tableau de bord** et une **nouvelle histoire**.

Dans la barre d'outils, repérez **Annuler**, **Permuter les lignes et les colonnes** et les boutons de **tri**.

## Feuille, tableau de bord, histoire

- Une **feuille de calcul** (*worksheet*) contient **une** visualisation.
- Un **tableau de bord** (*dashboard*) assemble plusieurs feuilles sur une même page, avec des filtres et des interactions (module 5).
- Une **histoire** (*story*) enchaîne des feuilles ou des tableaux de bord comme des diapositives commentées (module 5).

## Les données de la formation

Nova Bureau, distributeur **fictif** de matériel de bureau, vous confie son fichier de commandes 2025-2026. Chaque ligne est une **ligne de commande** : une commande peut contenir plusieurs produits (C04 et C12 en ont deux). Les montants sont en euros.

| Commande | Date | Client | Segment | Ville | Région | Catégorie | Produit | Quantité | Remise | Ventes | Profit |
|---|---|---|---|---|---|---|---|---|---|---|---|
| C01 | 2025-01-14 | Agence Horizon | Entreprise | Lille | Nord | Mobilier | Chaise ergonomique | 4 | 0 | 720 | 144 |
| C02 | 2025-02-03 | Studio Pixel | Entreprise | Marseille | Sud | Technologie | Écran 27 pouces | 2 | 0 | 500 | 100 |
| C03 | 2025-03-21 | Collège des Tilleuls | Collectivité | Strasbourg | Est | Fournitures | Ramette de papier | 50 | 0 | 300 | 90 |
| C04 | 2025-04-08 | Cabinet Arpège | Entreprise | Nantes | Ouest | Mobilier | Bureau assis-debout | 2 | 0 | 900 | 135 |
| C04 | 2025-04-08 | Cabinet Arpège | Entreprise | Nantes | Ouest | Mobilier | Chaise ergonomique | 2 | 0 | 360 | 72 |
| C05 | 2025-05-19 | Mairie de Valbreuil | Collectivité | Toulouse | Sud | Mobilier | Chaise ergonomique | 6 | 0.2 | 864 | -54 |
| C06 | 2025-06-11 | Claire Martin | Particulier | Rennes | Ouest | Technologie | Casque audio | 1 | 0 | 80 | 20 |
| C07 | 2025-07-02 | Agence Horizon | Entreprise | Lille | Nord | Fournitures | Classeurs | 25 | 0 | 100 | 35 |
| C08 | 2025-09-15 | Studio Pixel | Entreprise | Marseille | Sud | Mobilier | Bureau assis-debout | 1 | 0.1 | 405 | 18 |
| C09 | 2025-10-06 | Collège des Tilleuls | Collectivité | Strasbourg | Est | Technologie | Écran 27 pouces | 4 | 0.1 | 900 | 90 |
| C10 | 2025-11-24 | Cabinet Arpège | Entreprise | Nantes | Ouest | Fournitures | Ramette de papier | 30 | 0 | 180 | 54 |
| C11 | 2025-12-09 | Mairie de Valbreuil | Collectivité | Toulouse | Sud | Mobilier | Bureau assis-debout | 3 | 0.2 | 1080 | -81 |
| C12 | 2026-01-12 | Agence Horizon | Entreprise | Lille | Nord | Technologie | Écran 27 pouces | 3 | 0 | 750 | 150 |
| C12 | 2026-01-12 | Agence Horizon | Entreprise | Lille | Nord | Technologie | Casque audio | 3 | 0 | 240 | 60 |
| C13 | 2026-02-17 | Claire Martin | Particulier | Rennes | Ouest | Mobilier | Chaise ergonomique | 1 | 0 | 180 | 36 |
| C14 | 2026-03-04 | Studio Pixel | Entreprise | Marseille | Sud | Technologie | Casque audio | 5 | 0 | 400 | 100 |
| C15 | 2026-04-22 | Cabinet Arpège | Entreprise | Nantes | Ouest | Mobilier | Chaise ergonomique | 3 | 0 | 540 | 108 |
| C16 | 2026-05-13 | Collège des Tilleuls | Collectivité | Strasbourg | Est | Fournitures | Classeurs | 50 | 0 | 200 | 70 |
| C17 | 2026-06-30 | Mairie de Valbreuil | Collectivité | Toulouse | Sud | Technologie | Écran 27 pouces | 2 | 0.2 | 400 | -30 |
| C18 | 2026-07-08 | Agence Horizon | Entreprise | Lille | Nord | Mobilier | Bureau assis-debout | 2 | 0 | 900 | 135 |
| C19 | 2026-09-21 | Studio Pixel | Entreprise | Marseille | Sud | Fournitures | Ramette de papier | 45 | 0 | 270 | 81 |
| C20 | 2026-10-14 | Claire Martin | Particulier | Rennes | Ouest | Technologie | Écran 27 pouces | 1 | 0 | 250 | 50 |

Pour pratiquer, recopiez ce tableau dans la feuille **Commandes** d'un classeur Excel `NovaBureau.xlsx` (remise en décimal : 0,2 pour 20 %). Contrôle de saisie : **10 519 €** de ventes et **1 383 €** de profit au total.

> Chaque résultat chiffré de la formation a été recalculé indépendamment ; certaines leçons montrent ce recalcul en Python (bibliothèque pandas), à titre **facultatif** : inutile de connaître Python pour suivre.

## À retenir

- Tableau traduit vos glisser-déposer en requêtes et en graphiques : on explore par essais successifs.
- **Desktop** pour créer, **Public** pour publier gratuitement… et publiquement, **Cloud** (hébergé) ou **Server** (chez vous) pour partager, **Prep** pour préparer les données.
- `.twb` = classeur sans les données ; `.twbx` = classeur empaqueté avec ses données ; `.hyper` = extrait.
- L'espace de travail : volet Données, étagères Colonnes et Lignes, fiches Pages, Filtres et Repères, Montre-moi.
- Feuille = une vue ; tableau de bord = plusieurs vues ; histoire = une suite de vues commentées.

## Exercices

### Exercice 1 — Le bon produit

Pour chaque besoin, indiquez le produit Tableau le plus adapté : (a) un étudiant veut montrer ses visualisations de données ouvertes sur son CV ; (b) une entreprise veut que 200 collaborateurs consultent le même tableau de bord, actualisé chaque nuit, sans gérer de serveur ; (c) une analyste doit nettoyer et fusionner chaque semaine trois fichiers mal formés avant l'analyse.

```solution-text
(a) Tableau Public : gratuit, et la publication publique est justement souhaitée (données ouvertes).
(b) Tableau Cloud : service hébergé, avec planification des actualisations et gestion des droits.
    Tableau Server conviendrait aussi, mais il faut alors l'installer et l'administrer soi-même.
(c) Tableau Prep Builder : il enregistre les étapes de nettoyage dans un flux réutilisable.
```

### Exercice 2 — Lire les données

À partir du tableau de Nova Bureau : combien y a-t-il de lignes, de commandes et de clients différents ? Quelles commandes contiennent plusieurs produits ? Quelles lignes ont un profit négatif, et qu'ont-elles en commun ?

```solution-text
- 22 lignes, mais 20 commandes (C01 à C20) : C04 et C12 contiennent chacune deux produits.
- 6 clients : Agence Horizon, Studio Pixel, Collège des Tilleuls, Cabinet Arpège, Mairie de Valbreuil, Claire Martin.
- Profit négatif : C05 (-54), C11 (-81) et C17 (-30). Les trois concernent la Mairie de Valbreuil
  et une remise de 20 % (0.2). C'est une piste d'analyse que nous suivrons toute la formation.
```

### Exercice 3 — Partager un classeur

Vous envoyez `Analyse.twb` par courriel à un collègue ; il obtient un message d'erreur sur la source de données. Pourquoi, et que faire ?

```solution-text
Un .twb ne contient pas les données : il pointe vers NovaBureau.xlsx sur votre disque.
Envoyez plutôt un classeur empaqueté (.twbx, par exemple Fichier > Exporter le classeur empaqueté) :
il embarque une copie des données locales, que le destinataire pourra donc toutes voir.
```
"""

M1_L2 = r"""
## Les types de connexion

Tout commence dans le volet **Se connecter** de la page de démarrage (ou par **Données > Nouvelle source de données**). Les connecteurs se répartissent en deux familles.

**À un fichier** : Microsoft Excel, fichier texte (CSV, TXT), JSON, PDF (extraction de tableaux), fichiers spatiaux (cartes), fichiers statistiques, ainsi qu'un extrait Hyper existant.

**À un serveur** : bases de données relationnelles (Microsoft SQL Server, PostgreSQL, MySQL, Oracle…), entrepôts de données dans le cloud (Snowflake, Google BigQuery, Amazon Redshift…), applications (Salesforce, Google Sheets…) et **sources de données publiées** sur Tableau Cloud ou Tableau Server.

> La liste exacte des connecteurs dépend de votre produit (Tableau Public en propose beaucoup moins) et de votre version. Certains connecteurs demandent d'installer un **pilote** (*driver*) : Tableau affiche alors un lien vers la page de téléchargement.

## Pas à pas : connecter le classeur Excel

1. Sur la page de démarrage, dans **Se connecter > À un fichier**, cliquez sur **Microsoft Excel**.
2. Sélectionnez `NovaBureau.xlsx`. Tableau ouvre la page **Source de données**.
3. À gauche, sous **Feuilles**, la feuille **Commandes** est listée. Si elle n'apparaît pas déjà dans la zone centrale (le *canevas*), faites-la glisser sur la zone « Faites glisser les tables ici ».
4. En bas, la **grille d'aperçu** montre les premières lignes. Au-dessus de chaque colonne, une icône indique le **type** détecté : `#` pour Quantité, Remise, Ventes et Profit, un calendrier pour Date, `Abc` pour le reste.
5. Cliquez sur l'onglet **Feuille 1** pour commencer à analyser.

Dans la grille d'aperçu (ou plus tard dans le volet Données), un clic sur l'icône de type permet de **changer le type** : par exemple, transformer en **Date** une colonne de texte « 2025-01-14 » mal reconnue. Le menu de la colonne permet aussi de **renommer** un champ ou de le **masquer** (il ne sera plus proposé dans le volet Données, et un extrait ne le contiendra pas).

## Des données mal formées : l'interpréteur et le pivot

Les fichiers Excel réels contiennent souvent un titre, des lignes vides ou des cellules fusionnées au-dessus du tableau. Cochez alors **Utiliser l'interpréteur de données** (*Data Interpreter*) sous la liste des feuilles : Tableau tente de repérer le vrai tableau et indique ce qu'il a retenu. Vérifiez toujours le résultat dans l'aperçu.

Autre cas fréquent : des données **en largeur**, une colonne par période. Tableau préfère les données **en longueur** : une colonne pour la période, une colonne pour la valeur.

| Région | 2025 | 2026 |
|---|---|---|
| Nord | 820 | 1890 |
| Sud | 2849 | 1070 |

Sélectionnez les colonnes `2025` et `2026` dans la grille (clic, puis Maj + clic), puis, dans le menu de l'une d'elles, choisissez **Faire pivoter** (*Pivot*). Tableau les remplace par deux champs, que vous renommerez **Année** et **Ventes**. Le même pivot s'écrit ainsi avec pandas, pour visualiser le résultat :

```python
import pandas as pd

large = pd.DataFrame({"Région": ["Nord", "Sud"], "2025": [820, 2849], "2026": [1890, 1070]})
long = large.melt(id_vars="Région", var_name="Année", value_name="Ventes")
print(long)
```

```text
  Région Année  Ventes
0   Nord  2025     820
1    Sud  2025    2849
2   Nord  2026    1890
3    Sud  2026    1070
```

Quatre lignes au lieu de deux : c'est la forme qui permet de mettre Année sur un axe et de filtrer par année. Le menu d'une colonne propose aussi **Fractionner** (*Split*), qui découpe un texte comme « Lille - Nord » en deux champs.

## Se connecter à une base de données

Pour une base (par exemple PostgreSQL), Tableau demande en général : le **serveur** (nom ou adresse), le **port**, la **base de données**, le mode d'**authentification** (nom d'utilisateur et mot de passe, ou authentification intégrée de l'entreprise). Vous choisissez ensuite un schéma puis les tables à faire glisser sur le canevas.

L'option **SQL personnalisé** (*Custom SQL*) permet d'écrire votre propre requête comme source. Utilisez-la avec parcimonie : Tableau ne peut pas toujours l'optimiser, et une vue de base de données ou une table préparée est souvent préférable.

> Sécurité : demandez à l'administrateur un compte **en lecture seule**, limité aux tables utiles. Ne partagez jamais votre mot de passe dans un classeur envoyé par courriel ; lors d'une publication, Tableau vous demande explicitement si les identifiants doivent être incorporés ou redemandés à chaque utilisateur.

## Connexion en direct ou extrait ?

En haut à droite de la page Source de données, deux boutons : **En direct** (*Live*) et **Extrait** (*Extract*).

| | En direct | Extrait |
|---|---|---|
| Principe | chaque vue interroge la source au moment de l'affichage | Tableau copie les données dans un fichier `.hyper` |
| Fraîcheur | toujours à jour | à jour au moment de la dernière **actualisation** |
| Performance | dépend de la base et du réseau | généralement rapide, moteur optimisé pour l'analyse |
| Hors connexion | impossible | possible |
| Cas typique | base puissante, besoin de temps réel | fichiers, base lente ou distante, partage de `.twbx` |

Quand vous choisissez **Extrait**, le lien **Modifier** ouvre des options utiles :

- des **filtres d'extraction** pour ne garder qu'une partie des lignes (par exemple 2026 seulement) ;
- l'**agrégation** des données pour les dimensions visibles, qui réduit fortement le volume ;
- l'**actualisation incrémentielle**, qui n'ajoute que les nouvelles lignes, repérées par une colonne croissante (une date, un identifiant) ; une actualisation **complète** reconstruit tout l'extrait.

L'extrait est créé quand vous ouvrez une feuille, ou plus tard par **Données > [nom de la source] > Extrait > Actualiser**. Une fois publié sur Tableau Cloud ou Server, il peut être actualisé selon un **planning**.

> Un filtre d'extraction **retire** définitivement les lignes de l'extrait : aucune vue ne pourra les afficher, même en retirant ensuite tous les filtres. C'est le premier niveau de l'ordre des opérations (module 3).

## À retenir

- **À un fichier** (Excel, texte, JSON, PDF, spatial) ou **À un serveur** (bases, cloud, sources publiées).
- La page **Source de données** permet de vérifier les types, renommer, masquer, pivoter, fractionner.
- L'**interpréteur de données** nettoie les feuilles Excel avec titres et lignes vides ; vérifiez son travail.
- **En direct** = toujours à jour mais dépend de la source ; **extrait** (`.hyper`) = rapide et portable mais figé jusqu'à l'actualisation.
- Pour une base, utilisez un compte en lecture seule et ne diffusez jamais d'identifiants.

## Exercices

### Exercice 1 — En direct ou extrait ?

Pour chaque situation, choisissez une connexion en direct ou un extrait, et justifiez : (a) un fichier CSV de 30 000 lignes déposé chaque lundi ; (b) un entrepôt de données très performant dont les stocks changent toutes les minutes, suivis par l'équipe logistique ; (c) un classeur à présenter dans un train, sans réseau.

```solution-text
(a) Extrait : les données ne changent qu'une fois par semaine ; on actualise l'extrait le lundi
    (manuellement ou par planning après publication).
(b) En direct : le besoin est le temps réel et la base est capable de répondre vite.
(c) Extrait dans un classeur empaqueté (.twbx) : une connexion en direct exige l'accès à la source.
```

### Exercice 2 — Pivoter

Une feuille contient les colonnes `Produit`, `T1`, `T2`, `T3`, `T4` (ventes par trimestre) pour 6 produits. Combien de lignes et de colonnes obtiendrez-vous après avoir fait pivoter les quatre colonnes de trimestres ? Comment nommer les nouveaux champs ?

```solution-text
6 produits x 4 trimestres = 24 lignes, et 3 colonnes : Produit, plus les deux champs créés par le pivot,
à renommer par exemple « Trimestre » (qui contient T1…T4) et « Ventes » (qui contient les valeurs).
```

### Exercice 3 — Types de champs

Dans le fichier Nova Bureau, quel type Tableau attendez-vous pour Commande, Date, Remise et Ville ? Que faire si Date est reconnue comme texte (`Abc`) ?

```solution-text
Commande : texte (Abc) — c'est un identifiant, on ne l'additionne pas.
Date : date (icône calendrier).
Remise : nombre décimal (#).
Ville : texte, auquel on attribuera un rôle géographique (globe) pour les cartes (module 4).
Si Date est en Abc : cliquez sur l'icône de type de la colonne (dans l'aperçu ou le volet Données)
et choisissez Date ; vérifiez ensuite quelques valeurs pour éviter une inversion jour/mois.
```
"""

M1_L3 = r"""
## Plusieurs tables dans une même source

Nova Bureau vous fournit deux tables de plus, dans le même classeur Excel.

**Objectifs** : un objectif de ventes par région, pour l'ensemble 2025-2026.

| Région | Objectif |
|---|---|
| Est | 1600 |
| Nord | 2500 |
| Ouest | 2400 |
| Sud | 4000 |

**Retours** : les commandes retournées par les clients.

| Commande | Retournée |
|---|---|
| C08 | Oui |
| C17 | Oui |

Pour les combiner avec Commandes, Tableau propose trois mécanismes : les **relations**, les **jointures** et les **unions**. Les comprendre évite l'erreur la plus coûteuse en analyse : des chiffres gonflés par une duplication de lignes.

## Deux couches : logique et physique

Depuis plusieurs versions, la page Source de données comporte deux niveaux :

- la **couche logique** (ce que vous voyez d'abord sur le canevas) : des **tables logiques** reliées par des **relations**, représentées par une ligne souple entre les tables (on parle parfois de « nouilles », *noodles*) ;
- la **couche physique** : en **double-cliquant** sur une table logique, vous l'ouvrez et pouvez y construire des **jointures** et des **unions**. Le résultat forme une seule table logique.

## Les relations : la méthode par défaut

Faites glisser **Objectifs** à côté de **Commandes** sur le canevas. Tableau trace une relation et ouvre un panneau où vous choisissez les champs correspondants : **Région** = **Région**.

Une relation ne fusionne pas les tables à l'avance. À chaque vue, Tableau interroge seulement les tables nécessaires, **au niveau de détail de chacune**, puis assemble les résultats. Conséquence : dans une vue par Région, `SOMME(Objectif)` vaut bien 2 500 pour le Nord, même si le Nord compte 5 lignes de commande.

Le panneau de la relation propose des **Options de performances** (cardinalité « un » ou « plusieurs », intégrité référentielle). Laissez les valeurs par défaut tant que vous n'êtes pas sûr des données : de mauvaises options peuvent produire des résultats faux.

> **Si vous connaissez Power BI** : les relations de Tableau ressemblent aux relations du modèle de Power BI, mais sans sens de filtrage à paramétrer ; Tableau les résout vue par vue.

## Les jointures : fusionner ligne à ligne

Double-cliquez sur **Commandes** pour ouvrir la couche physique, puis faites glisser **Retours** à côté. Un diagramme de Venn apparaît ; cliquez dessus pour choisir le type de jointure et la clause (**Commande** = **Commande**).

| Jointure | Lignes conservées |
|---|---|
| **Intérieure** (*Inner*) | uniquement les commandes présentes dans les deux tables |
| **Gauche** (*Left*) | toutes les lignes de Commandes, avec Retournée vide si pas de retour |
| **Droite** (*Right*) | toutes les lignes de Retours |
| **Externe entière** (*Full Outer*) | toutes les lignes des deux tables |

Ici, la jointure **gauche** est la bonne : on garde les 22 lignes de commande, et le champ Retournée vaut « Oui » pour les lignes de C08 et C17, et reste vide (*null*) pour les autres. Une jointure **intérieure** ne garderait que 2 lignes : toutes les analyses de ventes deviendraient fausses.

## Le piège de la duplication

Que se passe-t-il si l'on **joint** Commandes et Objectifs sur Région, au lieu de les **relier** ? La jointure recopie l'objectif du Nord sur chacune des 5 lignes du Nord. `SOMME(Objectif)` additionne alors 5 fois 2 500.

```python
import pandas as pd

# Région de chacune des 22 lignes de commande, dans l'ordre du fichier
regions = ["Nord", "Sud", "Est", "Ouest", "Ouest", "Sud", "Ouest", "Nord", "Sud", "Est", "Ouest",
           "Sud", "Nord", "Nord", "Ouest", "Sud", "Ouest", "Est", "Sud", "Nord", "Sud", "Ouest"]
commandes = pd.DataFrame({"Région": regions})
objectifs = pd.DataFrame({"Région": ["Est", "Nord", "Ouest", "Sud"],
                          "Objectif": [1600, 2500, 2400, 4000]})

jointure = commandes.merge(objectifs, on="Région", how="inner")
print(jointure.groupby("Région")["Objectif"].agg(["count", "sum"]))
print("Total après jointure :", jointure["Objectif"].sum())
print("Total réel :", objectifs["Objectif"].sum())
```

```text
        count    sum
Région
Est         3   4800
Nord        5  12500
Ouest       7  16800
Sud         7  28000
Total après jointure : 62100
Total réel : 10500
```

Avec une jointure, l'objectif total semble être de 62 100 € au lieu de 10 500 €. Avec une **relation**, Tableau affiche les bonnes valeurs. Règle pratique : **joignez** seulement des tables au même niveau de détail (ou pour enrichir chaque ligne d'un attribut, comme Retournée) ; **reliez** les tables de granularités différentes.

## Les unions : empiler des tables

Nova Bureau archive parfois ses commandes en deux fichiers, `Commandes_2025.csv` (12 lignes) et `Commandes_2026.csv` (10 lignes), qui ont **les mêmes colonnes**. Il faut les **empiler** : c'est une **union**.

1. Connectez-vous au premier fichier, puis double-cliquez sur la table pour ouvrir la couche physique.
2. Faites glisser le second fichier **sous** le premier, sur la zone qui propose l'union (ou utilisez **Nouvelle union** dans la liste de gauche).
3. Vérifiez l'aperçu : 22 lignes. Tableau ajoute des champs qui indiquent la table d'origine de chaque ligne (*Table Name*, *Sheet* dans la version anglaise).

Si les noms de colonnes diffèrent légèrement (« Ventes » et « CA »), l'union produit deux colonnes à moitié vides : sélectionnez-les et utilisez **Fusionner les champs non correspondants** (*Merge Mismatched Fields*). L'union peut aussi être **générique** (avec un caractère joker), pour inclure automatiquement tous les fichiers d'un dossier qui suivent un même motif de nom.

## Et la fusion de données ?

Avant les relations, on combinait souvent deux sources **différentes** par une **fusion de données** (*data blending*) : une source principale, une source secondaire, et un lien sur un champ commun, signalé par une icône de chaîne dans le volet Données. Elle existe toujours, mais pour des tables d'une même source, préférez les relations, plus simples et plus sûres.

## À retenir

- **Relation** (couche logique) : tables reliées sans fusion préalable, chacune agrégée à son propre niveau de détail. C'est le choix par défaut.
- **Jointure** (couche physique) : fusion ligne à ligne ; intérieure, gauche, droite ou externe entière.
- Joindre deux tables de granularités différentes **duplique** les valeurs : ici 62 100 € d'objectifs au lieu de 10 500 €.
- **Union** : empiler des tables aux mêmes colonnes (par exemple un fichier par année).
- Vérifiez toujours le nombre de lignes et un total connu après chaque combinaison.

## Exercices

### Exercice 1 — Choisir le type de jointure

Vous voulez une vue des ventes par client qui indique aussi, pour chaque ligne, si la commande a été retournée. Quel type de jointure entre Commandes et Retours ? Combien de lignes obtenez-vous, et combien ont Retournée = « Oui » ?

```solution-text
Une jointure gauche (Commandes à gauche) : toutes les lignes de commande sont conservées.
22 lignes, dont 2 avec Retournée = « Oui » (la ligne de C08 et celle de C17) ; les 20 autres sont vides (null).
Une jointure intérieure n'aurait gardé que ces 2 lignes.
```

### Exercice 2 — Repérer la duplication

Un collègue a joint Commandes et Objectifs sur Région. Dans sa vue par région, il lit 28 000 € d'objectif pour le Sud. D'où vient ce chiffre et comment corriger ?

```solution-text
Le Sud compte 7 lignes de commande (C02, C05, C08, C11, C14, C17, C19). La jointure recopie l'objectif
de 4 000 € sur chacune : 7 x 4 000 = 28 000 €.
Correction : supprimer la jointure et relier Objectifs à Commandes par une relation sur Région
(couche logique). L'objectif du Sud redevient 4 000 €.
```

### Exercice 3 — Union ou jointure ?

Pour chaque cas, union ou jointure ? (a) 12 fichiers mensuels de ventes de même structure ; (b) une table Produits (référence, fournisseur) à ajouter aux lignes de commande ; (c) les ventes France et Belgique, mêmes colonnes, deux feuilles Excel.

```solution-text
(a) Union : on empile des tables de même structure.
(b) Jointure (gauche, sur la référence produit) ou relation : on ajoute des colonnes à chaque ligne.
    Une table de référence (un produit = une ligne) ne duplique pas les lignes de commande.
(c) Union : mêmes colonnes ; le champ d'origine ajouté par Tableau permet ensuite de distinguer les pays.
```
"""

# ---------------------------------------------------------------------------
# Module 2 — Construire des visualisations
# ---------------------------------------------------------------------------
M2_L1 = r"""
## Dimensions et mesures

En vous connectant, Tableau classe chaque champ dans l'une de deux catégories, séparées par une fine ligne dans le volet Données.

- Une **dimension** est un champ **qualitatif**, qui sert à découper et à décrire : Région, Client, Catégorie, Produit, Date. Elle répond à la question « par quoi ? ».
- Une **mesure** est un champ **quantitatif**, que l'on agrège : Ventes, Profit, Quantité, Remise. Elle répond à la question « combien ? ».

Quand vous placez une mesure dans la vue, Tableau l'**agrège** par défaut avec une **somme** : la pilule affiche `SOMME(Ventes)` dans la version française (`SUM(Ventes)` en anglais). Un clic droit sur la pilule, puis **Mesure**, permet de choisir une autre agrégation : moyenne, médiane, minimum, maximum, nombre, nombre distinct…

Le classement automatique n'est pas toujours bon. Un **code postal** ou un **numéro de client** stocké comme nombre arrive parmi les mesures : additionner des codes postaux n'a aucun sens. Faites glisser le champ au-dessus de la ligne de séparation, ou faites un clic droit et choisissez **Convertir en dimension**.

## Le niveau de détail de la vue

Voici la règle la plus importante de Tableau : **les dimensions placées dans la vue déterminent le nombre de repères** (barres, points, cellules…), et chaque mesure est agrégée **pour chaque repère**. On appelle cela le **niveau de détail** (ou granularité) de la vue.

- Région seule dans la vue : 4 repères, un par région, et `SOMME(Ventes)` calcule le total de chaque région.
- Région et Catégorie : un repère par combinaison **présente dans les données**. L'Est n'ayant rien acheté en Mobilier, on obtient 11 repères, pas 12.
- Aucune dimension : un seul repère, le total général.

Toutes les dimensions comptent, y compris celles placées sur **Détail**, **Couleur** ou **Infobulle** dans la fiche Repères : ajouter Client sur Détail multiplie les repères sans changer les axes.

Vérification facultative avec pandas, qui fait exactement ce qu'une vue Tableau fait : regrouper par les dimensions et agréger les mesures.

```python
import pandas as pd

# (région, catégorie, ventes, profit) pour les 22 lignes de commande
lignes = [
    ("Nord", "Mobilier", 720, 144), ("Sud", "Technologie", 500, 100),
    ("Est", "Fournitures", 300, 90), ("Ouest", "Mobilier", 900, 135),
    ("Ouest", "Mobilier", 360, 72), ("Sud", "Mobilier", 864, -54),
    ("Ouest", "Technologie", 80, 20), ("Nord", "Fournitures", 100, 35),
    ("Sud", "Mobilier", 405, 18), ("Est", "Technologie", 900, 90),
    ("Ouest", "Fournitures", 180, 54), ("Sud", "Mobilier", 1080, -81),
    ("Nord", "Technologie", 750, 150), ("Nord", "Technologie", 240, 60),
    ("Ouest", "Mobilier", 180, 36), ("Sud", "Technologie", 400, 100),
    ("Ouest", "Mobilier", 540, 108), ("Est", "Fournitures", 200, 70),
    ("Sud", "Technologie", 400, -30), ("Nord", "Mobilier", 900, 135),
    ("Sud", "Fournitures", 270, 81), ("Ouest", "Technologie", 250, 50),
]
df = pd.DataFrame(lignes, columns=["Région", "Catégorie", "Ventes", "Profit"])

par_region = df.groupby("Région")[["Ventes", "Profit"]].sum()
print(par_region)
print("Repères Région x Catégorie :", len(df.groupby(["Région", "Catégorie"])))
print("Total :", df["Ventes"].sum(), df["Profit"].sum())
```

```text
        Ventes  Profit
Région
Est       1400     250
Nord      2710     524
Ouest     2490     475
Sud       3919     134
Repères Région x Catégorie : 11
Total : 10519 1383
```

Le Sud vend le plus (3 919 €) mais rapporte le moins (134 €) : gardez ce constat en tête.

## Discret et continu

La seconde distinction, indépendante de la première, concerne la **façon d'afficher** un champ.

- Un champ **discret** (pilule **bleue**) prend des valeurs séparées : il crée des **en-têtes** (des étiquettes de lignes ou de colonnes) et découpe la vue en volets.
- Un champ **continu** (pilule **verte**) forme une étendue sans rupture : il crée un **axe** gradué.

| | Discret (bleu) | Continu (vert) |
|---|---|---|
| **Dimension** | Région, Client : en-têtes | une date exacte continue : axe de temps |
| **Mesure** | une mesure convertie en discret : en-têtes de valeurs | `SOMME(Ventes)` : axe |

En pratique, la plupart des dimensions sont discrètes et la plupart des mesures continues, d'où la confusion fréquente entre « bleu = dimension » et « vert = mesure ». La couleur indique **discret ou continu**, pas dimension ou mesure. Un clic droit sur une pilule permet de basculer entre **Discret** et **Continu**.

## Le cas des dates

Faites glisser **Date** sur Colonnes : Tableau affiche `ANNÉE(Date)` (*YEAR*) en bleu et deux colonnes, 2025 et 2026. Le menu de la pilule propose deux listes de niveaux :

- la première liste (Année, Trimestre, Mois, Jour…) produit des **parties de date**, **discrètes** : « Trimestre » donne T1, T2, T3, T4, en regroupant les trimestres de toutes les années si l'année n'est pas aussi dans la vue ;
- la seconde liste (les mêmes noms, chacun accompagné d'un exemple de valeur complète) produit des **valeurs de date tronquées**, **continues** : chaque trimestre devient un point distinct sur une ligne de temps.

Le petit signe `+` sur la pilule `ANNÉE(Date)` permet de descendre dans la hiérarchie : Année, puis Trimestre, puis Mois, puis Jour.

## Plusieurs mesures : Noms de mesures et Valeurs de mesures

En bas du volet Données apparaissent deux champs générés : **Noms de mesures** (*Measure Names*, une dimension qui contient le nom de chaque mesure) et **Valeurs de mesures** (*Measure Values*, une mesure qui contient leurs valeurs). Ils servent à afficher plusieurs mesures côte à côte. Exemple : double-cliquez sur Ventes puis sur Profit dans un tableau de texte ; Tableau place automatiquement Noms de mesures en colonnes et une fiche **Valeurs de mesures** listant les mesures affichées.

## Désagréger

Le menu **Analyse > Agréger les mesures** est coché par défaut. En le décochant, chaque ligne de la source devient un repère (22 points pour Nova Bureau). Utile pour un nuage de points ligne par ligne, mais à éviter sur de gros volumes.

## À retenir

- **Dimension** = qualitative (« par quoi ? ») ; **mesure** = quantitative, agrégée (par défaut `SOMME`).
- Les dimensions présentes dans la vue, y compris sur la fiche Repères, fixent le **niveau de détail** : un repère par combinaison existante.
- **Discret** (bleu) crée des en-têtes ; **continu** (vert) crée un axe. Ne confondez pas avec dimension/mesure.
- Dates : parties de date discrètes (Trimestre = T1…T4) ou valeurs tronquées continues (une ligne de temps).
- **Noms de mesures** et **Valeurs de mesures** affichent plusieurs mesures ensemble.

## Exercices

### Exercice 1 — Classer les champs

Pour Nova Bureau, classez en dimension ou mesure : Commande, Client, Quantité, Remise, Ville, Date. Que feriez-vous si un champ « Code client » numérique apparaissait parmi les mesures ?

```solution-text
Dimensions : Commande, Client, Ville, Date. Mesures : Quantité, Remise.
« Code client » est un identifiant : clic droit > Convertir en dimension (ou le faire glisser
au-dessus de la ligne de séparation). Additionner des codes n'a pas de sens.
```

### Exercice 2 — Compter les repères

Combien de repères obtenez-vous avec : (a) Catégorie sur Lignes ; (b) Catégorie sur Lignes et Client sur Couleur ; (c) aucune dimension, `SOMME(Profit)` sur Texte ?

```solution-text
(a) 3 repères : Fournitures, Mobilier, Technologie.
(b) Un repère par couple (Catégorie, Client) présent dans les données. En relisant le tableau :
    Fournitures : Collège des Tilleuls, Agence Horizon, Cabinet Arpège, Studio Pixel (4) ;
    Mobilier : Agence Horizon, Cabinet Arpège, Mairie de Valbreuil, Studio Pixel, Claire Martin (5) ;
    Technologie : Studio Pixel, Claire Martin, Collège des Tilleuls, Agence Horizon, Mairie de Valbreuil (5).
    Total : 14 repères.
(c) 1 repère : le total, 1 383 €.
```

### Exercice 3 — Discret ou continu ?

Vous voulez suivre l'évolution des ventes trimestre par trimestre, de début 2025 à fin 2026, sur une seule ligne. Quelle version du champ Date utilisez-vous ? Qu'obtiendriez-vous avec la partie de date « Trimestre » seule ?

```solution-text
Une valeur de date tronquée au trimestre, continue (verte) : 8 points successifs sur un axe de temps.
Avec la partie de date « Trimestre » seule (discrète), Tableau regroupe 2025 et 2026 :
4 repères seulement (T1, T2, T3, T4), chacun cumulant les deux années.
```
"""

M2_L2 = r"""
## Votre première vue, pas à pas

Ouvrez une nouvelle feuille, renommez-la « Ventes par région » (double-clic sur l'onglet), puis :

1. Faites glisser **Région** sur l'étagère **Lignes**. Quatre en-têtes apparaissent : Est, Nord, Ouest, Sud.
2. Faites glisser **Ventes** sur l'étagère **Colonnes**. Tableau crée la pilule verte `SOMME(Ventes)`, un axe horizontal et quatre **barres**.
3. Dans la barre d'outils, cliquez sur **Trier par ordre décroissant**. Les barres se rangent : Sud (3 919), Nord (2 710), Ouest (2 490), Est (1 400).
4. Faites glisser **Ventes** une seconde fois, sur **Étiquette** dans la fiche Repères : chaque barre affiche sa valeur.

Félicitations : c'est le graphique le plus utile de l'analyse de données, un **diagramme à barres trié avec étiquettes**.

> Raccourci : un **double-clic** sur un champ du volet Données l'ajoute à la vue à l'endroit que Tableau juge le plus logique. C'est rapide pour explorer, mais faire glisser vous laisse le contrôle.

## Colonnes et Lignes

Ces deux étagères structurent la vue :

- une pilule **discrète** (bleue) crée des **en-têtes** et découpe la vue en **volets** (*panes*) ;
- une pilule **continue** (verte) crée un **axe**.

Dans une nouvelle feuille, placez **Catégorie** sur Colonnes et **Région** sur Lignes, puis faites glisser **Ventes** sur **Texte** dans la fiche Repères. Vous obtenez un **tableau de texte** (*text table*), l'équivalent d'un tableau croisé dynamique d'Excel :

| Région | Fournitures | Mobilier | Technologie |
|---|---|---|---|
| Est | 500 | | 900 |
| Nord | 100 | 1 620 | 990 |
| Ouest | 180 | 1 980 | 330 |
| Sud | 270 | 2 349 | 1 300 |

La case Est × Mobilier est vide : aucune ligne ne correspond. Pour ajouter des totaux, utilisez **Analyse > Totaux > Afficher les totaux de ligne** (et de colonne).

## La fiche Repères

La fiche **Repères** (*Marks*) contrôle **ce qui est dessiné** et **comment**.

**Le type de repère.** La liste déroulante en haut de la fiche vaut **Automatique** par défaut : Tableau choisit des barres, des lignes ou du texte selon les champs. Vous pouvez imposer **Barre**, **Ligne**, **Zone**, **Carré**, **Cercle**, **Forme**, **Texte**, **Carte**, **Secteur**, **Gantt** (*Gantt Bar*), **Polygone** ou **Densité**.

**Les propriétés visuelles.** Faites glisser un champ sur l'une des cases :

| Case | Effet | Exemple Nova Bureau |
|---|---|---|
| **Couleur** | colore les repères | Profit : dégradé, les régions peu rentables ressortent |
| **Taille** | fait varier la taille | Quantité sur des cercles |
| **Étiquette** (ou **Texte**) | affiche une valeur sur le repère | Ventes sur les barres |
| **Détail** | ajoute une dimension sans l'afficher | Client : une barre découpée par client |
| **Infobulle** | ajoute une information au survol | Profit dans l'info-bulle |
| **Forme** | change la forme des points | Segment sur un nuage de points |
| **Chemin** | ordre de tracé d'une ligne | une date pour relier les points |

Essayez : dans la vue « Ventes par région », faites glisser **Profit** sur **Couleur**. Les quatre profits régionaux étant positifs, Tableau applique en général une **palette séquentielle** (dégradé d'une seule teinte) : la barre du Sud, la plus longue, est la plus pâle, car son profit est le plus faible (134 €). Une seule vue montre ainsi deux informations : la taille du marché et sa rentabilité.

Quand la mesure contient des valeurs négatives et positives (le profit par client, par exemple, avec -165 € pour la Mairie de Valbreuil), Tableau propose plutôt une **palette divergente** : deux teintes opposées de part et d'autre d'un point central. Cliquez sur **Couleur** puis **Modifier les couleurs** pour changer de palette et, dans les options avancées, centrer la palette sur 0 : les profits négatifs se distinguent alors nettement des positifs.

## L'étagère Filtres

Faites glisser **Catégorie** sur la fiche **Filtres**. Une boîte de dialogue s'ouvre avec plusieurs onglets (**Général**, **Caractère générique**, **Condition**, **Premiers**). Dans **Général**, décochez Fournitures et validez : la vue ne montre plus que Mobilier et Technologie.

Pour laisser l'utilisateur choisir, faites un clic droit sur la pilule dans Filtres, puis **Afficher le filtre** : une carte de filtre interactive apparaît à droite de la vue (liste à cocher, liste déroulante, curseur…, à choisir dans le menu de cette carte). Le module 3 détaille les types de filtres et leur ordre d'application.

## L'étagère Pages

Faites glisser **ANNÉE(Date)** (ou une valeur de date au trimestre) sur la fiche **Pages**. Une commande de lecture apparaît : la vue affiche une page par valeur, et le bouton de lecture les enchaîne comme une animation. Cochez **Afficher l'historique** pour garder une trace des pages précédentes. C'est spectaculaire en présentation, mais un graphique d'évolution statique reste souvent plus facile à lire.

## Lire une pilule

Une pilule résume beaucoup d'informations :

- sa **couleur** : bleue (discret) ou verte (continu) ;
- son **agrégation** pour une mesure : `SOMME`, `MOY` (moyenne)… ;
- une petite **icône** : tri, filtre appliqué, triangle **Δ** pour un calcul de table (module 3) ;
- le menu (clic droit, ou petite flèche) : filtre, tri, format, discret/continu, afficher l'en-tête…

> Sous Windows, faites glisser une mesure avec le **bouton droit** de la souris : à la dépose, Tableau vous demande l'agrégation à utiliser. Sur Mac, l'équivalent passe par la touche Option.

## Montre-moi

Le bouton **Montre-moi** affiche une vingtaine de types de graphiques. Sélectionnez des champs dans le volet Données (Ctrl + clic) : les types possibles s'éclairent et, au survol, Montre-moi précise ce qu'il faut (par exemple « 1 date, 1 dimension, 1 mesure » pour une courbe). C'est un bon moyen de découvrir, mais prenez l'habitude de construire vos vues vous-même : vous comprendrez mieux ce que fait Tableau.

## À retenir

- **Colonnes** et **Lignes** : discret = en-têtes et volets, continu = axe.
- La fiche **Repères** définit le **type** de repère et l'encodage : Couleur, Taille, Étiquette, Détail, Infobulle, Forme, Chemin.
- Un champ sur **Détail** change le niveau de détail sans être visible.
- La fiche **Filtres** restreint les données ; **Afficher le filtre** le rend interactif.
- La fiche **Pages** anime la vue page par page.

## Exercices

### Exercice 1 — Le tableau de texte du profit

Construisez le tableau de texte du **profit** par Région (lignes) et Catégorie (colonnes). Donnez les valeurs de la ligne Sud et expliquez la case négative.

```solution-text
Région sur Lignes, Catégorie sur Colonnes, Profit sur Texte.
Sud : Fournitures 81, Mobilier -117, Technologie 170 (total 134).
Le Mobilier du Sud perd de l'argent : les deux commandes de la Mairie de Valbreuil (C05 : -54, C11 : -81)
ont été vendues avec 20 % de remise ; le bureau de Studio Pixel (C08 : +18) ne compense pas.
-54 + 18 - 81 = -117.
```

### Exercice 2 — Une barre par client

Dans la vue « Ventes par région », faites glisser **Client** sur **Couleur**. Que devient la barre de l'Ouest ? Combien de repères compte la vue ?

```solution-text
Chaque barre est découpée en segments empilés, un par client de la région.
Ouest : deux segments, Cabinet Arpège (1 980) et Claire Martin (510), pour un total inchangé de 2 490.
Repères : Est 1 (Collège des Tilleuls), Nord 1 (Agence Horizon), Ouest 2, Sud 2 (Studio Pixel,
Mairie de Valbreuil), soit 6 repères. Chaque client n'appartient qu'à une région.
```

### Exercice 3 — Filtre interactif

Décrivez les étapes pour permettre à l'utilisateur de choisir un ou plusieurs segments (Entreprise, Collectivité, Particulier) dans une liste de cases à cocher.

```solution-text
1. Faire glisser Segment sur la fiche Filtres, laisser toutes les valeurs cochées, valider.
2. Clic droit sur la pilule Segment dans Filtres > Afficher le filtre.
3. Dans le menu de la carte de filtre (petite flèche en haut à droite), choisir
   « Valeurs multiples (liste) » : l'utilisateur coche les segments voulus.
```
"""

M2_L3 = r"""
## Partir de la question

Un bon graphique répond à **une question précise**. Avant de faire glisser le moindre champ, formulez-la : « Quelle région vend le plus ? », « Les ventes progressent-elles ? », « Les grosses commandes sont-elles rentables ? ». Le type de question oriente le type de graphique.

| Question | Graphique conseillé | Construction dans Tableau |
|---|---|---|
| **Comparer** des catégories | barres triées | dimension sur Lignes, mesure sur Colonnes |
| **Évolution** dans le temps | courbe (ligne) | date continue sur Colonnes, mesure sur Lignes |
| **Composition** d'un total | barres empilées, barres à 100 % ; secteurs si 2 à 4 parts | dimension sur Couleur |
| **Distribution** des valeurs | histogramme, boîte à moustaches | classes (module 4), Montre-moi |
| **Relation** entre deux mesures | nuage de points | une mesure sur chaque étagère |
| **Géographie** | carte de symboles ou carte remplie | champ géographique (module 4) |
| **Écart à un objectif** | barres avec ligne de référence, graphique à puces | onglet Analyse |
| **Intensité** dans un croisement | tableau en surbrillance (*highlight table*) | tableau de texte + mesure sur Couleur, repère Carré |
| **Un chiffre clé** | grand nombre (KPI) | mesure seule sur Texte |

## Évolution : la courbe

Faites glisser **Date** sur Colonnes, puis choisissez dans le menu de la pilule le **trimestre continu** (seconde liste). Faites glisser **Ventes** sur Lignes : une courbe relie 8 trimestres.

| Trimestre | T1 2025 | T2 2025 | T3 2025 | T4 2025 | T1 2026 | T2 2026 | T3 2026 | T4 2026 |
|---|---|---|---|---|---|---|---|---|
| Ventes | 1 520 | 2 204 | 505 | 2 160 | 1 570 | 1 140 | 1 170 | 250 |

Le dernier point paraît très bas. Avant de conclure à un effondrement, vérifiez la **période couverte** : les données s'arrêtent à la mi-octobre 2026 (dernière commande le 14 octobre), le trimestre est donc incomplet. Signalez-le dans le titre ou une annotation (clic droit sur le point, **Annoter > Repère**).

## Relation : le nuage de points

Ventes sur Colonnes, Profit sur Lignes, **Client** sur Détail : six points, un par client. Cinq clients s'alignent sur une diagonale (plus de ventes, plus de profit) ; la **Mairie de Valbreuil** se détache, avec 2 344 € de ventes pour -165 € de profit. Ajoutez une **courbe de tendance** depuis l'onglet **Analyse** (faites glisser « Courbe de tendance » sur la vue) si vous voulez matérialiser la tendance générale, en gardant à l'esprit que six points ne suffisent pas à établir une relation solide.

## Composition : barres empilées plutôt que secteurs

Pour montrer la part de chaque catégorie dans les ventes, un **graphique en secteurs** (repère Secteur, Catégorie sur Couleur, Ventes sur Angle) est lisible avec 3 parts, comme ici : Mobilier 56,6 %, Technologie 33,5 %, Fournitures 10,0 %. Au-delà de quatre ou cinq parts, ou pour comparer plusieurs régions, préférez des **barres empilées** ou des barres côte à côte : l'œil compare mieux des longueurs que des angles.

## Deux mesures sur un même graphique

- **Axe double** (*dual axis*) : placez deux mesures sur Lignes, puis clic droit sur la seconde > **Axe double**. Chaque mesure a son propre type de repère (barres pour les ventes, ligne pour le profit). Faites un clic droit sur l'axe de droite > **Synchroniser l'axe** quand les deux mesures sont dans la même unité, sinon les échelles différentes peuvent tromper le lecteur.
- **Axe combiné** (*blended axis*) : faites glisser la seconde mesure **sur l'axe** de la première ; les deux partagent la même échelle (Tableau utilise Noms de mesures et Valeurs de mesures).

## Les bonnes pratiques de visualisation

1. **Un titre qui dit le message** : « Le Sud vend le plus mais rapporte le moins » plutôt que « Ventes et profit par région ». Double-cliquez sur le titre de la feuille pour le modifier ; vous pouvez y insérer des champs dynamiques.
2. **Triez** les barres, sauf ordre naturel (mois, tranches).
3. **Axe à zéro pour les barres** : une barre tronquée exagère les écarts. Une courbe peut ne pas partir de zéro si cela aide à voir les variations, à condition de l'indiquer.
4. **La couleur avec parcimonie** : une couleur neutre par défaut, une couleur d'accent pour ce qui compte ; une palette **divergente** centrée sur 0 pour un profit, **séquentielle** pour une grandeur positive, **catégorielle** pour des catégories (pas plus de 6 à 8 couleurs).
5. **Étiquetez directement** quand il y a peu de repères, plutôt que d'obliger à lire un axe et une légende.
6. **Pas d'effets décoratifs** : pas de 3D, pas d'ombres, pas de quadrillage chargé (**Format > Lignes** pour l'alléger).
7. **Formatez les nombres** : clic droit sur la mesure > **Format** (ou **Propriétés par défaut > Format numérique** dans le volet Données) : devise, séparateur de milliers, nombre de décimales.

## Accessibilité

Une visualisation doit rester compréhensible pour tous, y compris les personnes daltoniennes, malvoyantes ou utilisant un lecteur d'écran.

- **Ne codez jamais une information par la couleur seule** : ajoutez une étiquette, une forme ou un signe (le profit négatif affiché « -117 », pas seulement en orange).
- Choisissez une palette adaptée au daltonisme : Tableau en propose une (*Color Blind*), et évitez l'opposition rouge/vert.
- Assurez un **contraste** suffisant entre le texte et le fond, et des polices d'au moins 10 à 12 points dans les tableaux de bord.
- Rédigez des **titres** explicites et ajoutez une courte description sous la vue (*caption*, à afficher depuis le menu **Feuille de calcul**) : ces textes sont lus par les technologies d'assistance.
- Ne placez pas d'information **uniquement** dans les infobulles : elles exigent un survol à la souris.
- Proposez l'accès aux **données sous-jacentes** (tableau de texte ou téléchargement) pour qui ne peut pas lire le graphique.

> Les vues publiées sur Tableau Cloud ou Tableau Server offrent des fonctions d'accessibilité (navigation au clavier, compatibilité avec des lecteurs d'écran), dont l'étendue dépend de la version et surtout de la conception de vos vues. Testez vos tableaux de bord au clavier avant de les diffuser largement.

## À retenir

- Formulez la question avant de choisir le graphique : comparer → barres, évolution → courbe, relation → nuage de points, composition → barres empilées (secteurs avec peu de parts).
- Vérifiez la période couverte avant d'interpréter une chute en fin de série.
- **Axe double** : deux échelles, à synchroniser si même unité ; **axe combiné** : une seule échelle.
- Titre-message, tri, axe à zéro pour les barres, couleur avec parcimonie, étiquettes directes.
- Accessibilité : jamais la couleur seule, palette pour daltoniens, contraste, textes explicites, données accessibles.

## Exercices

### Exercice 1 — À chaque question son graphique

Proposez un type de graphique et sa construction pour : (a) le classement des 6 produits par ventes ; (b) la part de chaque segment dans les ventes de chaque région ; (c) le lien entre remise et profit, ligne par ligne.

```solution-text
(a) Barres horizontales triées : Produit sur Lignes, SOMME(Ventes) sur Colonnes, tri décroissant,
    Ventes sur Étiquette. Ordre : Bureau assis-debout 3 285, Écran 27 pouces 2 800,
    Chaise ergonomique 2 664, Ramette de papier 750, Casque audio 720, Classeurs 300.
(b) Barres empilées à 100 % : Région sur Lignes, Ventes sur Colonnes, Segment sur Couleur,
    puis calcul de table « Pourcentage du total » calculé par région (module 3).
(c) Nuage de points désagrégé : Remise sur Colonnes, Profit sur Lignes, et Analyse > Agréger les mesures
    décoché (ou Commande et Produit sur Détail) pour obtenir un point par ligne de commande.
```

### Exercice 2 — Critiquer un graphique

Un collègue présente un graphique 3D en secteurs des ventes par client (6 parts, couleurs arc-en-ciel, sans étiquettes), intitulé « Clients ». Listez au moins quatre améliorations.

```solution-text
- Remplacer les secteurs 3D par des barres horizontales triées (6 parts difficiles à comparer en angle ;
  la 3D déforme les surfaces).
- Ajouter les valeurs en étiquettes directes.
- Une seule couleur neutre, avec éventuellement une couleur d'accent pour le client à signaler.
- Un titre-message, par exemple : « Agence Horizon réalise 26 % des ventes ; Valbreuil est déficitaire ».
- Formater les montants en euros avec séparateur de milliers.
```

### Exercice 3 — Rendre accessible

Votre vue colore les régions en vert (profit élevé) et rouge (profit faible), sans autre indication. Proposez trois corrections pour l'accessibilité.

```solution-text
1. Remplacer le couple rouge/vert par une palette lisible par les personnes daltoniennes
   (par exemple une palette divergente bleu/orange centrée sur 0).
2. Afficher le profit en étiquette sur chaque repère, pour ne pas dépendre de la couleur.
3. Ajouter un titre et une légende explicites (« Profit par région ; le Sud n'atteint que 134 € »),
   et vérifier le contraste du texte sur le fond.
```
"""

# ---------------------------------------------------------------------------
# Quiz : (kind, prompt, code, [options], [indices des bonnes réponses], explication)
# ---------------------------------------------------------------------------
QUIZ_M1 = [
    ("single", "Quel produit de la gamme Tableau sert à préparer et nettoyer les données avec des flux visuels ?", None,
     ["Tableau Public", "Tableau Cloud", "Tableau Prep Builder", "Tableau Server"], [2],
     "Tableau Prep Builder enregistre les étapes de préparation (nettoyage, unions, jointures, pivots) dans un flux réutilisable. Les autres produits servent à créer ou à partager des visualisations."),
    ("true_false", "Un classeur enregistré sur Tableau Public peut contenir sans risque des données confidentielles, car seul son auteur peut le voir.", None,
     ["Vrai", "Faux"], [1],
     "Tableau Public publie les classeurs sur un site visible par tout le monde, données comprises. Il ne convient jamais à des données confidentielles."),
    ("single", "Vous envoyez un classeur à un collègue qui n'a pas accès à vos fichiers. Quel format choisir ?", None,
     [".twbx", ".twb", ".tds", ".csv"], [0],
     "Le classeur empaqueté (.twbx) embarque le classeur et une copie des données locales. Un .twb ne contient que la définition des vues et pointe vers les fichiers d'origine."),
    ("multiple", "Quels avantages un extrait (.hyper) offre-t-il en général par rapport à une connexion en direct ?", None,
     ["Il fonctionne sans accès à la source d'origine", "Il est toujours à jour sans actualisation",
      "Il est souvent plus rapide pour l'analyse", "Il peut être filtré et agrégé pour réduire son volume"], [0, 2, 3],
     "L'extrait est une copie : il fonctionne hors connexion, il est optimisé pour l'analyse et peut être réduit par des filtres d'extraction ou une agrégation. En revanche, il n'est à jour qu'au moment de sa dernière actualisation."),
    ("single", "Une feuille Excel contient une colonne par mois (Janv, Févr, Mars…). Quelle opération la rend exploitable par Tableau ?", None,
     ["Une union", "Une jointure intérieure", "Masquer les colonnes", "Faire pivoter les colonnes de mois"], [3],
     "Le pivot transforme les colonnes de mois en deux champs (Mois et Valeur) : les données passent en longueur, ce qui permet de mettre le mois sur un axe ou de le filtrer."),
    ("single", "Vous joignez Commandes (22 lignes) et Objectifs (un objectif par région) sur Région. Que vaut SOMME(Objectif) pour le Nord, qui compte 5 lignes de commande et un objectif de 2 500 € ?", None,
     ["2 500 €", "500 €", "12 500 €", "Une erreur"], [2],
     "La jointure recopie l'objectif sur chacune des 5 lignes du Nord : 5 × 2 500 = 12 500 €. Une relation éviterait cette duplication en agrégeant chaque table à son propre niveau de détail."),
    ("single", "Quelle jointure entre Commandes (à gauche) et Retours conserve toutes les lignes de commande, retournées ou non ?", None,
     ["Intérieure", "Gauche", "Droite", "Aucune : il faut une union"], [1],
     "La jointure gauche garde toutes les lignes de la table de gauche ; le champ Retournée reste vide (null) quand la commande n'apparaît pas dans Retours. Une jointure intérieure ne garderait que les commandes retournées."),
    ("single", "Deux fichiers ont exactement les mêmes colonnes : ventes 2025 et ventes 2026. Comment les combiner ?", None,
     ["Avec une union", "Avec une jointure sur la date", "Avec une relation sur le client", "Avec un filtre d'extraction"], [0],
     "Une union empile des tables de même structure : on obtient toutes les lignes des deux fichiers, et Tableau ajoute un champ indiquant la table d'origine."),
    ("single", "Où construit-on des jointures dans la page Source de données ?", None,
     ["Directement dans la couche logique, entre deux tables logiques", "Dans la fiche Repères", "Dans le menu Analyse", "Dans la couche physique, en double-cliquant sur une table logique"], [3],
     "La couche logique contient les relations. Les jointures et les unions se construisent dans la couche physique, qu'on ouvre en double-cliquant sur une table logique ; leur résultat forme une seule table logique."),
    ("multiple", "Quelles précautions de sécurité s'appliquent à une connexion à une base de données ?", None,
     ["Utiliser un compte en lecture seule limité aux tables utiles",
      "Incorporer systématiquement le mot de passe dans le classeur partagé",
      "Ne pas transmettre d'identifiants dans un classeur envoyé par courriel",
      "Donner à tous les analystes le compte administrateur de la base"], [0, 2],
     "Le principe du moindre privilège impose un compte en lecture seule et limité. Les identifiants ne doivent pas circuler dans des fichiers ; à la publication, on choisit consciemment de les incorporer ou de les redemander."),
]

QUIZ_M2 = [
    ("single", "Qu'est-ce qui détermine le nombre de repères d'une vue ?", None,
     ["Les dimensions présentes dans la vue, y compris sur la fiche Repères", "Le nombre de mesures", "Le type de graphique choisi dans Montre-moi", "Le nombre de lignes de la source, toujours"], [0],
     "Le niveau de détail de la vue est fixé par les dimensions présentes (Lignes, Colonnes, Couleur, Détail…). Les mesures sont agrégées pour chaque repère. Le nombre de lignes n'intervient que si l'on désagrège les mesures."),
    ("true_false", "Une pilule verte est toujours une mesure, une pilule bleue toujours une dimension.", None,
     ["Vrai", "Faux"], [1],
     "La couleur indique discret (bleu) ou continu (vert), pas dimension ou mesure. Une date continue est une dimension verte ; une mesure convertie en discret devient bleue."),
    ("single", "Avec Région et Catégorie dans la vue, combien de repères obtient-on pour Nova Bureau, où l'Est n'a rien acheté en Mobilier ?", None,
     ["4", "3", "12", "11"], [3],
     "Tableau crée un repère par combinaison présente dans les données : 4 régions × 3 catégories = 12 combinaisons possibles, moins Est × Mobilier, absente, soit 11."),
    ("single", "Quelle est l'agrégation appliquée par défaut à une mesure placée dans la vue ?", None,
     ["Moyenne", "Nombre", "Somme", "Maximum"], [2],
     "Par défaut, Tableau additionne les mesures : la pilule affiche SOMME(Ventes) (SUM en anglais). Le menu de la pilule permet de choisir une autre agrégation."),
    ("single", "Vous placez la partie de date « Trimestre » (discrète) seule sur Colonnes, avec des données sur 2025 et 2026. Combien de colonnes obtenez-vous ?", None,
     ["8", "4", "2", "1"], [1],
     "Une partie de date discrète regroupe les valeurs : T1, T2, T3 et T4, chacune cumulant les deux années. Pour 8 trimestres distincts, il faut ajouter l'année ou utiliser un trimestre continu."),
    ("multiple", "Quelles cases de la fiche Repères ajoutent une dimension au niveau de détail de la vue quand on y dépose une dimension ?", None,
     ["Couleur", "Détail", "Infobulle", "Aucune : seules Lignes et Colonnes comptent"], [0, 1, 2],
     "Toute dimension présente dans la vue participe au niveau de détail, y compris sur Couleur, Détail ou Infobulle. Détail est justement prévue pour découper les repères sans changer l'affichage."),
    ("single", "Que permet l'étagère Pages ?", None,
     ["Filtrer les données de la source", "Imprimer la vue sur plusieurs pages", "Créer un tableau de bord", "Afficher une page par valeur d'un champ et les animer"], [3],
     "La fiche Pages découpe la vue en pages, une par valeur du champ (par exemple une par année), avec une commande de lecture qui les enchaîne comme une animation."),
    ("single", "Quel graphique choisir pour montrer l'évolution des ventes trimestre après trimestre ?", None,
     ["Une courbe avec une date continue", "Un graphique en secteurs", "Un nuage de points", "Une carte remplie"], [0],
     "La courbe relie des points dans l'ordre du temps et fait apparaître la tendance. Une date continue tronquée au trimestre donne un point par trimestre sur un axe de temps."),
    ("true_false", "Pour l'accessibilité, il suffit de distinguer les profits négatifs par une couleur rouge.", None,
     ["Vrai", "Faux"], [1],
     "Une information ne doit jamais reposer sur la couleur seule : une personne daltonienne peut ne pas la percevoir. Ajoutez une étiquette, une forme ou un signe, et choisissez une palette adaptée."),
    ("single", "Vous placez Ventes et Profit sur deux axes avec « Axe double ». Quand faut-il synchroniser les axes ?", None,
     ["Jamais", "Uniquement pour un graphique en secteurs", "Quand les deux mesures sont dans la même unité, pour les comparer sur la même échelle", "Quand les mesures n'ont pas la même unité"], [2],
     "Ventes et Profit sont tous deux en euros : sans synchronisation, chaque axe a sa propre échelle et le profit paraît artificiellement aussi grand que les ventes. Synchroniser l'axe rétablit une comparaison honnête."),
]

# ---------------------------------------------------------------------------
# Modules
# ---------------------------------------------------------------------------
MODULES = [
    {
        "position": 1,
        "title": "Découvrir Tableau et se connecter aux données",
        "description": "Connaître la gamme Tableau, se repérer dans l'interface, se connecter aux données et combiner des tables.",
        "status": "published",
        "lessons": [
            ("gamme-et-interface", "La gamme Tableau et son interface",
             "Desktop, Public, Cloud, Server et Prep ; fichiers, espace de travail et données de la formation.", M1_L1, 30),
            ("se-connecter-aux-donnees", "Se connecter aux données",
             "Fichiers et bases, page Source de données, interpréteur, pivot, connexion en direct ou extrait.", M1_L2, 30),
            ("relations-jointures-unions", "Relations, jointures et unions",
             "Couches logique et physique, types de jointures, piège de la duplication, unions.", M1_L3, 35),
        ],
        "quiz": ("Quiz — Découvrir Tableau et se connecter aux données", QUIZ_M1),
    },
    {
        "position": 2,
        "title": "Construire des visualisations",
        "description": "Dimensions et mesures, discret et continu, étagères et fiche Repères, choix du graphique et accessibilité.",
        "status": "published",
        "lessons": [
            ("dimensions-mesures", "Dimensions, mesures, discret et continu",
             "Le niveau de détail de la vue, les pilules bleues et vertes, les dates.", M2_L1, 30),
            ("etageres-et-reperes", "Étagères, pilules et fiche Repères",
             "Colonnes, Lignes, Repères, Filtres, Pages : construire ses premières vues.", M2_L2, 30),
            ("choisir-graphique", "Choisir le bon graphique et le rendre accessible",
             "À chaque question son graphique, bonnes pratiques et accessibilité.", M2_L3, 30),
        ],
        "quiz": ("Quiz — Construire des visualisations", QUIZ_M2),
    },
    {
        "position": 3,
        "title": "Filtrer et calculer",
        "description": "Filtres et ordre des opérations, champs calculés, agrégations et calculs de table.",
        "status": "published",
        "lessons": [
            ("filtres-ordre-operations", "Les filtres et l'ordre des opérations",
             "Types de filtres, filtres de contexte, Top N et ordre d'application.", _m35.M3_L1, 30),
            ("champs-calcules", "Les champs calculés",
             "Fonctions de chaîne, de date et logiques ; calculs par ligne ou agrégés.", _m35.M3_L2, 30),
            ("calculs-de-table", "Agrégations et calculs de table",
             "Cumul, différence, pourcentage du total ; adressage et partitionnement.", _m35.M3_L3, 35),
        ],
        "quiz": ("Quiz — Filtrer et calculer", _m35.QUIZ_M3),
    },
    {
        "position": 4,
        "title": "Approfondir l'analyse",
        "description": "Expressions LOD, paramètres, groupes, ensembles, hiérarchies et cartes.",
        "status": "published",
        "lessons": [
            ("expressions-lod", "Les expressions LOD : FIXED, INCLUDE, EXCLUDE",
             "Calculer à un autre niveau de détail que celui de la vue.", _m35.M4_L1, 35),
            ("parametres-groupes-ensembles", "Paramètres, groupes, ensembles et classes",
             "Rendre une vue configurable et regrouper des valeurs.", _m35.M4_L2, 30),
            ("hierarchies-et-cartes", "Hiérarchies et cartes",
             "Explorer par niveaux et représenter des données géographiques.", _m35.M4_L3, 30),
        ],
        "quiz": ("Quiz — Approfondir l'analyse", _m35.QUIZ_M4),
    },
    {
        "position": 5,
        "title": "Tableaux de bord, récits et partage",
        "description": "Assembler un tableau de bord interactif, raconter avec des histoires, optimiser, publier et partager.",
        "status": "published",
        "lessons": [
            ("tableaux-de-bord", "Concevoir un tableau de bord interactif",
             "Taille, conteneurs, actions de filtre et de mise en surbrillance, version mobile.", _m35.M5_L1, 30),
            ("histoires-performances-publication", "Histoires, performances et publication",
             "Raconter avec des histoires, accélérer un classeur, publier et partager.", _m35.M5_L2, 30),
            ("mini-projet-ventes-rentabilite", "Mini-projet : ventes et rentabilité de Nova Bureau",
             "Un tableau de bord complet avec LOD, calcul de table, paramètre et actions.", _m35.M5_L3, 45),
        ],
        "quiz": ("Quiz — Tableaux de bord, récits et partage", _m35.QUIZ_M5),
    },
]
