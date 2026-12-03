"""Contenu de la formation « C# pour débutants » (SMK Academy).

Blocs ```csharp pour le code, ```text pour la sortie de la console, ```solution-csharp pour les corrections.
Le SDK .NET n'étant pas disponible dans l'environnement de rédaction, le C# n'a pas été exécuté :
chaque programme a été relu ligne à ligne, et une sortie ```text n'est donnée que lorsqu'elle est certaine
(pas de nombres décimaux affichés, car leur format dépend de la culture du système).
"""

import importlib.util as _ilu
from pathlib import Path as _Path

_spec = _ilu.spec_from_file_location("csharp_debutant_m3_m5", _Path(__file__).with_name("csharp_debutant_m3_m5.py"))
_m35 = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_m35)

COURSE = {
    "slug": "csharp-debutant",
    "title": "C# pour débutants",
    "subtitle": "Le langage de l'écosystème .NET.",
    "description": (
        "C# est le langage principal de l'écosystème .NET : applications web, logiciels de bureau, jeux vidéo, "
        "services cloud. Cette formation part de zéro : premier programme, types, conditions, boucles et méthodes, "
        "puis classes, interfaces et programmation orientée objet, collections, LINQ et gestion des erreurs, "
        "et enfin fichiers et programmation asynchrone. Elle se termine par une application console complète ; "
        "chaque module se conclut par un quiz noté sur 20."
    ),
    "category": "Programmation",
    "category_slug": "programmation",
    "topic": "C#",
    "cover_label": "C#",
    "level": "debutant",
    "duration_minutes": 780,
    "objectives": [
        "Écrire des programmes C#",
        "Utiliser classes, interfaces et LINQ",
        "Créer une application console",
    ],
    "prerequisites": ["Aucun prérequis"],
    "status": "published",
    "is_premium": False,
    "position": 16,
}

# ---------------------------------------------------------------------------
# Module 1 — Premiers pas avec C# et .NET
# ---------------------------------------------------------------------------
M1_L1 = r"""
## Qu'est-ce que C# ?

**C#** (prononcé « C sharp ») est un langage de programmation créé par Microsoft au début des années 2000. C'est un langage :

- **généraliste** : on l'utilise pour des sites et des API web (ASP.NET Core), des logiciels de bureau, des applications mobiles, des services cloud et des jeux vidéo (c'est notamment le langage de scripts du moteur Unity) ;
- **à typage statique** : chaque variable a un type connu avant l'exécution, ce qui permet de détecter beaucoup d'erreurs très tôt ;
- **orienté objet** : on organise le code en classes et en objets (module 3) ;
- **moderne et activement développé** : une nouvelle version du langage sort régulièrement, avec la plateforme .NET.

C# fonctionne avec **.NET** (prononcé « dotnet »), une plateforme **libre et multiplateforme** : vos programmes tournent sous Windows, macOS et Linux.

## Le vocabulaire de .NET

| Terme | Signification |
|---|---|
| **SDK** (*Software Development Kit*) | la boîte à outils du développeur : compilateur, commande `dotnet`, modèles de projets |
| **Runtime** | l'environnement nécessaire pour **exécuter** un programme .NET |
| **CLR** (*Common Language Runtime*) | la partie du runtime qui exécute le code, gère la mémoire et les erreurs |
| **IL** (*Intermediate Language*) | le code intermédiaire produit par le compilateur C# |
| **NuGet** | le gestionnaire de bibliothèques (paquets) de .NET |

Le cheminement d'un programme C# :

1. vous écrivez du code source dans des fichiers `.cs` ;
2. le **compilateur** vérifie le code et le traduit en **IL**, stocké dans un fichier `.dll` ;
3. au lancement, le **CLR** traduit l'IL en instructions pour votre processeur, au fur et à mesure (compilation « juste à temps », ou *JIT*).

> Une erreur de syntaxe ou de type est détectée à l'étape 2 : le programme ne démarre même pas. C'est un avantage : beaucoup d'erreurs sont signalées avant que l'utilisateur ne les rencontre.

## Installer l'outillage

1. Téléchargez le **SDK .NET** depuis le site officiel de Microsoft (dotnet.microsoft.com). Choisissez de préférence une version **LTS** (*Long Term Support*, maintenue plus longtemps).
2. Vérifiez l'installation dans un terminal :

```bash
dotnet --version
```

La commande affiche le numéro de version du SDK installé.

3. Choisissez un éditeur : **Visual Studio** (Windows), **Visual Studio Code** avec l'extension C# de Microsoft, ou **JetBrains Rider**. Tous proposent l'autocomplétion et le soulignement des erreurs.

## Créer et lancer votre premier projet

Dans un terminal :

```bash
dotnet new console -o Bonjour
cd Bonjour
dotnet run
```

- `dotnet new console` crée un projet d'**application console** (un programme qui s'exécute dans le terminal) ;
- `-o Bonjour` place le projet dans un nouveau dossier `Bonjour` ;
- `dotnet run` compile puis exécute le programme.

Le dossier contient notamment :

- `Program.cs` : le code de votre programme ;
- `Bonjour.csproj` : la description du projet ;
- `bin/` et `obj/` : les fichiers produits par la compilation (inutile de les modifier).

Ouvrez `Program.cs` et remplacez son contenu par :

```csharp
Console.WriteLine("Bonjour, SMK Academy !");
```

Relancez `dotnet run` :

```text
Bonjour, SMK Academy !
```

`Console.WriteLine()` affiche une valeur dans le terminal, puis passe à la ligne. `Console` est une **classe** fournie par .NET, et `WriteLine` une de ses **méthodes**.

## Les instructions de premier niveau

Le fichier `Program.cs` ne contient qu'une ligne : c'est ce qu'on appelle des **instructions de premier niveau** (*top-level statements*). Le compilateur génère pour vous la structure habituelle. Dans un code plus ancien, ou dans de nombreux tutoriels, vous verrez la forme complète, strictement équivalente :

```csharp
using System;

namespace Bonjour;

class Program
{
    static void Main(string[] args)
    {
        Console.WriteLine("Bonjour, SMK Academy !");
    }
}
```

```text
Bonjour, SMK Academy !
```

- `Main` est le **point d'entrée** : la méthode exécutée au lancement ;
- `class Program` regroupe ce code dans une classe (module 3) ;
- `using System;` donne accès à `Console` sans écrire `System.Console`.

Dans cette formation, nous utilisons les instructions de premier niveau : elles vont droit au but. Une seule règle : **un seul fichier** du projet peut en contenir.

## Le fichier de projet

Le fichier `.csproj` ressemble à ceci (la version cible dépend du SDK installé ; `net8.0` est ici un exemple) :

```xml
<Project Sdk="Microsoft.NET.Sdk">
  <PropertyGroup>
    <OutputType>Exe</OutputType>
    <TargetFramework>net8.0</TargetFramework>
    <ImplicitUsings>enable</ImplicitUsings>
    <Nullable>enable</Nullable>
  </PropertyGroup>
</Project>
```

- `ImplicitUsings` ajoute automatiquement les `using` les plus courants (`System`, `System.IO`, `System.Linq`, `System.Collections.Generic`…) : c'est pourquoi `Console` fonctionne sans `using System;` ;
- `Nullable` active les avertissements sur les valeurs `null` (nous y reviendrons).

## Les règles d'écriture

- Chaque **instruction** se termine par un point-virgule `;` (obligatoire en C#).
- C# **distingue les majuscules et les minuscules** : `Console.WriteLine` fonctionne, `console.writeline` ne compile pas.
- Les **accolades** `{ }` délimitent des blocs de code.
- Les **commentaires** ne sont pas exécutés :

```csharp
// Commentaire sur une ligne
/* Commentaire
   sur plusieurs lignes */
Console.Write("Un ");      // Write n'ajoute pas de retour à la ligne
Console.WriteLine("deux");
Console.WriteLine("trois");
```

```text
Un deux
trois
```

`Console.Write()` affiche sans passer à la ligne ; `Console.WriteLine()` passe à la ligne après l'affichage.

## Lire une erreur de compilation

Oubliez volontairement un point-virgule :

```csharp
Console.WriteLine("Bonjour")
```

`dotnet run` refuse de lancer le programme et affiche une erreur du type `Program.cs(1,29): error CS1002: ; expected`. On y lit :

- le **fichier** et la **position** (ligne 1, colonne 29) ;
- un **code d'erreur** (`CS1002`), que vous pouvez rechercher dans la documentation ;
- un **message** (« ; attendu »).

> Lisez toujours la **première** erreur en premier : une seule faute peut en provoquer plusieurs autres en cascade.

Sous Windows, si les accents s'affichent mal dans le terminal, ajoutez en tête du programme `Console.OutputEncoding = System.Text.Encoding.UTF8;`.

## À retenir

- C# est un langage compilé, à typage statique et orienté objet, qui s'exécute sur la plateforme .NET.
- `dotnet new console -o Nom` crée un projet, `dotnet run` le compile et l'exécute.
- `Console.WriteLine()` affiche puis passe à la ligne ; `Console.Write()` reste sur la même ligne.
- Les instructions de premier niveau évitent d'écrire la classe `Program` et la méthode `Main`.
- Point-virgule obligatoire, majuscules significatives, `//` et `/* */` pour les commentaires.

## Exercices

### Exercice 1 — Carte de visite

Écrivez un programme qui affiche, sur trois lignes, votre prénom, votre ville, puis la phrase `J'apprends le C#`.

```solution-csharp
Console.WriteLine("Amina");
Console.WriteLine("Lyon");
Console.WriteLine("J'apprends le C#");
```

```text
Amina
Lyon
J'apprends le C#
```

### Exercice 2 — Trouvez les erreurs

Ce programme ne compile pas. Trouvez les trois erreurs :

```csharp
console.WriteLine("Bonjour");
Console.WriteLine("Au revoir)
Console.WriteLine("Fin");
```

```solution-text
1. « console » doit s'écrire avec une majuscule : Console (C# distingue les majuscules).
2. La chaîne "Au revoir n'est pas fermée : il manque le guillemet final.
3. Il manque le point-virgule à la fin de la deuxième ligne.
Version corrigée :
Console.WriteLine("Bonjour");
Console.WriteLine("Au revoir");
Console.WriteLine("Fin");
```

### Exercice 3 — Write ou WriteLine ?

Prédisez l'affichage de ce programme, puis vérifiez.

```csharp
Console.Write("A");
Console.Write("B");
Console.WriteLine("C");
Console.WriteLine("D");
```

```solution-text
ABC
D
Write n'ajoute pas de retour à la ligne : A, B et C s'affichent côte à côte. WriteLine("C") passe ensuite à la ligne, donc D s'affiche sur la ligne suivante.
```
"""

M1_L2 = r"""
## Stocker une valeur : les variables

Une **variable** est un emplacement nommé qui contient une valeur. En C#, on indique son **type** lors de la déclaration :

```csharp
int age = 25;
string prenom = "Sofia";
Console.WriteLine(prenom + " a " + age + " ans.");
```

```text
Sofia a 25 ans.
```

- `int` est le type des nombres entiers, `string` celui du texte ;
- `=` **affecte** une valeur à la variable ;
- une variable peut ensuite recevoir une nouvelle valeur **du même type** : `age = 26;` est accepté, `age = "vingt-six";` est refusé par le compilateur.

C'est le principe du **typage statique** : le type est fixé une fois pour toutes, et le compilateur vérifie chaque utilisation.

## Les types de base

| Type | Exemples | Rôle |
|---|---|---|
| `int` | `42`, `-7` | entier (environ ± 2,1 milliards) |
| `long` | `8000000000L` | grand entier |
| `double` | `3.14`, `-0.5` | nombre à virgule (calcul scientifique, mesures) |
| `decimal` | `19.99m` | nombre à virgule exact (montants financiers) |
| `bool` | `true`, `false` | vrai ou faux |
| `char` | `'A'`, `'é'` | un seul caractère, entre apostrophes |
| `string` | `"Bonjour"` | texte, entre guillemets doubles |

Dans le code source, le séparateur décimal est **toujours le point** : `3.14`. Le suffixe `m` indique un `decimal` (`19.99m`), le suffixe `L` un `long`.

## Laisser le compilateur deviner : `var`

Avec `var`, le compilateur **déduit** le type de la valeur initiale :

```csharp
var ville = "Lyon";   // ville est une string
var quantite = 3;     // quantite est un int
```

Le type reste fixé : `ville = 3;` provoque une erreur de compilation. `var` n'est qu'un raccourci d'écriture, pas une variable « sans type ». Utilisez-le quand le type est évident à la lecture.

## Les constantes

Une valeur qui ne doit jamais changer se déclare avec `const` :

```csharp
const int JoursParSemaine = 7;
Console.WriteLine(JoursParSemaine * 4);
```

```text
28
```

Toute tentative de modifier `JoursParSemaine` est refusée à la compilation.

## Nommer ses variables

- lettres, chiffres et `_`, sans commencer par un chiffre ;
- par convention, les variables locales s'écrivent en **camelCase** (`prixTotal`, `nombreEtudiants`) ; les constantes, méthodes et classes en **PascalCase** (`JoursParSemaine`, `WriteLine`) ;
- des noms **explicites** : `prixTtc` plutôt que `p2`.

## Les opérateurs arithmétiques

```csharp
int a = 17;
int b = 5;
Console.WriteLine(a + b);
Console.WriteLine(a - b);
Console.WriteLine(a * b);
Console.WriteLine(a / b);
Console.WriteLine(a % b);
```

```text
22
12
85
3
2
```

Attention à la ligne `a / b` : **la division de deux entiers donne un entier** (la partie décimale est supprimée). `%` donne le **reste** de la division : 17 = 5 × 3 + 2.

Pour obtenir un résultat décimal, au moins un des deux nombres doit être décimal :

```csharp
int a = 17;
int b = 5;
double resultat = (double)a / b;   // ou a / 5.0
Console.WriteLine(resultat);
```

Ce programme affiche 3,4 — avec une **virgule** sur un ordinateur configuré en français, ou un point en anglais.

> **La culture.** Pour afficher un nombre décimal, .NET utilise les réglages régionaux (la *culture*) du système : `3,4` en français, `3.4` en anglais. Le code source, lui, utilise toujours le point. C'est pourquoi, dans cette formation, les sorties contenant des décimaux sont décrites dans le texte plutôt que recopiées.

Raccourcis d'écriture :

```csharp
int score = 10;
score += 5;   // score = score + 5
score++;      // score = score + 1
score -= 2;   // score = score - 2
Console.WriteLine(score);
```

```text
14
```

## Conversions entre types

Une conversion **sans perte** est automatique (implicite) ; une conversion **avec perte possible** doit être demandée explicitement avec un *cast* `(type)` :

```csharp
int entier = 42;
double reel = entier;          // implicite : aucun risque
int tronque = (int)3.9;        // explicite : la partie décimale est supprimée
Console.WriteLine(tronque);
Console.WriteLine(Math.Round(2.5));
Console.WriteLine(Math.Round(3.5));
```

```text
3
2
4
```

Le cast `(int)` **tronque**, il n'arrondit pas. Et `Math.Round` arrondit par défaut à l'entier **pair** le plus proche quand on est exactement au milieu (« arrondi bancaire ») : 2,5 donne 2 et 3,5 donne 4. Pour l'arrondi scolaire, écrivez `Math.Round(2.5, MidpointRounding.AwayFromZero)`, qui donne 3.

## Deux pièges classiques

**Les décimaux approchés.** Un `double` est stocké de façon approchée, comme dans la plupart des langages :

```csharp
Console.WriteLine(0.1 + 0.2 == 0.3);
Console.WriteLine(0.1m + 0.2m == 0.3m);
```

```text
False
True
```

Avec `double`, 0,1 + 0,2 ne vaut pas exactement 0,3. Le type `decimal` représente exactement les nombres décimaux : **utilisez `decimal` pour les montants d'argent**.

**Le dépassement de capacité.** Un `int` a une valeur maximale, `int.MaxValue` :

```csharp
int max = int.MaxValue;
Console.WriteLine(max);
max = max + 1;
Console.WriteLine(max);
```

```text
2147483647
-2147483648
```

Par défaut, le dépassement ne provoque pas d'erreur : la valeur « fait le tour » et devient négative. Pour de grandes valeurs, utilisez `long`.

Notez aussi que les booléens s'affichent `True` et `False`, avec une majuscule.

## À retenir

- Une variable a un type fixé : `int`, `double`, `decimal`, `bool`, `char`, `string`…
- `var` déduit le type, `const` déclare une valeur non modifiable.
- La division de deux `int` donne un `int` ; `%` donne le reste.
- `(int)` tronque ; `Math.Round` pratique l'arrondi bancaire par défaut.
- `decimal` pour l'argent ; l'affichage des décimaux dépend de la culture du système.

## Exercices

### Exercice 1 — Minutes et secondes

Une vidéo dure `125` secondes. Affichez sa durée sous la forme `2 min 5 s` en utilisant `/` et `%`.

```solution-csharp
int duree = 125;
int minutes = duree / 60;
int secondes = duree % 60;
Console.WriteLine(minutes + " min " + secondes + " s");
```

```text
2 min 5 s
```

### Exercice 2 — Prédisez

Qu'affiche chacune de ces lignes ?

```csharp
Console.WriteLine(7 / 2);
Console.WriteLine(7 % 2);
Console.WriteLine((int)9.99);
Console.WriteLine(10 / 4 * 4);
```

```solution-text
3      (division entière)
1      (reste de 7 divisé par 2)
9      (le cast tronque)
8      (10 / 4 donne 2, puis 2 * 4 donne 8)
```

### Exercice 3 — Le bon type

Quel type choisiriez-vous pour : le nombre d'élèves d'une classe, le prix d'un article, la réponse à « l'utilisateur est-il connecté ? », la population mondiale, la première lettre d'un nom ?

```solution-text
Nombre d'élèves : int.
Prix d'un article : decimal (montant exact).
Utilisateur connecté : bool.
Population mondiale : long (plus de 8 milliards dépasse la capacité d'un int).
Première lettre : char.
```
"""

M1_L3 = r"""
## Les chaînes de caractères

Une **chaîne** (`string`) est une suite de caractères entre guillemets doubles. Elle propose de nombreuses propriétés et méthodes :

```csharp
string prenom = "Karim";
Console.WriteLine(prenom.Length);
Console.WriteLine(prenom.ToUpper());
Console.WriteLine(prenom.ToLower());
Console.WriteLine(prenom[0]);
```

```text
5
KARIM
karim
K
```

- `Length` donne le nombre de caractères (c'est une **propriété** : pas de parenthèses) ;
- `ToUpper()` et `ToLower()` changent la casse (ce sont des **méthodes** : parenthèses obligatoires) ;
- `prenom[0]` donne le premier caractère, de type `char` : les positions commencent **à 0**.

## Insérer des valeurs : l'interpolation

Concaténer avec `+` devient vite illisible. Préférez l'**interpolation** : on place un `$` devant la chaîne, et chaque expression entre accolades `{ }` est remplacée par sa valeur.

```csharp
string nom = "Emma";
int age = 24;
Console.WriteLine($"{nom} a {age} ans.");
Console.WriteLine($"Dans 5 ans, {nom} aura {age + 5} ans.");
Console.WriteLine($"Commande n°{7:D3}");
```

```text
Emma a 24 ans.
Dans 5 ans, Emma aura 29 ans.
Commande n°007
```

Après un deux-points, on peut préciser un **format** : `D3` complète un entier avec des zéros sur trois chiffres. D'autres formats existent pour les décimaux (`F2` : deux décimales) ou les montants ; leur rendu dépend de la culture du système.

## Le piège de `+` avec du texte

Dès qu'un côté de `+` est une chaîne, l'opérateur **concatène** :

```csharp
Console.WriteLine("Total : " + 2 + 3);
Console.WriteLine("Total : " + (2 + 3));
Console.WriteLine($"Total : {2 + 3}");
```

```text
Total : 23
Total : 5
Total : 5
```

La première ligne s'évalue de gauche à droite : `"Total : " + 2` donne `"Total : 2"`, puis on y colle `3`. L'interpolation évite ce piège.

## Méthodes utiles

```csharp
string phrase = "  Apprendre C#  ";
Console.WriteLine(phrase.Trim());
Console.WriteLine(phrase.Contains("C#"));
Console.WriteLine("Bonjour".Substring(0, 3));
Console.WriteLine("Bonjour".Replace("jour", "soir"));
Console.WriteLine("Bonjour".IndexOf("j"));
Console.WriteLine("rapport.pdf".EndsWith(".pdf"));
```

```text
Apprendre C#
True
Bon
Bonsoir
3
True
```

| Méthode | Rôle |
|---|---|
| `Trim()` | supprime les espaces au début et à la fin |
| `Contains(x)` | indique si le texte contient `x` |
| `StartsWith(x)` / `EndsWith(x)` | teste le début / la fin |
| `Substring(debut, longueur)` | extrait une partie |
| `Replace(a, b)` | remplace toutes les occurrences de `a` par `b` |
| `IndexOf(x)` | position de la première occurrence (`-1` si absente) |
| `Split(sep)` | découpe en tableau de chaînes |

Pour découper puis réassembler :

```csharp
string ligne = "rouge,vert,bleu";
string[] couleurs = ligne.Split(',');
Console.WriteLine(couleurs.Length);
Console.WriteLine(couleurs[1]);
Console.WriteLine(string.Join(" | ", couleurs));
```

```text
3
vert
rouge | vert | bleu
```

`string[]` est un **tableau** de chaînes (module 2) ; `string.Join` assemble ses éléments avec un séparateur.

## Les chaînes sont immuables

Une chaîne ne peut **jamais être modifiée** : les méthodes renvoient une **nouvelle** chaîne.

```csharp
string ville = "paris";
ville.ToUpper();               // résultat perdu : ville n'a pas changé
Console.WriteLine(ville);
ville = ville.ToUpper();       // on conserve le résultat
Console.WriteLine(ville);
```

```text
paris
PARIS
```

## Caractères spéciaux

À l'intérieur d'une chaîne, la barre oblique inverse `\` introduit une **séquence d'échappement** : `\n` (retour à la ligne), `\t` (tabulation), `\"` (guillemet), `\\` (barre oblique inverse). Une chaîne **verbatim**, préfixée par `@`, ignore les échappements : pratique pour les chemins Windows.

```csharp
Console.WriteLine("Ligne 1\nLigne 2");
Console.WriteLine("Il a dit : \"Bonjour\"");
Console.WriteLine(@"C:\Temp\notes.txt");
```

```text
Ligne 1
Ligne 2
Il a dit : "Bonjour"
C:\Temp\notes.txt
```

## Comparer des chaînes

En C#, `==` compare le **contenu** de deux chaînes. La comparaison respecte les majuscules ; pour l'ignorer, utilisez `string.Equals` avec une option :

```csharp
string saisie = "OUI";
Console.WriteLine(saisie == "oui");
Console.WriteLine(string.Equals(saisie, "oui", StringComparison.OrdinalIgnoreCase));
```

```text
False
True
```

## Lire une saisie au clavier

`Console.ReadLine()` attend que l'utilisateur tape une ligne et appuie sur Entrée. Elle renvoie une `string?` : le `?` signale qu'elle peut renvoyer `null` (absence de valeur), par exemple si l'entrée est fermée. L'opérateur `??` fournit une valeur de remplacement :

```csharp
Console.Write("Votre prénom : ");
string prenom = Console.ReadLine() ?? "";
Console.WriteLine($"Bienvenue, {prenom} !");
```

Une saisie est **toujours du texte**. Pour obtenir un nombre, il faut la convertir :

- `int.Parse(texte)` convertit, mais **provoque une erreur** si le texte n'est pas un entier valide ;
- `int.TryParse(texte, out int nombre)` **tente** la conversion et renvoie `true` ou `false`, sans erreur.

```csharp
Console.Write("Votre âge : ");
string? saisie = Console.ReadLine();
if (int.TryParse(saisie, out int age))
{
    Console.WriteLine($"Dans 10 ans, vous aurez {age + 10} ans.");
}
else
{
    Console.WriteLine("Ce n'est pas un nombre entier.");
}
```

Si l'utilisateur tape `30`, le programme affiche `Dans 10 ans, vous aurez 40 ans.` ; s'il tape `trente`, il affiche le message d'erreur. Le `if` sera détaillé au module 2 ; retenez dès maintenant le réflexe **`TryParse` pour toute saisie utilisateur**.

## À retenir

- `Length`, `ToUpper()`, `Trim()`, `Contains()`, `Substring()`, `Replace()`, `Split()`, `string.Join()`.
- Les positions commencent à **0** ; une chaîne est **immuable**.
- Interpolation : `$"Bonjour {prenom}"`, avec formats optionnels (`{n:D3}`).
- `"a" + 2 + 3` donne `"a23"` : attention à l'ordre d'évaluation.
- `Console.ReadLine()` renvoie du texte (ou `null`) ; convertissez avec `int.TryParse`.

## Exercices

### Exercice 1 — Initiales

Avec `string prenom = "sofia";` et `string nom = "rossi";`, affichez les initiales en majuscules : `SR`.

```solution-csharp
string prenom = "sofia";
string nom = "rossi";
string initiales = $"{prenom[0]}{nom[0]}".ToUpper();
Console.WriteLine(initiales);
```

```text
SR
```

### Exercice 2 — Nettoyer une saisie

Un utilisateur a saisi `"  Marie.DUPONT@Exemple.fr "`. Affichez l'adresse sans espaces et en minuscules, puis indiquez si elle se termine par `@exemple.fr`.

```solution-csharp
string saisie = "  Marie.DUPONT@Exemple.fr ";
string email = saisie.Trim().ToLower();
Console.WriteLine(email);
Console.WriteLine(email.EndsWith("@exemple.fr"));
```

```text
marie.dupont@exemple.fr
True
```

### Exercice 3 — Corrigez l'affichage

Ce code affiche `Panier : 155` au lieu de `Panier : 20`. Corrigez-le.

```csharp
int livres = 15;
int stylos = 5;
Console.WriteLine("Panier : " + livres + stylos);
```

```solution-csharp
int livres = 15;
int stylos = 5;
Console.WriteLine($"Panier : {livres + stylos}");
```

```text
Panier : 20
```
"""

# ---------------------------------------------------------------------------
# Module 2 — Conditions, boucles et méthodes
# ---------------------------------------------------------------------------
M2_L1 = r"""
## Prendre une décision : `if`

```csharp
int note = 14;
if (note >= 10)
{
    Console.WriteLine("Module validé");
}
else
{
    Console.WriteLine("Module à repasser");
}
```

```text
Module validé
```

- la condition s'écrit **entre parenthèses** et doit être un `bool` ;
- le bloc à exécuter se place **entre accolades** ;
- le `else` est facultatif.

Plusieurs cas s'enchaînent avec `else if` ; **le premier cas vrai l'emporte**, les suivants ne sont pas testés :

```csharp
int note = 17;
if (note >= 16)
{
    Console.WriteLine("Très bien");
}
else if (note >= 10)
{
    Console.WriteLine("Validé");
}
else
{
    Console.WriteLine("À retravailler");
}
```

```text
Très bien
```

> Sans accolades, seule la **première** instruction dépend du `if`. Écrivez toujours les accolades : c'est plus sûr et plus lisible.

## Les opérateurs de comparaison

| Opérateur | Signification |
|---|---|
| `==` | égal |
| `!=` | différent |
| `<`, `<=` | inférieur, inférieur ou égal |
| `>`, `>=` | supérieur, supérieur ou égal |

Contrairement à d'autres langages, C# refuse `if (note = 10)` : une affectation n'est pas un booléen, et le compilateur signale l'erreur. Le typage statique vous protège ici d'une faute de frappe classique.

## Combiner des conditions

- `&&` (ET) : les deux conditions doivent être vraies ;
- `||` (OU) : au moins une des deux ;
- `!` (NON) : inverse la condition.

```csharp
int age = 20;
bool aUnBillet = true;
if (age >= 18 && aUnBillet)
{
    Console.WriteLine("Entrée autorisée");
}
if (!aUnBillet || age < 18)
{
    Console.WriteLine("Entrée refusée");
}
```

```text
Entrée autorisée
```

`&&` et `||` sont **paresseux** (évaluation « en court-circuit ») : si le résultat est connu après la première condition, la seconde n'est pas évaluée. On s'en sert pour éviter une erreur : `if (texte != null && texte.Length > 0)`.

## L'opérateur ternaire

Pour choisir entre deux valeurs, la forme `condition ? valeurSiVrai : valeurSiFaux` est compacte :

```csharp
int stock = 0;
string message = stock > 0 ? "En stock" : "Rupture de stock";
Console.WriteLine(message);
```

```text
Rupture de stock
```

## Plusieurs cas précis : `switch`

Quand une même valeur est comparée à plusieurs constantes, l'instruction `switch` est plus lisible :

```csharp
string jour = "samedi";
switch (jour)
{
    case "samedi":
    case "dimanche":
        Console.WriteLine("Week-end");
        break;
    case "mercredi":
        Console.WriteLine("Milieu de semaine");
        break;
    default:
        Console.WriteLine("Jour ouvré");
        break;
}
```

```text
Week-end
```

- plusieurs `case` empilés partagent le même bloc ;
- chaque bloc se termine par `break` : en C#, il est **interdit** de « tomber » d'un cas dans le suivant, le compilateur le refuse ;
- `default` traite toutes les autres valeurs.

## L'expression `switch`

Depuis les versions récentes de C#, l'**expression `switch`** calcule directement une valeur. Elle accepte des **motifs** (*patterns*) comme `>= 16` :

```csharp
int note = 12;
string mention = note switch
{
    >= 16 => "Très bien",
    >= 14 => "Bien",
    >= 12 => "Assez bien",
    >= 10 => "Passable",
    _ => "Insuffisant"
};
Console.WriteLine(mention);
```

```text
Assez bien
```

- chaque branche s'écrit `motif => valeur` ;
- les branches sont testées **dans l'ordre** ;
- `_` est le cas par défaut (« n'importe quelle autre valeur ») ;
- l'expression se termine par un point-virgule, après l'accolade fermante.

Les motifs se combinent aussi dans un `if` avec `is`, `and`, `or` et `not` :

```csharp
int heure = 14;
if (heure is >= 12 and < 14)
{
    Console.WriteLine("Pause déjeuner");
}
else
{
    Console.WriteLine("Heures de travail");
}
```

```text
Heures de travail
```

14 n'est pas strictement inférieur à 14 : la première condition est fausse.

## Conditions imbriquées ou combinées ?

Un `if` peut en contenir un autre, mais au-delà de deux niveaux le code devient difficile à suivre. Comparez :

```csharp
int age = 25;
bool estMembre = true;

// Version imbriquée
if (age >= 18)
{
    if (estMembre)
    {
        Console.WriteLine("Tarif membre adulte");
    }
}

// Version combinée, équivalente et plus lisible
if (age >= 18 && estMembre)
{
    Console.WriteLine("Tarif membre adulte");
}
```

```text
Tarif membre adulte
Tarif membre adulte
```

Une autre technique utile dans les méthodes (module 2, leçon 3) est la **sortie anticipée** : on traite d'abord les cas invalides avec un `return`, puis le cas normal sans imbrication.

## À retenir

- `if (condition) { … } else if (…) { … } else { … }` ; toujours des accolades.
- Comparaisons : `==`, `!=`, `<`, `<=`, `>`, `>=` ; logique : `&&`, `||`, `!`.
- `condition ? a : b` choisit une valeur.
- `switch` : un `break` par cas, pas de « chute » d'un cas à l'autre.
- L'expression `switch` avec motifs (`>= 16 =>`, `_ =>`) calcule une valeur de façon lisible.

## Exercices

### Exercice 1 — Tarif du cinéma

Un billet coûte 12 €, et 8 € pour les moins de 18 ans et les plus de 65 ans. Avec `int age = 70;`, affichez le prix.

```solution-csharp
int age = 70;
int prix;
if (age < 18 || age > 65)
{
    prix = 8;
}
else
{
    prix = 12;
}
Console.WriteLine($"Prix : {prix} €");
```

```text
Prix : 8 €
```

### Exercice 2 — Saison

Avec une expression `switch`, affichez la saison correspondant à un numéro de mois (`12`, `1`, `2` : hiver ; `3` à `5` : printemps ; `6` à `8` : été ; `9` à `11` : automne ; sinon `Mois invalide`). Testez avec `int mois = 4;`.

```solution-csharp
int mois = 4;
string saison = mois switch
{
    12 or 1 or 2 => "Hiver",
    >= 3 and <= 5 => "Printemps",
    >= 6 and <= 8 => "Été",
    >= 9 and <= 11 => "Automne",
    _ => "Mois invalide"
};
Console.WriteLine(saison);
```

```text
Printemps
```

### Exercice 3 — Prédisez

Qu'affiche ce programme ?

```csharp
int x = 5;
int zero = 0;
bool a = x > 3 && x < 10;
bool b = x == 5 || x / zero == 1;
Console.WriteLine(a);
Console.WriteLine(b);
Console.WriteLine(x % 2 == 0 ? "pair" : "impair");
```

```solution-text
True
True
impair
Pour b : x == 5 est vrai, donc || n'évalue pas la seconde condition (court-circuit) ; la division par zéro n'est jamais exécutée.
```
"""

M2_L2 = r"""
## Les tableaux

Avant de répéter des instructions, il faut souvent **stocker plusieurs valeurs**. Un **tableau** (*array*) contient un nombre fixe d'éléments du même type :

```csharp
int[] notes = { 12, 8, 15, 19 };
Console.WriteLine(notes.Length);
Console.WriteLine(notes[0]);
Console.WriteLine(notes[3]);
notes[1] = 10;               // modifier un élément
Console.WriteLine(notes[1]);
```

```text
4
12
19
10
```

- `int[]` signifie « tableau d'entiers » ;
- `Length` donne le nombre d'éléments ;
- les indices vont de `0` à `Length - 1`.

On peut aussi créer un tableau vide d'une taille donnée : `int[] scores = new int[5];` contient cinq `0` (la valeur par défaut des nombres).

Accéder à `notes[4]` dans un tableau de 4 éléments provoque, **à l'exécution**, une erreur `IndexOutOfRangeException`. Et attention : `Console.WriteLine(notes)` n'affiche pas le contenu mais le nom du type, `System.Int32[]`. Utilisez `string.Join(", ", notes)`.

## La boucle `for`

Une **boucle** répète un bloc d'instructions. La boucle `for` convient quand on connaît le nombre de répétitions :

```csharp
for (int i = 1; i <= 3; i++)
{
    Console.WriteLine($"Tour {i}");
}
```

```text
Tour 1
Tour 2
Tour 3
```

Les trois parties entre parenthèses :

1. `int i = 1` : **initialisation**, exécutée une seule fois ;
2. `i <= 3` : **condition**, testée avant chaque tour ;
3. `i++` : **mise à jour**, exécutée après chaque tour.

Pour parcourir un tableau par indice, on écrit `i < tableau.Length` (et non `<=`, qui irait une case trop loin) :

```csharp
string[] villes = { "Paris", "Lyon", "Lille" };
for (int i = 0; i < villes.Length; i++)
{
    Console.WriteLine($"{i + 1}. {villes[i]}");
}
```

```text
1. Paris
2. Lyon
3. Lille
```

## La boucle `foreach`

Quand l'indice ne sert à rien, `foreach` parcourt directement chaque élément. C'est la forme la plus lisible :

```csharp
int[] notes = { 12, 8, 15, 19, 10, 6 };
int somme = 0;
int validees = 0;
foreach (int note in notes)
{
    somme += note;
    if (note >= 10)
    {
        validees++;
    }
}
Console.WriteLine($"Somme : {somme}");
Console.WriteLine($"Notes validées : {validees} sur {notes.Length}");
```

```text
Somme : 70
Notes validées : 4 sur 6
```

La variable `somme`, qui part de 0 et grossit à chaque tour, s'appelle un **accumulateur**. `foreach` fonctionne aussi sur une chaîne : chaque élément est alors un `char`.

## La boucle `while`

`while` répète **tant que** la condition est vraie, sans nombre de tours fixé à l'avance :

```csharp
double capital = 1000;
int annees = 0;
while (capital < 1500)
{
    capital = capital * 1.1;
    annees++;
}
Console.WriteLine($"{annees} ans");
```

```text
5 ans
```

Avec 10 % d'intérêts par an, il faut 5 ans pour passer de 1 000 à plus de 1 500.

> Attention à la **boucle infinie** : si la condition ne devient jamais fausse, le programme ne s'arrête pas (`Ctrl + C` pour l'interrompre dans le terminal). Vérifiez que chaque tour fait progresser la condition.

## La boucle `do … while`

`do … while` teste la condition **après** le bloc : celui-ci s'exécute **au moins une fois**. C'est idéal pour redemander une saisie jusqu'à ce qu'elle soit valide :

```csharp
int nombre;
do
{
    Console.Write("Entrez un nombre entre 1 et 10 : ");
}
while (!int.TryParse(Console.ReadLine(), out nombre) || nombre < 1 || nombre > 10);
Console.WriteLine($"Merci, vous avez choisi {nombre}.");
```

Tant que la saisie n'est pas un entier ou sort de l'intervalle, la question est reposée.

## Interrompre une boucle

- `break` sort immédiatement de la boucle ;
- `continue` passe directement au tour suivant.

```csharp
for (int i = 1; i <= 10; i++)
{
    if (i % 2 == 0)
    {
        continue;   // on saute les nombres pairs
    }
    if (i > 7)
    {
        break;      // on s'arrête après 7
    }
    Console.WriteLine(i);
}
```

```text
1
3
5
7
```

## Des boucles imbriquées

Une boucle peut en contenir une autre. Ici, une petite table de multiplication :

```csharp
for (int ligne = 1; ligne <= 3; ligne++)
{
    string texte = "";
    for (int colonne = 1; colonne <= 4; colonne++)
    {
        texte += $"{ligne * colonne}\t";
    }
    Console.WriteLine(texte.TrimEnd());
}
```

```text
1	2	3	4
2	4	6	8
3	6	9	12
```

Pour chaque tour de la boucle extérieure, la boucle intérieure fait tous ses tours. `\t` insère une tabulation ; `TrimEnd()` retire celle de fin de ligne.

## Quelle boucle choisir ?

| Situation | Boucle conseillée |
|---|---|
| Parcourir tous les éléments d'un tableau ou d'une liste | `foreach` |
| Besoin de l'indice, ou parcours partiel / à l'envers | `for` |
| Répéter tant qu'une condition reste vraie | `while` |
| Exécuter au moins une fois (menu, saisie à valider) | `do … while` |

Une limite de `foreach` : la variable de boucle est en **lecture seule**. Pour modifier les éléments d'un tableau, utilisez `for` :

```csharp
int[] prix = { 10, 20, 30 };
for (int i = 0; i < prix.Length; i++)
{
    prix[i] = prix[i] * 2;
}
Console.WriteLine(string.Join(", ", prix));
```

```text
20, 40, 60
```

## À retenir

- Tableau : `int[] t = { … };`, `t.Length`, indices de `0` à `Length - 1`.
- `for` pour un nombre de tours connu ; `i < t.Length` pour parcourir un tableau.
- `foreach (var element in collection)` pour parcourir sans indice.
- `while` teste avant, `do … while` après (au moins un passage).
- `break` sort de la boucle, `continue` passe au tour suivant ; gare aux boucles infinies.

## Exercices

### Exercice 1 — Table de 7

Affichez la table de 7, de `7 x 1 = 7` à `7 x 5 = 35`.

```solution-csharp
for (int i = 1; i <= 5; i++)
{
    Console.WriteLine($"7 x {i} = {7 * i}");
}
```

```text
7 x 1 = 7
7 x 2 = 14
7 x 3 = 21
7 x 4 = 28
7 x 5 = 35
```

### Exercice 2 — Minimum et jours chauds

Avec `int[] temperatures = { 18, 22, 25, 19, 30, 27 };`, affichez la température minimale et le nombre de jours à 25 °C ou plus.

```solution-csharp
int[] temperatures = { 18, 22, 25, 19, 30, 27 };
int minimum = temperatures[0];
int joursChauds = 0;
foreach (int t in temperatures)
{
    if (t < minimum)
    {
        minimum = t;
    }
    if (t >= 25)
    {
        joursChauds++;
    }
}
Console.WriteLine($"Minimum : {minimum}");
Console.WriteLine($"Jours chauds : {joursChauds}");
```

```text
Minimum : 18
Jours chauds : 3
```

### Exercice 3 — Compter les voyelles

Comptez les voyelles (a, e, i, o, u, y) du mot `"programmation"` avec `foreach`.

```solution-csharp
string mot = "programmation";
int voyelles = 0;
foreach (char lettre in mot)
{
    if ("aeiouy".Contains(lettre))
    {
        voyelles++;
    }
}
Console.WriteLine(voyelles);
```

```text
5
```
"""

M2_L3 = r"""
## Pourquoi des méthodes ?

Une **méthode** regroupe des instructions sous un nom, pour les réutiliser. Elle évite les copier-coller et découpe un programme en petites étapes faciles à comprendre et à tester. En C#, on parle de « méthode » plutôt que de « fonction », car elles appartiennent en général à une classe (module 3).

Avec les instructions de premier niveau, on peut déclarer des méthodes directement dans `Program.cs` : ce sont des **fonctions locales**. On les place en général **à la fin** du fichier ; on peut les appeler avant leur déclaration.

```csharp
DireBonjour("Amina");
DireBonjour("Lucas");

void DireBonjour(string prenom)
{
    Console.WriteLine($"Bonjour {prenom} !");
}
```

```text
Bonjour Amina !
Bonjour Lucas !
```

- `void` indique que la méthode **ne renvoie rien** ;
- `string prenom` est un **paramètre** : son type est obligatoire ;
- `DireBonjour("Amina")` est un **appel** ; `"Amina"` est l'**argument**.

## Renvoyer un résultat : `return`

Une méthode peut **calculer** une valeur et la renvoyer. Son type de retour remplace alors `void` :

```csharp
int Carre(int n)
{
    return n * n;
}

int resultat = Carre(4);
Console.WriteLine(resultat);
Console.WriteLine(Carre(3) + Carre(4));
```

```text
16
25
```

`return` **termine** immédiatement la méthode. Le compilateur vérifie que **tous les chemins** renvoient une valeur du bon type : oublier un `return` dans un `else` provoque une erreur de compilation.

Pour une méthode d'une seule expression, la syntaxe **`=>`** (*expression-bodied*) est plus courte :

```csharp
bool EstPair(int n) => n % 2 == 0;

Console.WriteLine(EstPair(10));
Console.WriteLine(EstPair(7));
```

```text
True
False
```

> Distinguez **afficher** (`Console.WriteLine`) et **renvoyer** (`return`). Une méthode qui renvoie un résultat se réutilise dans d'autres calculs ; une méthode qui se contente d'afficher, non.

## Paramètres optionnels et arguments nommés

Un paramètre peut avoir une **valeur par défaut** ; il devient alors facultatif. À l'appel, on peut aussi **nommer** les arguments pour plus de clarté :

```csharp
string Saluer(string prenom = "visiteur", string formule = "Bonjour")
{
    return $"{formule}, {prenom} !";
}

Console.WriteLine(Saluer());
Console.WriteLine(Saluer("Sofia"));
Console.WriteLine(Saluer(formule: "Bonsoir", prenom: "Karim"));
```

```text
Bonjour, visiteur !
Bonjour, Sofia !
Bonsoir, Karim !
```

Les paramètres optionnels se placent **après** les paramètres obligatoires.

## Passage par valeur

Par défaut, une méthode reçoit une **copie** de la valeur d'un `int`, d'un `double` ou d'un `bool` : la modifier dans la méthode ne change pas la variable d'origine.

```csharp
int x = 5;
AjouterDix(x);
Console.WriteLine(x);

void AjouterDix(int n)
{
    n += 10;   // modifie la copie seulement
}
```

```text
5
```

Pour qu'une méthode **produise** un résultat dans une variable de l'appelant, C# propose `out` — vous l'avez déjà utilisé avec `int.TryParse`. La méthode doit obligatoirement affecter un paramètre `out` :

```csharp
bool Diviser(int a, int b, out int quotient)
{
    if (b == 0)
    {
        quotient = 0;
        return false;
    }
    quotient = a / b;
    return true;
}

if (Diviser(17, 5, out int q))
{
    Console.WriteLine($"Quotient : {q}");
}
if (!Diviser(4, 0, out _))
{
    Console.WriteLine("Division impossible");
}
```

```text
Quotient : 3
Division impossible
```

`out _` signifie « je n'ai pas besoin de cette valeur ». Le mot-clé `ref` permet, lui, de modifier une variable existante ; il est plus rare, préférez renvoyer un résultat.

## La surcharge

Plusieurs méthodes peuvent porter **le même nom** si leurs paramètres diffèrent (nombre ou types) : c'est la **surcharge** (*overloading*). Le compilateur choisit la bonne version selon les arguments. `Console.WriteLine` en est un exemple : il existe une version pour `int`, pour `string`, pour `bool`…

Les fonctions locales ne peuvent pas être surchargées : on place donc ces méthodes dans une **classe statique**, déclarée **après** les instructions de premier niveau (le compilateur l'exige).

```csharp
Console.WriteLine(Outils.Max(3, 9));
Console.WriteLine(Outils.Max(3, 9, 5));

static class Outils
{
    public static int Max(int a, int b)
    {
        return a > b ? a : b;
    }

    public static int Max(int a, int b, int c)
    {
        return Max(Max(a, b), c);
    }
}
```

```text
9
9
```

- `static` : la méthode s'appelle sur la classe (`Outils.Max`), sans créer d'objet ;
- `public` : elle est accessible depuis l'extérieur de la classe (module 3).

## Une méthode qui s'appelle elle-même

Une méthode **récursive** s'appelle elle-même sur un problème plus petit, jusqu'à un **cas de base** :

```csharp
long Factorielle(int n)
{
    if (n <= 1)
    {
        return 1;            // cas de base
    }
    return n * Factorielle(n - 1);
}

Console.WriteLine(Factorielle(5));
```

```text
120
```

5! = 5 × 4 × 3 × 2 × 1 = 120. Sans cas de base, la méthode s'appellerait indéfiniment jusqu'à un plantage (`StackOverflowException`). Une boucle est souvent plus simple : n'utilisez la récursivité que si elle clarifie le code.

## Bien découper un programme

- une méthode = **une tâche**, avec un nom au verbe d'action en PascalCase : `CalculerTotal`, `AfficherMenu` ;
- une méthode courte (quelques lignes à quelques dizaines) ;
- les variables déclarées dans une méthode n'existent **que dans cette méthode** (leur **portée**).

## À retenir

- `TypeRetour Nom(type parametre) { … return valeur; }` ; `void` si rien n'est renvoyé.
- `=>` pour une méthode d'une seule expression.
- Paramètres optionnels (`= valeur`) et arguments nommés (`nom: valeur`).
- Les valeurs simples sont passées **par copie** ; `out` permet de produire un résultat supplémentaire.
- Surcharge : même nom, paramètres différents (dans une classe) ; types déclarés après les instructions de premier niveau.

## Exercices

### Exercice 1 — Moyenne d'un tableau

Écrivez une méthode `Somme(int[] valeurs)` qui renvoie la somme des éléments, puis affichez la somme de `{ 4, 8, 15, 16, 23, 42 }`.

```solution-csharp
int[] nombres = { 4, 8, 15, 16, 23, 42 };
Console.WriteLine(Somme(nombres));

int Somme(int[] valeurs)
{
    int total = 0;
    foreach (int v in valeurs)
    {
        total += v;
    }
    return total;
}
```

```text
108
```

### Exercice 2 — Mention

Écrivez une méthode `Mention(int note)` qui renvoie `"Refusé"` sous 10, `"Admis"` de 10 à 15 et `"Félicitations"` à partir de 16. Affichez le résultat pour 8, 12 et 18.

```solution-csharp
Console.WriteLine(Mention(8));
Console.WriteLine(Mention(12));
Console.WriteLine(Mention(18));

string Mention(int note) => note switch
{
    < 10 => "Refusé",
    < 16 => "Admis",
    _ => "Félicitations"
};
```

```text
Refusé
Admis
Félicitations
```

### Exercice 3 — Compteur de lettres

Écrivez une méthode `CompterLettre(string texte, char lettre)` qui renvoie le nombre d'occurrences de `lettre`. Testez avec `"banane"` et `'a'`, puis `"banane"` et `'n'`.

```solution-csharp
Console.WriteLine(CompterLettre("banane", 'a'));
Console.WriteLine(CompterLettre("banane", 'n'));

int CompterLettre(string texte, char lettre)
{
    int compteur = 0;
    foreach (char c in texte)
    {
        if (c == lettre)
        {
            compteur++;
        }
    }
    return compteur;
}
```

```text
2
2
```
"""

QUIZ_M1 = [
    ("single", "Quel outil faut-il installer pour créer et compiler des programmes C# ?", None,
     ["Le runtime .NET seul", "Le SDK .NET", "Un navigateur web récent", "NuGet"], [1],
     "Le SDK contient le compilateur, la commande dotnet et les modèles de projets. Le runtime seul permet d'exécuter un programme, pas de le créer."),
    ("single", "Quelle commande compile puis exécute le projet du dossier courant ?", None,
     ["dotnet new", "dotnet build --open", "dotnet run", "dotnet start"], [2],
     "dotnet run compile le projet si nécessaire, puis lance le programme. dotnet new sert à créer un projet."),
    ("single", "Qu'affiche ce programme ?", "Console.Write(\"Bon\");\nConsole.WriteLine(\"jour\");\nConsole.WriteLine(\"!\");",
     ["Bon, jour et ! sur trois lignes", "Bonjour sur une ligne, puis ! sur la ligne suivante", "Bonjour! sur une seule ligne", "Bon jour ! sur une seule ligne"], [1],
     "Write n'ajoute pas de retour à la ligne : « Bon » et « jour » sont accolés. WriteLine(\"jour\") passe ensuite à la ligne avant « ! »."),
    ("single", "Que vaut 17 / 5 lorsque les deux nombres sont des int ?", None,
     ["3,4", "3", "4", "2"], [1],
     "La division de deux entiers donne un entier : la partie décimale est supprimée. 17 / 5 vaut donc 3 (et 17 % 5 vaut 2)."),
    ("single", "Quel type choisir pour stocker un montant financier exact ?", None,
     ["double", "float", "int", "decimal"], [3],
     "decimal représente exactement les nombres décimaux, contrairement à double et float qui sont approchés (0.1 + 0.2 != 0.3)."),
    ("multiple", "Quelles affirmations sur var sont exactes ?", None,
     ["Le compilateur déduit le type à partir de la valeur initiale.", "Une variable déclarée avec var peut changer de type plus tard.", "var ville = \"Lyon\"; déclare une string.", "var est un simple raccourci d'écriture : le typage reste statique."], [0, 2, 3],
     "var laisse le compilateur déduire le type, mais ce type est ensuite fixé : on ne peut pas affecter un int à une variable déduite comme string."),
    ("single", "Qu'affiche Console.WriteLine(\"Total : \" + 2 + 3); ?", None,
     ["Total : 5", "Total : 23", "Une erreur de compilation", "Total : 2 3"], [1],
     "L'expression s'évalue de gauche à droite : \"Total : \" + 2 donne une chaîne, à laquelle on colle 3. Il faut des parenthèses ou l'interpolation pour additionner."),
    ("single", "Pourquoi préférer int.TryParse à int.Parse pour une saisie utilisateur ?", None,
     ["TryParse est plus rapide", "TryParse accepte les nombres décimaux", "TryParse ne provoque pas d'erreur si le texte n'est pas un entier valide", "Parse n'existe pas pour int"], [2],
     "int.Parse lève une exception sur une saisie invalide ; TryParse renvoie simplement false, ce qui permet de redemander la valeur."),
    ("single", "Que vaut \"Bonjour\".Substring(3, 4) ?", None,
     ["\"jour\"", "\"Bonj\"", "\"njou\"", "\"our\""], [0],
     "Substring(debut, longueur) extrait 4 caractères à partir de la position 3 (en comptant depuis 0) : j, o, u, r."),
    ("true_false", "Dans Program.cs, des instructions de premier niveau peuvent être suivies de déclarations de classes, mais pas l'inverse.", None,
     ["Vrai", "Faux"], [0],
     "Le compilateur exige que les instructions de premier niveau précèdent les déclarations de types (classes, enums…) dans le fichier."),
]

QUIZ_M2 = [
    ("single", "Qu'affiche ce code ?", "int note = 12;\nif (note >= 16) { Console.WriteLine(\"A\"); }\nelse if (note >= 10) { Console.WriteLine(\"B\"); }\nelse if (note >= 12) { Console.WriteLine(\"C\"); }\nelse { Console.WriteLine(\"D\"); }",
     ["A", "B", "C", "B puis C"], [1],
     "Le premier cas vrai l'emporte : 12 >= 10 est vrai, « B » s'affiche et les cas suivants ne sont pas testés."),
    ("single", "Que se passe-t-il si l'on oublie le break à la fin d'un case contenant des instructions ?", None,
     ["L'exécution continue dans le case suivant", "Le compilateur signale une erreur", "Le default est exécuté", "Le programme boucle indéfiniment"], [1],
     "En C#, il est interdit de « tomber » d'un cas dans le suivant : le compilateur refuse le code. Seuls des case vides peuvent être empilés."),
    ("single", "Que vaut mention ?", "int note = 15;\nstring mention = note switch\n{\n    >= 16 => \"TB\",\n    >= 14 => \"B\",\n    >= 10 => \"P\",\n    _ => \"I\"\n};",
     ["\"TB\"", "\"P\"", "\"I\"", "\"B\""], [3],
     "Les branches sont testées dans l'ordre : 15 >= 16 est faux, 15 >= 14 est vrai, la valeur est \"B\"."),
    ("multiple", "Quelles conditions sont vraies avec int x = 7; ?", None,
     ["x > 5 && x < 10", "x % 2 == 0", "x == 7 || x == 8", "!(x > 10)"], [0, 2, 3],
     "7 est compris entre 5 et 10, vaut 7, et n'est pas supérieur à 10. En revanche 7 % 2 vaut 1 : 7 est impair."),
    ("single", "Combien de fois cette boucle affiche-t-elle un message ?", "for (int i = 0; i < 4; i++)\n{\n    Console.WriteLine(i);\n}",
     ["3", "4", "5", "Une infinité"], [1],
     "i prend les valeurs 0, 1, 2 et 3 : quatre affichages. Quand i vaut 4, la condition i < 4 est fausse et la boucle s'arrête."),
    ("single", "Quelle boucle exécute son bloc au moins une fois, même si la condition est fausse dès le départ ?", None,
     ["for", "while", "foreach", "do … while"], [3],
     "do … while teste la condition après le bloc : celui-ci s'exécute toujours au moins une fois."),
    ("single", "Que provoque l'accès notes[3] si notes contient 3 éléments ?", None,
     ["Il renvoie 0", "Il renvoie le dernier élément", "Une erreur IndexOutOfRangeException à l'exécution", "Il agrandit le tableau"], [2],
     "Les indices valides vont de 0 à Length - 1, soit 0 à 2. L'indice 3 provoque une IndexOutOfRangeException."),
    ("single", "Qu'affiche ce programme ?", "int x = 5;\nModifier(x);\nConsole.WriteLine(x);\n\nvoid Modifier(int n)\n{\n    n = 100;\n}",
     ["100", "5", "0", "Une erreur de compilation"], [1],
     "Un int est passé par valeur : la méthode modifie une copie, la variable x de l'appelant garde la valeur 5."),
    ("multiple", "Quelles déclarations de méthodes sont valides ?", None,
     ["int Double(int n) => n * 2;", "void Afficher(string texte) { Console.WriteLine(texte); }", "Carre(int n) { return n * n; }", "string Saluer(string nom = \"vous\") => $\"Bonjour {nom}\";"], [0, 1, 3],
     "Une méthode doit déclarer son type de retour (ou void) : Carre(int n) sans type de retour ne compile pas. Les trois autres sont correctes."),
    ("true_false", "Deux méthodes d'une même classe peuvent porter le même nom si leurs listes de paramètres sont différentes.", None,
     ["Vrai", "Faux"], [0],
     "C'est la surcharge : le compilateur choisit la bonne version selon le nombre et le type des arguments, comme pour Console.WriteLine."),
]

MODULES = [
    {
        "position": 1,
        "title": "Premiers pas avec C# et .NET",
        "description": "Installer .NET, écrire un premier programme, manipuler variables, types et chaînes de caractères.",
        "status": "published",
        "lessons": [
            ("decouvrir-csharp-dotnet", "Découvrir C# et .NET",
             "Le langage, la plateforme .NET, premier projet et instructions de premier niveau.", M1_L1, 40),
            ("variables-types", "Variables et types",
             "int, double, decimal, bool, var, const, opérateurs et conversions.", M1_L2, 45),
            ("chaines-console", "Le texte et la console",
             "Méthodes des chaînes, interpolation, saisie au clavier et conversions.", M1_L3, 45),
        ],
        "quiz": ("Quiz — Premiers pas avec C# et .NET", QUIZ_M1),
    },
    {
        "position": 2,
        "title": "Conditions, boucles et méthodes",
        "description": "Prendre des décisions, répéter des instructions, utiliser des tableaux et découper un programme en méthodes.",
        "status": "published",
        "lessons": [
            ("conditions", "Les conditions",
             "if, else, opérateurs logiques, ternaire, switch et expression switch.", M2_L1, 45),
            ("tableaux-boucles", "Tableaux et boucles",
             "Tableaux, for, foreach, while, do … while, break et continue.", M2_L2, 45),
            ("methodes", "Les méthodes",
             "Paramètres, valeur de retour, paramètres optionnels, out, surcharge et récursivité.", M2_L3, 45),
        ],
        "quiz": ("Quiz — Conditions, boucles et méthodes", QUIZ_M2),
    },
    {
        "position": 3,
        "title": "Classes et programmation orientée objet",
        "description": "Créer ses propres types : classes, propriétés, constructeurs, héritage, interfaces, enums et records.",
        "status": "published",
        "lessons": [
            ("classes-objets", "Classes et objets",
             "Champs, propriétés, constructeurs, méthodes et encapsulation.", _m35.M3_L1, 45),
            ("heritage-polymorphisme", "Héritage et polymorphisme",
             "Classes dérivées, base, virtual, override, classes abstraites.", _m35.M3_L2, 45),
            ("interfaces-enums-records", "Interfaces, enums et records",
             "Contrats avec les interfaces, énumérations, records et types valeur.", _m35.M3_L3, 45),
        ],
        "quiz": ("Quiz — Classes et programmation orientée objet", _m35.QUIZ_M3),
    },
    {
        "position": 4,
        "title": "Collections, LINQ et exceptions",
        "description": "Stocker des données avec List et Dictionary, les interroger avec LINQ et gérer les erreurs.",
        "status": "published",
        "lessons": [
            ("collections", "Les collections",
             "List<T>, Dictionary<TKey, TValue>, HashSet<T> et valeurs null.", _m35.M4_L1, 45),
            ("linq", "Interroger les données avec LINQ",
             "Expressions lambda, Where, Select, OrderBy, agrégats et GroupBy.", _m35.M4_L2, 45),
            ("exceptions", "Gérer les erreurs avec les exceptions",
             "try, catch, finally, throw et exceptions personnalisées.", _m35.M4_L3, 45),
        ],
        "quiz": ("Quiz — Collections, LINQ et exceptions", _m35.QUIZ_M4),
    },
    {
        "position": 5,
        "title": "Fichiers, asynchrone et mini-projet",
        "description": "Lire et écrire des fichiers, comprendre async/await, puis réaliser une application console complète.",
        "status": "published",
        "lessons": [
            ("fichiers", "Lire et écrire des fichiers",
             "File, Path, StreamReader et StreamWriter, format CSV simple.", _m35.M5_L1, 45),
            ("async-await", "La programmation asynchrone",
             "Task, async, await, Task.WhenAll et bonnes pratiques.", _m35.M5_L2, 45),
            ("mini-projet-taches", "Mini-projet : gestionnaire de tâches",
             "Une application console complète : classes, collections, LINQ, exceptions et fichiers.", _m35.M5_L3, 45),
        ],
        "quiz": ("Quiz — Fichiers, asynchrone et mini-projet", _m35.QUIZ_M5),
    },
]
