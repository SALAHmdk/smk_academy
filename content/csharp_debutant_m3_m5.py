"""Modules 3 à 5 de « C# pour débutants » (importé par content/csharp_debutant.py).

Le C# n'a pas pu être exécuté dans l'environnement de rédaction : les sorties ```text ne sont données
que lorsqu'elles sont certaines (entiers, texte, booléens ; aucun nombre décimal affiché).
"""

# ---------------------------------------------------------------------------
# Module 3 — Classes et programmation orientée objet
# ---------------------------------------------------------------------------
M3_L1 = r"""
## Classes et objets

Jusqu'ici, vous avez utilisé des types fournis par .NET : `int`, `string`, tableaux… La **programmation orientée objet** (POO) consiste à créer **vos propres types**, qui regroupent des **données** et les **actions** qui les manipulent.

- Une **classe** est un **plan** : elle décrit ce que contient et sait faire un type d'objet (par exemple « un compte bancaire »).
- Un **objet** (ou **instance**) est un exemplaire concret construit à partir de ce plan (le compte d'Amina, celui de Lucas…).

Avec les instructions de premier niveau, les classes se déclarent **après** le code principal, dans `Program.cs` ou, mieux, dans des fichiers séparés (`Personne.cs`, `CompteBancaire.cs`…) du même projet.

## Une première classe

```csharp
var p = new Personne();
p.Prenom = "Lucas";
p.Age = 30;
p.SePresenter();

class Personne
{
    public string Prenom = "";
    public int Age;

    public void SePresenter()
    {
        Console.WriteLine($"Je m'appelle {Prenom} et j'ai {Age} ans.");
    }
}
```

```text
Je m'appelle Lucas et j'ai 30 ans.
```

- `class Personne { … }` déclare la classe ;
- `Prenom` et `Age` sont des **champs** : les données de chaque objet ;
- `SePresenter` est une **méthode d'instance** : elle utilise les données de l'objet sur lequel on l'appelle ;
- `new Personne()` **crée** un objet ; le point `.` accède à ses membres ;
- `public` rend un membre accessible depuis l'extérieur de la classe.

Problème : rien n'empêche d'écrire `p.Age = -5;`. Des champs publics laissent n'importe quel code mettre l'objet dans un état incohérent.

## L'encapsulation et les propriétés

L'**encapsulation** consiste à **protéger** les données d'un objet : elles sont `private` (accessibles seulement à l'intérieur de la classe) et l'extérieur passe par des **propriétés** et des méthodes qui contrôlent les modifications.

Une **propriété** ressemble à un champ pour celui qui l'utilise, mais elle exécute du code pour lire (`get`) et écrire (`set`) :

```csharp
var stylo = new Produit();
stylo.Nom = "Stylo";
stylo.Stock = -3;
Console.WriteLine($"{stylo.Nom} : {stylo.Stock}");
stylo.Stock = 40;
Console.WriteLine($"{stylo.Nom} : {stylo.Stock}");

class Produit
{
    private int _stock;                       // champ privé

    public string Nom { get; set; } = "";     // propriété automatique

    public int Stock
    {
        get => _stock;
        set => _stock = value < 0 ? 0 : value;   // un stock n'est jamais négatif
    }
}
```

```text
Stylo : 0
Stylo : 40
```

- `{ get; set; }` est une **propriété automatique** : le compilateur crée le champ caché pour vous ;
- dans un `set`, le mot-clé `value` désigne la valeur affectée ;
- par convention, les champs privés commencent par `_` et les propriétés s'écrivent en PascalCase.

| Accès | Signification |
|---|---|
| `public` | accessible partout |
| `private` | accessible seulement dans la classe (valeur par défaut des membres) |
| `{ get; private set; }` | lisible partout, modifiable seulement par la classe |
| `{ get; }` | lecture seule, affectée dans le constructeur |

## Le constructeur

Un **constructeur** est une méthode spéciale, du même nom que la classe et sans type de retour, exécutée par `new`. Il garantit qu'un objet est **valide dès sa création** :

```csharp
var compte = new CompteBancaire("Amina Diallo", 100m);
compte.Deposer(50m);
bool ok = compte.Retirer(30m);
bool refuse = compte.Retirer(1000m);
Console.WriteLine(compte.Titulaire);
Console.WriteLine($"Solde : {compte.Solde} €");
Console.WriteLine($"{ok} {refuse}");

class CompteBancaire
{
    public string Titulaire { get; }
    public decimal Solde { get; private set; }

    public CompteBancaire(string titulaire, decimal soldeInitial)
    {
        Titulaire = titulaire;
        Solde = soldeInitial;
    }

    public void Deposer(decimal montant)
    {
        if (montant > 0)
        {
            Solde += montant;
        }
    }

    public bool Retirer(decimal montant)
    {
        if (montant <= 0 || montant > Solde)
        {
            return false;
        }
        Solde -= montant;
        return true;
    }
}
```

```text
Amina Diallo
Solde : 120 €
True False
```

Le solde ne peut changer **que** par `Deposer` et `Retirer`, qui vérifient les montants : `compte.Solde = 1000000m;` est refusé par le compilateur. C'est tout l'intérêt de l'encapsulation.

Le mot-clé `this` désigne l'objet courant. Il sert surtout quand un paramètre porte le même nom qu'un champ : `this.nom = nom;`.

## L'initialiseur d'objet

Quand une classe expose des propriétés modifiables, on peut les remplir dès la création, entre accolades :

```csharp
var cahier = new Produit { Nom = "Cahier", Stock = 12 };
Console.WriteLine($"{cahier.Nom} : {cahier.Stock}");

// Version abrégée de la classe Produit
class Produit
{
    public string Nom { get; set; } = "";
    public int Stock { get; set; }
}
```

```text
Cahier : 12
```

Pour une propriété qu'on veut pouvoir fixer à la création mais plus jamais ensuite, utilisez `{ get; init; }`.

## Redéfinir `ToString`

`Console.WriteLine(objet)` appelle la méthode `ToString()` de l'objet. Par défaut, elle renvoie le nom du type, ce qui n'est guère utile. On la **redéfinit** avec `override` (nous détaillerons ce mot-clé dans la leçon suivante) :

```csharp
var livre = new Livre { Titre = "Le Petit Prince", Pages = 96 };
Console.WriteLine(livre);

class Livre
{
    public string Titre { get; set; } = "";
    public int Pages { get; set; }

    public override string ToString() => $"{Titre} ({Pages} pages)";
}
```

```text
Le Petit Prince (96 pages)
```

## Les objets sont des références

Une variable de type classe ne contient pas l'objet lui-même, mais une **référence** vers lui. Copier la variable copie la référence : les deux variables désignent **le même objet**.

```csharp
var a = new Produit { Nom = "Gomme", Stock = 5 };
var b = a;            // b désigne le même objet que a
b.Stock = 99;
Console.WriteLine(a.Stock);

// Version abrégée de la classe Produit
class Produit
{
    public string Nom { get; set; } = "";
    public int Stock { get; set; }
}
```

```text
99
```

C'est une différence importante avec `int` ou `double`, qui sont copiés par valeur (module 2). Une variable de classe qui ne désigne aucun objet vaut `null` ; appeler une méthode dessus provoque une `NullReferenceException`.

## Les membres statiques

Un membre `static` appartient à la **classe**, pas à chaque objet. On l'utilise pour une donnée partagée ou un utilitaire :

```csharp
new Ticket();
new Ticket();
var t = new Ticket();
Console.WriteLine(t.Numero);
Console.WriteLine(Ticket.NombreEmis);

class Ticket
{
    public static int NombreEmis { get; private set; }
    public int Numero { get; }

    public Ticket()
    {
        NombreEmis++;
        Numero = NombreEmis;
    }
}
```

```text
3
3
```

`Math.Max` ou `Console.WriteLine` sont des méthodes statiques : on les appelle sur la classe, sans `new`.

## À retenir

- Une classe est un plan, un objet une instance créée avec `new`.
- Encapsulation : champs `private`, accès contrôlé par des propriétés et des méthodes.
- Propriétés : `{ get; set; }`, `{ get; private set; }`, `{ get; }`, `{ get; init; }`.
- Le constructeur rend l'objet valide dès sa création ; `override ToString()` personnalise l'affichage.
- Les variables de classe contiennent des **références** ; `static` = membre partagé par la classe.

## Exercices

### Exercice 1 — Rectangle

Créez une classe `Rectangle` avec un constructeur `(int largeur, int hauteur)`, deux propriétés en lecture seule et deux méthodes `Aire()` et `Perimetre()`. Affichez l'aire et le périmètre d'un rectangle de 3 sur 5.

```solution-csharp
var r = new Rectangle(3, 5);
Console.WriteLine($"Aire : {r.Aire()}");
Console.WriteLine($"Périmètre : {r.Perimetre()}");

class Rectangle
{
    public int Largeur { get; }
    public int Hauteur { get; }

    public Rectangle(int largeur, int hauteur)
    {
        Largeur = largeur;
        Hauteur = hauteur;
    }

    public int Aire() => Largeur * Hauteur;
    public int Perimetre() => 2 * (Largeur + Hauteur);
}
```

```text
Aire : 15
Périmètre : 16
```

### Exercice 2 — Compteur protégé

Créez une classe `Compteur` dont la propriété `Valeur` est lisible partout mais modifiable seulement par les méthodes `Incrementer()` et `Reinitialiser()`. Incrémentez trois fois, affichez, réinitialisez, affichez.

```solution-csharp
var c = new Compteur();
c.Incrementer();
c.Incrementer();
c.Incrementer();
Console.WriteLine(c.Valeur);
c.Reinitialiser();
Console.WriteLine(c.Valeur);

class Compteur
{
    public int Valeur { get; private set; }

    public void Incrementer() => Valeur++;
    public void Reinitialiser() => Valeur = 0;
}
```

```text
3
0
```

### Exercice 3 — Référence ou copie ?

Qu'affiche ce programme, et pourquoi ?

```csharp
var x = new Livre { Titre = "A", Pages = 10 };
var y = x;
y.Titre = "B";
int n = x.Pages;
n = 500;
Console.WriteLine($"{x.Titre} {x.Pages}");

class Livre
{
    public string Titre { get; set; } = "";
    public int Pages { get; set; }
}
```

```solution-text
B 10
x et y désignent le même objet : modifier y.Titre modifie donc aussi x.Titre.
En revanche, n est un int : c'est une copie de la valeur 10, la modifier ne change pas x.Pages.
```
"""

M3_L2 = r"""
## L'héritage

L'**héritage** permet de créer une classe à partir d'une autre : la **classe dérivée** (ou classe fille) récupère les membres de la **classe de base** (classe mère) et peut en ajouter ou en modifier. On l'écrit avec `:`.

```csharp
var rex = new Chien("Rex");
rex.Manger();
rex.RapporterBalle();

class Animal
{
    public string Nom { get; }

    public Animal(string nom)
    {
        Nom = nom;
    }

    public void Manger() => Console.WriteLine($"{Nom} mange.");
}

class Chien : Animal
{
    public Chien(string nom) : base(nom)
    {
    }

    public void RapporterBalle() => Console.WriteLine($"{Nom} rapporte la balle.");
}
```

```text
Rex mange.
Rex rapporte la balle.
```

- `class Chien : Animal` : un chien **est un** animal ;
- `Chien` hérite de `Nom` et de `Manger()`, et ajoute `RapporterBalle()` ;
- `: base(nom)` appelle le constructeur de la classe de base, qui initialise `Nom`.

> Utilisez l'héritage seulement pour une vraie relation « **est un** » : un chien est un animal, un salarié est un employé. Une voiture *possède* un moteur, elle n'*est* pas un moteur : on y mettrait plutôt une propriété `Moteur`.

En C#, une classe n'a qu'**une seule** classe de base. Toutes les classes héritent, directement ou non, de la classe `object` : c'est pourquoi tout objet possède `ToString()`.

## `protected` : visible par les classes dérivées

Un membre `private` n'est pas accessible dans la classe dérivée. `protected` le rend accessible **à la classe et à ses dérivées**, mais pas au reste du programme.

```csharp
class Compte
{
    protected decimal solde;
}

class CompteEpargne : Compte
{
    public void AjouterInterets(decimal montant)
    {
        solde += montant;   // autorisé : solde est protected
    }
}
```

## Redéfinir un comportement : `virtual` et `override`

Une méthode marquée `virtual` dans la classe de base **peut** être redéfinie dans une classe dérivée avec `override` :

```csharp
Animal[] animaux = { new Chien("Rex"), new Chat("Misty"), new Animal("Bulle") };
foreach (Animal a in animaux)
{
    Console.WriteLine($"{a.Nom} : {a.Crier()}");
}

class Animal
{
    public string Nom { get; }
    public Animal(string nom) { Nom = nom; }
    public virtual string Crier() => "...";
}

class Chien : Animal
{
    public Chien(string nom) : base(nom) { }
    public override string Crier() => "Wouf";
}

class Chat : Animal
{
    public Chat(string nom) : base(nom) { }
    public override string Crier() => "Miaou";
}
```

```text
Rex : Wouf
Misty : Miaou
Bulle : ...
```

C'est le **polymorphisme** (« plusieurs formes ») : le tableau est de type `Animal[]`, la boucle appelle `a.Crier()` sans savoir de quel animal il s'agit, et **c'est la version de l'objet réel** qui s'exécute. On peut ajouter une classe `Vache` sans modifier la boucle.

Une méthode redéfinie peut réutiliser la version de la classe de base avec `base.` :

```csharp
var m = new Manager("Sofia");
Console.WriteLine(m.Decrire());

class Employe
{
    public string Nom { get; }
    public Employe(string nom) { Nom = nom; }
    public virtual string Decrire() => $"Employé : {Nom}";
}

class Manager : Employe
{
    public Manager(string nom) : base(nom) { }
    public override string Decrire() => base.Decrire() + " (manager)";
}
```

```text
Employé : Sofia (manager)
```

## Les classes abstraites

Parfois, la classe de base est trop générale pour être instanciée : un « employé » est forcément salarié ou indépendant. On la déclare `abstract` : on ne peut pas écrire `new` dessus, et ses **méthodes abstraites** (sans corps) **doivent** être redéfinies par chaque classe dérivée.

```csharp
Intervenant[] equipe =
{
    new Salarie("Amina", 2500),
    new Freelance("Lucas", 12, 300),
    new Salarie("Karim", 2800)
};

int total = 0;
foreach (Intervenant i in equipe)
{
    int cout = i.CoutMensuel();
    Console.WriteLine($"{i.Nom} : {cout} €");
    total += cout;
}
Console.WriteLine($"Total : {total} €");

abstract class Intervenant
{
    public string Nom { get; }
    protected Intervenant(string nom) { Nom = nom; }
    public abstract int CoutMensuel();
}

class Salarie : Intervenant
{
    private readonly int _salaire;
    public Salarie(string nom, int salaire) : base(nom) { _salaire = salaire; }
    public override int CoutMensuel() => _salaire;
}

class Freelance : Intervenant
{
    private readonly int _jours;
    private readonly int _tarifJour;
    public Freelance(string nom, int jours, int tarifJour) : base(nom)
    {
        _jours = jours;
        _tarifJour = tarifJour;
    }
    public override int CoutMensuel() => _jours * _tarifJour;
}
```

```text
Amina : 2500 €
Lucas : 3600 €
Karim : 2800 €
Total : 8900 €
```

- `new Intervenant("x")` est refusé : la classe est abstraite ;
- oublier `CoutMensuel` dans une classe dérivée provoque une erreur de compilation ;
- `readonly` : le champ ne peut être affecté que dans le constructeur.

| Mot-clé | Dans la classe de base | Dans la classe dérivée |
|---|---|---|
| `virtual` | méthode avec un comportement par défaut | `override` **possible** |
| `abstract` | méthode sans corps (classe `abstract`) | `override` **obligatoire** |
| `sealed` | interdit d'hériter de la classe | — |

## Tester le type réel : `is`

Le polymorphisme évite la plupart des tests de type. Quand il en faut un, l'opérateur `is` vérifie le type **et** fournit une variable du bon type :

```csharp
Animal[] animaux = { new Chien("Rex"), new Chat("Misty") };
foreach (Animal a in animaux)
{
    if (a is Chien chien)
    {
        chien.RapporterBalle();
    }
    else
    {
        Console.WriteLine($"{a.Nom} ne rapporte rien.");
    }
}

class Animal
{
    public string Nom { get; }
    public Animal(string nom) { Nom = nom; }
}

class Chien : Animal
{
    public Chien(string nom) : base(nom) { }
    public void RapporterBalle() => Console.WriteLine($"{Nom} rapporte la balle.");
}

class Chat : Animal
{
    public Chat(string nom) : base(nom) { }
}
```

```text
Rex rapporte la balle.
Misty ne rapporte rien.
```

`is Chien chien` vaut `true` seulement pour Rex, et fournit alors la variable `chien`, de type `Chien`, qui donne accès à `RapporterBalle()`.

> Si vous écrivez beaucoup de `if (x is A) … else if (x is B) …`, c'est souvent le signe qu'une méthode `virtual` serait plus adaptée.

## À retenir

- `class Fille : Mere` ; `: base(…)` appelle le constructeur de la classe de base.
- Une seule classe de base ; toutes les classes dérivent de `object`.
- `protected` : visible dans la classe et ses dérivées.
- `virtual` + `override` = polymorphisme : la version de l'objet réel s'exécute.
- `abstract` : classe non instanciable, méthodes à redéfinir obligatoirement.

## Exercices

### Exercice 1 — Formes

Créez une classe abstraite `Forme` avec une propriété `Nom` et une méthode abstraite `int Aire()`, puis `Carre(int cote)` et `RectangleForme(int largeur, int hauteur)`. Affichez le nom et l'aire d'un carré de 4 et d'un rectangle de 2 sur 7.

```solution-csharp
Forme[] formes = { new Carre(4), new RectangleForme(2, 7) };
foreach (Forme f in formes)
{
    Console.WriteLine($"{f.Nom} : {f.Aire()}");
}

abstract class Forme
{
    public string Nom { get; }
    protected Forme(string nom) { Nom = nom; }
    public abstract int Aire();
}

class Carre : Forme
{
    private readonly int _cote;
    public Carre(int cote) : base("Carré") { _cote = cote; }
    public override int Aire() => _cote * _cote;
}

class RectangleForme : Forme
{
    private readonly int _largeur;
    private readonly int _hauteur;
    public RectangleForme(int largeur, int hauteur) : base("Rectangle")
    {
        _largeur = largeur;
        _hauteur = hauteur;
    }
    public override int Aire() => _largeur * _hauteur;
}
```

```text
Carré : 16
Rectangle : 14
```

### Exercice 2 — Notification enrichie

Une classe `Notification` possède une méthode `virtual string Texte()` qui renvoie `"Nouveau message"`. Créez `NotificationUrgente`, qui redéfinit `Texte()` pour renvoyer le texte de base précédé de `"[URGENT] "`. Affichez les deux.

```solution-csharp
Notification[] liste = { new Notification(), new NotificationUrgente() };
foreach (Notification n in liste)
{
    Console.WriteLine(n.Texte());
}

class Notification
{
    public virtual string Texte() => "Nouveau message";
}

class NotificationUrgente : Notification
{
    public override string Texte() => "[URGENT] " + base.Texte();
}
```

```text
Nouveau message
[URGENT] Nouveau message
```

### Exercice 3 — Héritage ou pas ?

Pour chaque paire, indiquez si l'héritage est adapté : (a) `Voiture` et `Vehicule` ; (b) `Voiture` et `Roue` ; (c) `Administrateur` et `Utilisateur` ; (d) `Facture` et `Client`.

```solution-text
(a) Oui : une voiture est un véhicule → class Voiture : Vehicule.
(b) Non : une voiture possède des roues → propriété Roues dans Voiture.
(c) Oui, en général : un administrateur est un utilisateur avec des droits supplémentaires.
(d) Non : une facture est adressée à un client → propriété Client dans Facture.
```
"""

M3_L3 = r"""
## Les interfaces : des contrats

Une **interface** décrit **ce qu'un type sait faire**, sans dire comment. Elle liste des méthodes et propriétés ; toute classe qui **implémente** l'interface doit les fournir. Par convention, son nom commence par `I`.

```csharp
INotificateur[] canaux = { new NotificateurEmail(), new NotificateurSms() };
foreach (INotificateur canal in canaux)
{
    canal.Envoyer("Lea", "Votre commande est expédiée.");
}

interface INotificateur
{
    void Envoyer(string destinataire, string message);
}

class NotificateurEmail : INotificateur
{
    public void Envoyer(string destinataire, string message)
    {
        Console.WriteLine($"[Email à {destinataire}] {message}");
    }
}

class NotificateurSms : INotificateur
{
    public void Envoyer(string destinataire, string message)
    {
        Console.WriteLine($"[SMS à {destinataire}] {message}");
    }
}
```

```text
[Email à Lea] Votre commande est expédiée.
[SMS à Lea] Votre commande est expédiée.
```

Le code qui utilise `INotificateur` ne dépend d'**aucune** implémentation précise : on peut ajouter un `NotificateurSlack` ou un faux notificateur pour les tests sans le modifier. C'est l'un des principes les plus utilisés en C# professionnel (par exemple pour l'**injection de dépendances** d'ASP.NET Core).

Une classe peut implémenter **plusieurs** interfaces (`class A : IX, IY`), et aussi hériter d'une classe en même temps (`class B : Base, IX` — la classe de base en premier).

| | Classe abstraite | Interface |
|---|---|---|
| Combien par classe ? | une seule | autant que nécessaire |
| Contient des données (champs) ? | oui | non |
| Constructeur ? | oui | non |
| Idée | « est un » + code commun | « sait faire » |

.NET en contient beaucoup : `IEnumerable<T>` (« peut être parcouru avec `foreach` »), `IComparable<T>` (« peut être comparé »), `IDisposable` (« possède des ressources à libérer »)…

## Les énumérations : `enum`

Une **énumération** définit un type dont les valeurs possibles sont une liste fermée de noms. Elle remplace avantageusement des chaînes ou des nombres « magiques » :

```csharp
Priorite p = Priorite.Haute;
Console.WriteLine(p);
Console.WriteLine((int)p);
Console.WriteLine(p > Priorite.Basse);

enum Priorite
{
    Basse,
    Normale,
    Haute
}
```

```text
Haute
2
True
```

- chaque valeur correspond à un entier, à partir de 0 dans l'ordre de déclaration ;
- l'affichage donne le **nom** de la valeur ;
- une faute de frappe (`Priorite.Haut`) est détectée à la compilation, contrairement à une chaîne `"Haut"`.

Les enums se marient bien avec `switch` :

```csharp
Priorite p = Priorite.Normale;
string delai = p switch
{
    Priorite.Haute => "aujourd'hui",
    Priorite.Normale => "cette semaine",
    _ => "quand vous aurez le temps"
};
Console.WriteLine($"À faire {delai}");

enum Priorite { Basse, Normale, Haute }
```

```text
À faire cette semaine
```

Pour convertir une saisie en enum, `Enum.TryParse` fonctionne comme `int.TryParse` ; le paramètre `true` ignore la casse :

```csharp
if (Enum.TryParse("haute", true, out Priorite choix))
{
    Console.WriteLine(choix);
}

enum Priorite { Basse, Normale, Haute }
```

```text
Haute
```

## Les records : des données immuables

Un **record** est un type pensé pour **porter des données**. Une seule ligne suffit à déclarer propriétés, constructeur, `ToString` et comparaison :

```csharp
var p1 = new Produit("Stylo", 2m);
var p2 = new Produit("Stylo", 2m);
Console.WriteLine(p1);
Console.WriteLine(p1 == p2);
Console.WriteLine(p1.Nom);

var p3 = p1 with { Prix = 3m };
Console.WriteLine(p3);

record Produit(string Nom, decimal Prix);
```

```text
Produit { Nom = Stylo, Prix = 2 }
True
Stylo
Produit { Nom = Stylo, Prix = 3 }
```

- `record Produit(string Nom, decimal Prix);` crée deux propriétés en lecture seule et le constructeur ;
- `ToString()` affiche automatiquement le contenu ;
- `==` compare les **valeurs** : deux records au contenu identique sont égaux. Avec une classe ordinaire, `==` compare les **références** et `p1 == p2` vaudrait `False` ;
- un record est **immuable** : pour « modifier », on crée une copie avec `with`.

> Utilisez un **record** pour des données (un produit d'un catalogue, un résultat de calcul, un message) et une **classe** pour un objet qui a un comportement et un état qui évolue (un compte bancaire, un panier).

## Les types valeur : `struct`

Les classes et les records sont des **types référence**. `int`, `double`, `bool`, `decimal`, les enums… sont des **types valeur** : la variable contient directement la donnée, et une affectation la **copie**. Vous pouvez créer vos propres types valeur avec `struct` :

```csharp
var a = new Point(1, 2);
var b = a;          // copie complète
b.X = 10;
Console.WriteLine(a.X);
Console.WriteLine(b.X);

struct Point
{
    public int X;
    public int Y;

    public Point(int x, int y)
    {
        X = x;
        Y = y;
    }
}
```

```text
1
10
```

Comparez avec l'exemple de la leçon 1 : avec une classe, `a.X` aurait aussi valu 10. Les `struct` conviennent aux petites valeurs (coordonnées, couleurs) ; en cas de doute, utilisez une classe ou un record.

## Les classes statiques

Une classe `static` ne contient que des membres statiques et ne s'instancie pas. Elle regroupe des utilitaires, comme `Math` ou `Console` :

```csharp
Console.WriteLine(Conversion.KmEnMetres(3));

static class Conversion
{
    public static int KmEnMetres(int km) => km * 1000;
}
```

```text
3000
```

## À retenir

- Interface = contrat (« sait faire ») ; une classe peut en implémenter plusieurs ; nom en `I…`.
- Coder « contre » une interface rend le code extensible et testable.
- `enum` : liste fermée de valeurs nommées, vérifiée à la compilation ; `Enum.TryParse` pour les saisies.
- `record` : données immuables, égalité par valeur, `ToString` automatique, copie avec `with`.
- Types valeur (`int`, `struct`, enums) copiés ; types référence (classes, records) partagés.

## Exercices

### Exercice 1 — Interface `IDescriptible`

Déclarez une interface `IDescriptible` avec une méthode `string Decrire()`. Implémentez-la dans `Ville(string nom, int habitants)` et `Montagne(string nom, int altitude)`, puis affichez la description de Lyon (520000 habitants, valeur arrondie donnée pour l'exemple) et du Mont Blanc (4805 m).

```solution-csharp
IDescriptible[] lieux = { new Ville("Lyon", 520000), new Montagne("Mont Blanc", 4805) };
foreach (IDescriptible lieu in lieux)
{
    Console.WriteLine(lieu.Decrire());
}

interface IDescriptible
{
    string Decrire();
}

class Ville : IDescriptible
{
    private readonly string _nom;
    private readonly int _habitants;
    public Ville(string nom, int habitants) { _nom = nom; _habitants = habitants; }
    public string Decrire() => $"{_nom} : {_habitants} habitants";
}

class Montagne : IDescriptible
{
    private readonly string _nom;
    private readonly int _altitude;
    public Montagne(string nom, int altitude) { _nom = nom; _altitude = altitude; }
    public string Decrire() => $"{_nom} : {_altitude} m";
}
```

```text
Lyon : 520000 habitants
Mont Blanc : 4805 m
```

### Exercice 2 — Feu tricolore

Déclarez `enum Feu { Vert, Orange, Rouge }` et une méthode `Feu Suivant(Feu f)` qui renvoie la couleur suivante (Vert → Orange → Rouge → Vert). Affichez les quatre premiers états en partant de `Vert`.

```solution-csharp
Feu etat = Feu.Vert;
for (int i = 0; i < 4; i++)
{
    Console.WriteLine(etat);
    etat = Suivant(etat);
}

Feu Suivant(Feu f) => f switch
{
    Feu.Vert => Feu.Orange,
    Feu.Orange => Feu.Rouge,
    _ => Feu.Vert
};

enum Feu { Vert, Orange, Rouge }
```

```text
Vert
Orange
Rouge
Vert
```

### Exercice 3 — Record ou classe ?

Qu'affiche ce programme ? Que changerait le remplacement de `record` par une classe ordinaire ?

```csharp
var a = new Coordonnee(48, 2);
var b = new Coordonnee(48, 2);
Console.WriteLine(a == b);

record Coordonnee(int Latitude, int Longitude);
```

```solution-text
True : un record compare les valeurs de ses propriétés, identiques ici.
Avec une classe ordinaire, == comparerait les références : a et b étant deux objets distincts, le résultat serait False.
```
"""

# ---------------------------------------------------------------------------
# Module 4 — Collections, LINQ et exceptions
# ---------------------------------------------------------------------------
M4_L1 = r"""
## Pourquoi des collections ?

Un tableau a une **taille fixe** : impossible d'y ajouter un élément. Les **collections** de .NET (espace de noms `System.Collections.Generic`, inclus automatiquement) s'agrandissent et se réduisent à la demande, et offrent des méthodes de recherche pratiques.

Elles sont **génériques** : on précise entre chevrons `< >` le type des éléments. `List<string>` est une liste de chaînes, `List<int>` une liste d'entiers. Le compilateur vérifie qu'on n'y met rien d'autre.

## La liste : `List<T>`

```csharp
var courses = new List<string> { "pain", "lait" };
courses.Add("beurre");
courses.Insert(0, "café");
Console.WriteLine(courses.Count);
Console.WriteLine(string.Join(", ", courses));

courses.Remove("lait");
Console.WriteLine(courses.Contains("lait"));
Console.WriteLine(courses[1]);
Console.WriteLine(courses.IndexOf("beurre"));
```

```text
4
café, pain, lait, beurre
False
pain
2
```

| Membre | Rôle |
|---|---|
| `Add(x)` | ajoute à la fin |
| `Insert(i, x)` | insère à la position `i` |
| `Remove(x)` | retire la première occurrence (renvoie `true` si trouvée) |
| `RemoveAt(i)` | retire l'élément à la position `i` |
| `Contains(x)` | indique si l'élément est présent |
| `IndexOf(x)` | position de l'élément (`-1` si absent) |
| `Count` | nombre d'éléments (propriété, et non `Length` comme pour un tableau) |
| `Sort()` | trie la liste sur place |
| `Clear()` | vide la liste |

```csharp
var nombres = new List<int> { 5, 2, 9, 1 };
nombres.Sort();
Console.WriteLine(string.Join(" ", nombres));
nombres.Reverse();
Console.WriteLine(string.Join(" ", nombres));
```

```text
1 2 5 9
9 5 2 1
```

> On ne peut **pas** ajouter ou retirer d'éléments pendant un `foreach` sur la même liste : .NET lève une `InvalidOperationException`. Pour retirer des éléments selon une condition, utilisez `RemoveAll` (avec une expression lambda, leçon suivante) ou une boucle `for` qui part de la fin.

## Une liste d'objets

Les collections contiennent n'importe quel type, y compris les vôtres :

```csharp
var panier = new List<Article>
{
    new Article("Cahier", 3, 2),
    new Article("Stylo", 1, 5),
    new Article("Classeur", 4, 1)
};

int total = 0;
foreach (Article a in panier)
{
    total += a.PrixUnitaire * a.Quantite;
}
Console.WriteLine($"{panier.Count} articles, total : {total} €");

record Article(string Nom, int PrixUnitaire, int Quantite);
```

```text
3 articles, total : 15 €
```

(3 × 2 + 1 × 5 + 4 × 1 = 15 ; les prix sont entiers pour simplifier l'exemple.)

## Le dictionnaire : `Dictionary<TKey, TValue>`

Un **dictionnaire** associe des **clés** uniques à des **valeurs**. On retrouve une valeur à partir de sa clé très rapidement, sans parcourir toute la collection.

```csharp
var stock = new Dictionary<string, int>
{
    ["pommes"] = 12,
    ["poires"] = 5
};
stock["kiwis"] = 8;          // ajoute la clé
stock["pommes"] += 3;        // modifie la valeur
Console.WriteLine(stock["pommes"]);
Console.WriteLine(stock.Count);
Console.WriteLine(stock.ContainsKey("bananes"));

if (stock.TryGetValue("poires", out int nb))
{
    Console.WriteLine($"Poires : {nb}");
}
```

```text
15
3
False
Poires : 5
```

- `dico[cle] = valeur` ajoute ou remplace ;
- lire `dico[cle]` avec une clé **absente** provoque une `KeyNotFoundException` ;
- `TryGetValue` lit sans risque, sur le modèle de `int.TryParse` ;
- `Remove(cle)` supprime une entrée.

Pour parcourir un dictionnaire, chaque élément est une paire clé-valeur :

```csharp
var stock = new Dictionary<string, int> { ["pommes"] = 15, ["poires"] = 5 };
foreach (KeyValuePair<string, int> paire in stock)
{
    Console.WriteLine($"{paire.Key} : {paire.Value}");
}
```

> L'ordre de parcours d'un `Dictionary` **n'est pas garanti**. Si l'ordre compte, triez les clés (leçon suivante) ou utilisez `SortedDictionary`.

Un usage classique : compter des occurrences.

```csharp
string texte = "le chat et le chien et le lapin";
var compteur = new Dictionary<string, int>();
foreach (string mot in texte.Split(' '))
{
    if (compteur.ContainsKey(mot))
    {
        compteur[mot]++;
    }
    else
    {
        compteur[mot] = 1;
    }
}
Console.WriteLine(compteur["le"]);
Console.WriteLine(compteur["et"]);
Console.WriteLine(compteur.Count);
```

```text
3
2
5
```

Les cinq mots différents sont : le, chat, et, chien, lapin.

## L'ensemble : `HashSet<T>`

Un `HashSet<T>` stocke des éléments **sans doublon** et répond très vite à « cet élément est-il présent ? ». `Add` renvoie `false` si l'élément y était déjà :

```csharp
var visiteurs = new HashSet<string>();
Console.WriteLine(visiteurs.Add("lea"));
Console.WriteLine(visiteurs.Add("tom"));
Console.WriteLine(visiteurs.Add("lea"));
Console.WriteLine(visiteurs.Count);
```

```text
True
True
False
2
```

| Besoin | Collection |
|---|---|
| Une suite ordonnée, avec accès par position | `List<T>` |
| Retrouver une valeur à partir d'une clé | `Dictionary<TKey, TValue>` |
| Des éléments uniques, test de présence rapide | `HashSet<T>` |
| Une taille fixe connue à l'avance | tableau `T[]` |

## Gérer l'absence de valeur : `null`

Une variable de type référence (classe, `string`, liste…) peut valoir `null`, c'est-à-dire « aucun objet ». Avec l'option `Nullable` activée (par défaut dans les nouveaux projets), le compilateur distingue :

- `string` : ne devrait jamais être `null` ;
- `string?` : peut être `null` ; le compilateur vous avertit si vous l'utilisez sans vérifier.

Trois opérateurs facilitent la gestion de `null` :

```csharp
string? surnom = null;
Console.WriteLine(surnom?.Length ?? 0);   // ?. : accès seulement si non null
surnom ??= "Anonyme";                     // ??= : affecte si null
Console.WriteLine(surnom);
```

```text
0
Anonyme
```

- `x?.Membre` renvoie `null` au lieu de provoquer une erreur si `x` est `null` ;
- `a ?? b` vaut `a`, ou `b` si `a` est `null` ;
- `x ??= valeur` n'affecte `x` que s'il vaut `null`.

## À retenir

- Collections génériques : `List<T>`, `Dictionary<TKey, TValue>`, `HashSet<T>` ; le type entre chevrons.
- `List` : `Add`, `Remove`, `Contains`, `Count`, `Sort`, accès par indice.
- `Dictionary` : clés uniques, `TryGetValue` pour lire sans risque, ordre non garanti.
- Ne pas modifier une collection pendant son `foreach`.
- `string?` signale une valeur possiblement `null` ; `?.`, `??` et `??=` la gèrent proprement.

## Exercices

### Exercice 1 — Notes au-dessus de la moyenne

Créez une `List<int>` avec les notes `12, 7, 15, 9, 18`, ajoutez `11`, puis affichez le nombre de notes et le nombre de notes supérieures ou égales à 10.

```solution-csharp
var notes = new List<int> { 12, 7, 15, 9, 18 };
notes.Add(11);
int admises = 0;
foreach (int n in notes)
{
    if (n >= 10)
    {
        admises++;
    }
}
Console.WriteLine($"{notes.Count} notes, {admises} admises");
```

```text
6 notes, 4 admises
```

### Exercice 2 — Capitales

Créez un dictionnaire `pays → capitale` pour France, Italie et Espagne. Écrivez une méthode qui renvoie la capitale ou `"inconnue"`, et testez-la avec `"Italie"` et `"Japon"`.

```solution-csharp
var capitales = new Dictionary<string, string>
{
    ["France"] = "Paris",
    ["Italie"] = "Rome",
    ["Espagne"] = "Madrid"
};
Console.WriteLine(Capitale("Italie"));
Console.WriteLine(Capitale("Japon"));

string Capitale(string pays) =>
    capitales.TryGetValue(pays, out string? ville) ? ville : "inconnue";
```

```text
Rome
inconnue
```

### Exercice 3 — Lettres distinctes

Combien de lettres différentes le mot `"abracadabra"` contient-il ? Utilisez un `HashSet<char>`.

```solution-csharp
var lettres = new HashSet<char>();
foreach (char c in "abracadabra")
{
    lettres.Add(c);
}
Console.WriteLine(lettres.Count);
```

```text
5
```
"""

M4_L2 = r"""
## Les expressions lambda

LINQ s'appuie sur les **expressions lambda** : de petites fonctions anonymes écrites avec `=>`. `n => n * 2` se lit « pour un `n`, renvoie `n * 2` ».

```csharp
Func<int, int> fois2 = n => n * 2;
Func<int, bool> estPositif = n => n > 0;
Console.WriteLine(fois2(21));
Console.WriteLine(estPositif(-3));
```

```text
42
False
```

`Func<int, int>` est le type d'une fonction qui reçoit un `int` et renvoie un `int` ; le dernier type entre chevrons est toujours le type de retour. En pratique, vous écrirez surtout des lambdas directement en argument des méthodes LINQ.

## Qu'est-ce que LINQ ?

**LINQ** (*Language Integrated Query*) est un ensemble de méthodes pour **interroger** n'importe quelle collection : filtrer, transformer, trier, agréger. Elles s'appliquent aux tableaux, listes, dictionnaires… (tout ce qui implémente `IEnumerable<T>`). L'espace de noms `System.Linq` est inclus automatiquement dans les projets récents.

```csharp
var nombres = new List<int> { 5, 12, 8, 20, 3 };

var grands = nombres.Where(n => n > 6);
Console.WriteLine(string.Join(", ", grands));

var dizaines = nombres.Select(n => n * 10);
Console.WriteLine(string.Join(", ", dizaines));

Console.WriteLine(string.Join(", ", nombres.OrderBy(n => n)));
Console.WriteLine(string.Join(", ", nombres.OrderByDescending(n => n)));
```

```text
12, 8, 20
50, 120, 80, 200, 30
3, 5, 8, 12, 20
20, 12, 8, 5, 3
```

- `Where` **filtre** : garde les éléments pour lesquels la lambda renvoie `true` ;
- `Select` **transforme** chaque élément ;
- `OrderBy` / `OrderByDescending` **trient** selon la clé renvoyée par la lambda.

Ces méthodes ne modifient **jamais** la collection d'origine : elles produisent une nouvelle séquence.

## Agréger et tester

```csharp
var nombres = new List<int> { 5, 12, 8, 20, 3 };
Console.WriteLine(nombres.Sum());
Console.WriteLine(nombres.Max());
Console.WriteLine(nombres.Min());
Console.WriteLine(nombres.Count(n => n % 2 == 0));
Console.WriteLine(nombres.Any(n => n > 15));
Console.WriteLine(nombres.All(n => n > 0));
Console.WriteLine(nombres.First(n => n > 10));
Console.WriteLine(nombres.FirstOrDefault(n => n > 100));
```

```text
48
20
3
3
True
True
12
0
```

| Méthode | Résultat |
|---|---|
| `Sum`, `Max`, `Min`, `Average` | somme, maximum, minimum, moyenne |
| `Count()` / `Count(condition)` | nombre d'éléments (qui vérifient la condition) |
| `Any(condition)` | `true` si **au moins un** élément vérifie la condition |
| `All(condition)` | `true` si **tous** la vérifient |
| `First(condition)` | premier élément qui convient ; **erreur** s'il n'y en a aucun |
| `FirstOrDefault(condition)` | idem, mais renvoie la valeur par défaut (`0`, `null`) s'il n'y en a aucun |
| `Distinct()` | supprime les doublons |
| `Take(n)` / `Skip(n)` | garde / saute les `n` premiers |

`Average` renvoie un `double` : son affichage dépend donc de la culture si le résultat n'est pas entier.

## Enchaîner les opérations

La force de LINQ est d'**enchaîner** les méthodes pour exprimer un traitement complet, lisible de haut en bas :

```csharp
var nombres = new List<int> { 5, 12, 8, 20, 3 };
var resultat = nombres
    .Where(n => n % 2 == 0)       // garder les pairs : 12, 8, 20
    .Select(n => n * n)           // les mettre au carré : 144, 64, 400
    .OrderByDescending(n => n);   // trier du plus grand au plus petit
Console.WriteLine(string.Join(", ", resultat));
```

```text
400, 144, 64
```

## LINQ sur des objets

LINQ prend tout son intérêt sur des collections d'objets :

```csharp
var employes = new List<Employe>
{
    new Employe("Amina", "Ventes", 2800),
    new Employe("Lucas", "Tech", 3500),
    new Employe("Sofia", "Tech", 4100),
    new Employe("Karim", "Ventes", 2600),
    new Employe("Emma", "RH", 3000)
};

var tech = employes
    .Where(e => e.Service == "Tech")
    .OrderByDescending(e => e.Salaire)
    .Select(e => e.Nom);
Console.WriteLine(string.Join(", ", tech));

var aisés = employes.Where(e => e.Salaire >= 3000).OrderBy(e => e.Nom).Select(e => e.Nom);
Console.WriteLine(string.Join(", ", aisés));

Console.WriteLine(employes.Average(e => e.Salaire));
Console.WriteLine(employes.Any(e => e.Service == "Juridique"));

record Employe(string Nom, string Service, int Salaire);
```

```text
Sofia, Lucas
Emma, Lucas, Sofia
3200
False
```

La moyenne vaut exactement 3200 (16 000 / 5) : elle s'affiche donc sans décimale. Notez que C# accepte les lettres accentuées dans les noms de variables (`aisés`), même si beaucoup d'équipes préfèrent s'en tenir à l'ASCII.

## Regrouper : `GroupBy`

`GroupBy` répartit les éléments en **groupes** selon une clé. Chaque groupe possède une propriété `Key` et se parcourt comme une collection :

Avec la même liste d'employés, les groupes apparaissent dans l'ordre de la première occurrence de chaque service :

```csharp
var employes = new List<Employe>
{
    new Employe("Amina", "Ventes", 2800),
    new Employe("Lucas", "Tech", 3500),
    new Employe("Sofia", "Tech", 4100),
    new Employe("Karim", "Ventes", 2600),
    new Employe("Emma", "RH", 3000)
};

foreach (var groupe in employes.GroupBy(e => e.Service))
{
    Console.WriteLine($"{groupe.Key} : {groupe.Count()} personne(s), {groupe.Sum(e => e.Salaire)} €");
}

record Employe(string Nom, string Service, int Salaire);
```

```text
Ventes : 2 personne(s), 5400 €
Tech : 2 personne(s), 7600 €
RH : 1 personne(s), 3000 €
```

## L'exécution différée

Une requête comme `Where` ou `Select` n'est **pas exécutée** au moment où on l'écrit, mais au moment où on la **parcourt**. Elle reflète donc l'état de la collection à cet instant :

```csharp
var nombres = new List<int> { 1, 2, 3 };
var superieursA1 = nombres.Where(n => n > 1);
nombres.Add(4);
Console.WriteLine(superieursA1.Count());
```

```text
3
```

La requête voit 2, 3 **et** 4. Pour figer un résultat (et éviter de recalculer la requête à chaque parcours), appelez **`ToList()`** ou `ToArray()` : `var copie = nombres.Where(n => n > 1).ToList();`.

## La syntaxe de requête

LINQ propose aussi une syntaxe proche de SQL, équivalente aux méthodes :

```csharp
var employes = new List<Employe>
{
    new Employe("Lucas", "Tech", 3500),
    new Employe("Sofia", "Tech", 4100),
    new Employe("Emma", "RH", 3000)
};
var noms = from e in employes
           where e.Salaire > 3000
           orderby e.Nom
           select e.Nom;
Console.WriteLine(string.Join(", ", noms));

record Employe(string Nom, string Service, int Salaire);
```

```text
Lucas, Sofia
```

Le résultat est identique à `employes.Where(e => e.Salaire > 3000).OrderBy(e => e.Nom).Select(e => e.Nom)`. La syntaxe par méthodes est la plus répandue ; c'est celle que nous utilisons.

## À retenir

- Une lambda `x => expression` est une petite fonction anonyme.
- `Where` filtre, `Select` transforme, `OrderBy` trie, `GroupBy` regroupe.
- `Sum`, `Max`, `Count`, `Any`, `All`, `First`, `FirstOrDefault` agrègent ou cherchent.
- LINQ ne modifie pas la source ; les requêtes s'exécutent au parcours (exécution différée).
- `ToList()` fige le résultat dans une nouvelle liste.

## Exercices

### Exercice 1 — Mots longs

Avec `var mots = new List<string> { "chat", "girafe", "souris", "ours", "tigre" };`, affichez en majuscules, triés par ordre alphabétique, les mots de plus de 4 lettres.

```solution-csharp
var mots = new List<string> { "chat", "girafe", "souris", "ours", "tigre" };
var longs = mots
    .Where(m => m.Length > 4)
    .OrderBy(m => m)
    .Select(m => m.ToUpper());
Console.WriteLine(string.Join(", ", longs));
```

```text
GIRAFE, SOURIS, TIGRE
```

### Exercice 2 — Statistiques de commandes

Avec le record `Commande(string Client, int Montant)` et la liste ci-dessous, affichez : le total des montants, le nombre de commandes de plus de 100 €, et le total par client (clients triés par ordre alphabétique).

```solution-csharp
var commandes = new List<Commande>
{
    new Commande("Durand", 120),
    new Commande("Martin", 45),
    new Commande("Durand", 80),
    new Commande("Bernard", 200),
    new Commande("Martin", 150)
};

Console.WriteLine($"Total : {commandes.Sum(c => c.Montant)} €");
Console.WriteLine($"Plus de 100 € : {commandes.Count(c => c.Montant > 100)}");
foreach (var g in commandes.GroupBy(c => c.Client).OrderBy(g => g.Key))
{
    Console.WriteLine($"{g.Key} : {g.Sum(c => c.Montant)} €");
}

record Commande(string Client, int Montant);
```

```text
Total : 595 €
Plus de 100 € : 3
Bernard : 200 €
Durand : 200 €
Martin : 195 €
```

### Exercice 3 — Remplacer une boucle

Réécrivez ce code en une seule expression LINQ.

```csharp
var resultat = new List<int>();
foreach (int n in new[] { 3, 10, 7, 4, 15 })
{
    if (n > 5)
    {
        resultat.Add(n + 1);
    }
}
```

```solution-csharp
var resultat = new[] { 3, 10, 7, 4, 15 }
    .Where(n => n > 5)
    .Select(n => n + 1)
    .ToList();
Console.WriteLine(string.Join(", ", resultat));
```

```text
11, 8, 16
```
"""

M4_L3 = r"""
## Qu'est-ce qu'une exception ?

Certaines erreurs ne peuvent être détectées qu'**à l'exécution** : un fichier absent, une saisie invalide, une division par zéro. .NET signale alors le problème en **levant une exception** : un objet qui décrit l'erreur. Si personne ne l'**intercepte**, le programme s'arrête et affiche le type de l'exception, son message et la **pile d'appels** (*stack trace*) indiquant où elle s'est produite.

| Exception | Cause typique |
|---|---|
| `FormatException` | `int.Parse("douze")` |
| `IndexOutOfRangeException` | indice hors d'un tableau |
| `ArgumentOutOfRangeException` | indice hors d'une liste, argument hors limites |
| `KeyNotFoundException` | clé absente d'un dictionnaire |
| `NullReferenceException` | appel d'un membre sur une référence `null` |
| `DivideByZeroException` | division **entière** par zéro |
| `InvalidOperationException` | opération impossible dans l'état actuel (`First` sur une séquence vide) |
| `FileNotFoundException` | fichier introuvable |

## Intercepter : `try` / `catch`

On place le code « risqué » dans un bloc `try`, et le traitement de l'erreur dans un bloc `catch` :

```csharp
try
{
    int nombre = int.Parse("douze");
    Console.WriteLine(nombre);
}
catch (FormatException)
{
    Console.WriteLine("Ce n'est pas un nombre valide.");
}
Console.WriteLine("Le programme continue.");
```

```text
Ce n'est pas un nombre valide.
Le programme continue.
```

Dès qu'une exception est levée, la suite du bloc `try` est **abandonnée** (le `WriteLine(nombre)` n'est jamais exécuté) et l'exécution saute au `catch` correspondant. Ensuite, le programme reprend après le bloc.

On peut récupérer l'objet exception dans une variable pour l'examiner :

```csharp
int[] t = { 1, 2, 3 };
try
{
    Console.WriteLine(t[5]);
}
catch (IndexOutOfRangeException ex)
{
    Console.WriteLine($"Erreur : {ex.GetType().Name}");
}
```

```text
Erreur : IndexOutOfRangeException
```

`ex.Message` contient une description lisible ; pour les exceptions de .NET, son texte peut dépendre de la langue du système.

## Plusieurs `catch`

Un `try` peut être suivi de plusieurs `catch`, examinés **dans l'ordre** : le premier dont le type correspond est exécuté. Placez donc les exceptions **les plus précises en premier** et la plus générale, `Exception`, en dernier (le compilateur refuse l'ordre inverse).

```csharp
int Diviser(string a, string b)
{
    try
    {
        return int.Parse(a) / int.Parse(b);
    }
    catch (FormatException)
    {
        Console.WriteLine("Saisie invalide.");
    }
    catch (DivideByZeroException)
    {
        Console.WriteLine("Division par zéro.");
    }
    return 0;
}

Console.WriteLine(Diviser("20", "4"));
Console.WriteLine(Diviser("20", "zéro"));
Console.WriteLine(Diviser("20", "0"));
```

```text
5
Saisie invalide.
0
Division par zéro.
0
```

> N'interceptez une exception que si vous savez **quoi en faire** (afficher un message clair, réessayer, utiliser une valeur par défaut). Un `catch` vide qui « avale » toutes les erreurs cache les bugs.

Un **filtre** `when` affine la sélection : `catch (IOException ex) when (ex is not FileNotFoundException)`.

## Toujours exécuté : `finally`

Le bloc `finally` s'exécute **dans tous les cas**, erreur ou non. Il sert à libérer une ressource (fermer un fichier, une connexion) :

```csharp
try
{
    Console.WriteLine("Ouverture");
    throw new InvalidOperationException("Panne de connexion");
}
catch (InvalidOperationException ex)
{
    Console.WriteLine($"Erreur : {ex.Message}");
}
finally
{
    Console.WriteLine("Fermeture");
}
```

```text
Ouverture
Erreur : Panne de connexion
Fermeture
```

L'instruction `using` (module 5) appelle automatiquement la libération d'une ressource : c'est un raccourci de `try` / `finally` que vous utiliserez souvent.

## Lever une exception : `throw`

Vos propres méthodes peuvent signaler qu'on les utilise mal. On **lève** une exception avec `throw` ; le message doit expliquer clairement le problème :

```csharp
var inscription = new Inscription();
try
{
    inscription.DefinirAge(34);
    inscription.DefinirAge(-2);
}
catch (ArgumentException ex)
{
    Console.WriteLine(ex.Message);
}
Console.WriteLine(inscription.Age);

class Inscription
{
    public int Age { get; private set; }

    public void DefinirAge(int age)
    {
        if (age < 0 || age > 150)
        {
            throw new ArgumentException("L'âge doit être compris entre 0 et 150.");
        }
        Age = age;
    }
}
```

```text
L'âge doit être compris entre 0 et 150.
34
```

Valider dès l'entrée d'une méthode (« échouer tôt ») évite qu'une valeur absurde se propage dans le programme.

## Créer ses propres exceptions

Pour une erreur propre à votre domaine, créez une classe qui hérite d'`Exception` :

```csharp
var compte = new Compte(100m);
try
{
    compte.Retirer(250m);
}
catch (SoldeInsuffisantException ex)
{
    Console.WriteLine(ex.Message);
}

class SoldeInsuffisantException : Exception
{
    public SoldeInsuffisantException(string message) : base(message)
    {
    }
}

class Compte
{
    public decimal Solde { get; private set; }

    public Compte(decimal solde)
    {
        Solde = solde;
    }

    public void Retirer(decimal montant)
    {
        if (montant > Solde)
        {
            throw new SoldeInsuffisantException($"Solde insuffisant : {Solde} € disponibles, {montant} € demandés.");
        }
        Solde -= montant;
    }
}
```

```text
Solde insuffisant : 100 € disponibles, 250 € demandés.
```

Par convention, le nom d'une classe d'exception se termine par `Exception`.

## Relancer une exception

Dans un `catch`, `throw;` (sans argument) **relance** l'exception d'origine, avec sa pile d'appels intacte. C'est utile pour journaliser une erreur sans la masquer. Évitez `throw ex;`, qui réinitialise la pile d'appels et complique le débogage.

## Exceptions ou tests ?

Une exception est faite pour les situations **exceptionnelles**. Pour un cas prévisible, un simple test est plus clair et plus rapide :

| Situation | Approche recommandée |
|---|---|
| Saisie utilisateur à convertir | `int.TryParse` plutôt que `try { int.Parse }` |
| Clé peut-être absente | `TryGetValue` ou `ContainsKey` |
| Liste peut-être vide | `FirstOrDefault` ou `Any()` |
| Fichier verrouillé, réseau coupé | `try` / `catch` : on ne peut pas tout tester à l'avance |

## À retenir

- `try { … } catch (TypeException ex) { … } finally { … }`.
- Les `catch` sont examinés dans l'ordre : du plus précis au plus général.
- `finally` s'exécute toujours ; il sert à libérer les ressources.
- `throw new ArgumentException("message clair")` pour refuser une valeur invalide ; `throw;` pour relancer.
- Pour les cas prévisibles, préférez `TryParse`, `TryGetValue`, `FirstOrDefault`.

## Exercices

### Exercice 1 — Prédisez

Qu'affiche ce programme ?

```csharp
try
{
    Console.WriteLine("A");
    int[] t = new int[2];
    t[2] = 1;
    Console.WriteLine("B");
}
catch (IndexOutOfRangeException)
{
    Console.WriteLine("C");
}
finally
{
    Console.WriteLine("D");
}
Console.WriteLine("E");
```

```solution-text
A
C
D
E
t[2] est hors du tableau (indices 0 et 1) : l'exception interrompt le try avant « B », le catch affiche « C », le finally « D », puis le programme continue avec « E ».
```

### Exercice 2 — Quantité valide

Écrivez une méthode `int LireQuantite(string saisie)` qui lève une `ArgumentException` avec le message `Quantité invalide : <saisie>` si la saisie n'est pas un entier entre 1 et 99, et renvoie la quantité sinon. Testez avec `"12"` et `"abc"`.

```solution-csharp
foreach (string s in new[] { "12", "abc" })
{
    try
    {
        Console.WriteLine($"Quantité : {LireQuantite(s)}");
    }
    catch (ArgumentException ex)
    {
        Console.WriteLine(ex.Message);
    }
}

int LireQuantite(string saisie)
{
    if (!int.TryParse(saisie, out int q) || q < 1 || q > 99)
    {
        throw new ArgumentException($"Quantité invalide : {saisie}");
    }
    return q;
}
```

```text
Quantité : 12
Quantité invalide : abc
```

### Exercice 3 — Corrigez l'ordre

Pourquoi ce code ne compile-t-il pas ? Corrigez-le.

```csharp
try
{
    int n = int.Parse(Console.ReadLine() ?? "");
}
catch (Exception)
{
    Console.WriteLine("Erreur");
}
catch (FormatException)
{
    Console.WriteLine("Nombre invalide");
}
```

```solution-text
Le premier catch intercepte Exception, c'est-à-dire toutes les exceptions : le second catch ne pourrait jamais être atteint, et le compilateur le refuse.
Correction : placer catch (FormatException) en premier, puis catch (Exception).
Mieux encore pour une saisie : utiliser int.TryParse, sans exception du tout.
```
"""

# ---------------------------------------------------------------------------
# Module 5 — Fichiers, asynchrone et mini-projet
# ---------------------------------------------------------------------------
M5_L1 = r"""
## Pourquoi lire et écrire des fichiers ?

Les variables disparaissent quand le programme s'arrête. Pour **conserver** des données (préférences, liste de tâches, journal d'activité) ou **échanger** avec d'autres programmes (fichiers CSV, JSON), on les enregistre dans des fichiers. Les classes utiles se trouvent dans l'espace de noms `System.IO`, inclus automatiquement.

## Les méthodes simples de `File`

La classe statique `File` lit ou écrit un fichier **en une seule instruction** :

```csharp
string chemin = "notes.txt";
File.WriteAllText(chemin, "Première ligne\n");
File.AppendAllText(chemin, "Deuxième ligne\n");
string contenu = File.ReadAllText(chemin);
Console.Write(contenu);
```

```text
Première ligne
Deuxième ligne
```

| Méthode | Rôle |
|---|---|
| `File.WriteAllText(chemin, texte)` | crée le fichier ou **écrase** son contenu |
| `File.AppendAllText(chemin, texte)` | ajoute à la fin (crée le fichier s'il n'existe pas) |
| `File.ReadAllText(chemin)` | lit tout le fichier dans une `string` |
| `File.WriteAllLines(chemin, lignes)` | écrit une ligne par élément d'un tableau ou d'une liste |
| `File.ReadAllLines(chemin)` | lit le fichier dans un `string[]`, une case par ligne |
| `File.Exists(chemin)` | indique si le fichier existe |
| `File.Delete(chemin)` | supprime le fichier |

Par défaut, ces méthodes utilisent l'encodage **UTF-8** : les accents sont conservés.

```csharp
File.WriteAllLines("villes.txt", new[] { "Paris", "Lyon", "Lille" });
string[] lignes = File.ReadAllLines("villes.txt");
Console.WriteLine(lignes.Length);
foreach (string ligne in lignes)
{
    Console.WriteLine(ligne.ToUpper());
}
```

```text
3
PARIS
LYON
LILLE
```

> Ces méthodes chargent **tout** le fichier en mémoire : parfait pour quelques mégaoctets, à éviter pour des fichiers énormes (voir `StreamReader` plus bas).

## Chemins et dossiers

Un **chemin relatif** comme `"notes.txt"` est interprété par rapport au **dossier courant** du programme, c'est-à-dire le dossier depuis lequel il a été lancé. Pour construire un chemin, utilisez `Path.Combine`, qui place le bon séparateur selon le système (`\` sous Windows, `/` sous Linux et macOS) :

```csharp
string dossier = "donnees";
Directory.CreateDirectory(dossier);              // ne fait rien si le dossier existe déjà
string chemin = Path.Combine(dossier, "rapport.txt");
File.WriteAllText(chemin, "Rapport mensuel");
Console.WriteLine(File.Exists(chemin));
Console.WriteLine(Path.GetFileName(chemin));
Console.WriteLine(Path.GetExtension(chemin));
Console.WriteLine(Path.GetFileNameWithoutExtension(chemin));
```

```text
True
rapport.txt
.txt
rapport
```

`Directory.GetFiles(dossier)` renvoie la liste des fichiers d'un dossier ; `Directory.Exists` teste son existence.

## Lire et écrire progressivement : les flux

Pour écrire au fil de l'eau ou lire un gros fichier ligne par ligne, on utilise un **flux** : `StreamWriter` pour écrire, `StreamReader` pour lire. Un flux mobilise une ressource du système (le fichier ouvert) qu'il faut **libérer** : c'est le rôle de `using`, qui ferme le flux à la fin du bloc, même en cas d'exception.

```csharp
using (var writer = new StreamWriter("journal.txt"))
{
    writer.WriteLine("Démarrage");
    writer.WriteLine("Traitement terminé");
}

using (var reader = new StreamReader("journal.txt"))
{
    string? ligne;
    int numero = 1;
    while ((ligne = reader.ReadLine()) != null)
    {
        Console.WriteLine($"{numero}: {ligne}");
        numero++;
    }
}
```

```text
1: Démarrage
2: Traitement terminé
```

- `ReadLine()` renvoie `null` à la fin du fichier : d'où le type `string?` ;
- la forme courte `using var writer = new StreamWriter("journal.txt");` (sans accolades) libère le flux à la fin du bloc englobant ;
- `new StreamWriter(chemin, append: true)` ajoute à la fin au lieu d'écraser.

> Oublier de fermer un `StreamWriter` peut laisser des données non écrites et le fichier verrouillé. Avec `using`, vous n'avez pas à y penser.

## Un format simple : le CSV

Un fichier **CSV** (*Comma-Separated Values*) contient un enregistrement par ligne, les champs étant séparés par un caractère (souvent `;` en France, car la virgule sert aux décimaux). On le lit avec `ReadAllLines` et `Split`, puis on exploite les données avec LINQ :

```csharp
string[] lignes =
{
    "nom;ville;age",
    "Amina;Lyon;31",
    "Lucas;Lille;27",
    "Sofia;Lyon;45"
};
File.WriteAllLines("contacts.csv", lignes);

var contacts = new List<Contact>();
foreach (string ligne in File.ReadAllLines("contacts.csv").Skip(1))   // Skip(1) : on saute l'en-tête
{
    string[] champs = ligne.Split(';');
    contacts.Add(new Contact(champs[0], champs[1], int.Parse(champs[2])));
}

var lyonnais = contacts.Where(c => c.Ville == "Lyon").Select(c => c.Nom);
Console.WriteLine(string.Join(", ", lyonnais));
Console.WriteLine(contacts.Max(c => c.Age));

record Contact(string Nom, string Ville, int Age);
```

```text
Amina, Sofia
45
```

Ce découpage naïf ne gère pas les champs qui contiennent eux-mêmes un `;` ou des guillemets. Pour des CSV réels, utilisez une bibliothèque spécialisée (disponible via NuGet) ; pour des données structurées, le format **JSON** et la classe `System.Text.Json.JsonSerializer` sont aussi une excellente option.

## Gérer les erreurs de fichier

Les opérations sur les fichiers échouent pour des raisons hors de votre contrôle : fichier absent, droits insuffisants, disque plein, fichier ouvert ailleurs. Prévoyez un `try` / `catch` :

```csharp
try
{
    string texte = File.ReadAllText("configuration.txt");
    Console.WriteLine(texte);
}
catch (FileNotFoundException)
{
    Console.WriteLine("Fichier de configuration absent : valeurs par défaut utilisées.");
}
catch (UnauthorizedAccessException)
{
    Console.WriteLine("Accès refusé au fichier.");
}
catch (IOException)
{
    Console.WriteLine("Erreur de lecture.");
}
```

```text
Fichier de configuration absent : valeurs par défaut utilisées.
```

(Sortie obtenue lorsque `configuration.txt` n'existe pas dans le dossier courant.)

`FileNotFoundException` hérite d'`IOException` : elle doit donc apparaître **avant**. Tester `File.Exists` avant de lire est utile pour un message clair, mais ne dispense pas du `try` : le fichier peut disparaître entre le test et la lecture.

> Sécurité : ne construisez jamais un chemin directement à partir d'une saisie utilisateur sans la vérifier (un nom comme `../../secret.txt` pourrait sortir du dossier prévu), et n'enregistrez jamais de mot de passe en clair dans un fichier.

## À retenir

- `File.ReadAllText`, `WriteAllText`, `AppendAllText`, `ReadAllLines`, `WriteAllLines` pour les cas simples.
- Chemins relatifs = par rapport au dossier courant ; `Path.Combine` pour les construire.
- `StreamReader` / `StreamWriter` pour lire ou écrire progressivement, toujours avec `using`.
- CSV simple : `Split(';')` + LINQ ; bibliothèque dédiée ou JSON pour les cas réels.
- Entourez les accès fichiers d'un `try` / `catch` (`FileNotFoundException`, `IOException`…).

## Exercices

### Exercice 1 — Carrés

Écrivez dans `carres.txt` les lignes `1;1`, `2;4` … `5;25` (nombre ; carré), puis relisez le fichier et affichez la somme des carrés.

```solution-csharp
var lignes = new List<string>();
for (int i = 1; i <= 5; i++)
{
    lignes.Add($"{i};{i * i}");
}
File.WriteAllLines("carres.txt", lignes);

int total = 0;
foreach (string ligne in File.ReadAllLines("carres.txt"))
{
    total += int.Parse(ligne.Split(';')[1]);
}
Console.WriteLine(total);
```

```text
55
```

### Exercice 2 — Compter les mots

Écrivez dans `texte.txt` les deux lignes `un deux  trois` (deux espaces avant « trois ») et `quatre cinq`, puis comptez les mots du fichier. Utilisez `StringSplitOptions.RemoveEmptyEntries` pour ignorer les espaces multiples.

```solution-csharp
File.WriteAllLines("texte.txt", new[] { "un deux  trois", "quatre cinq" });
int mots = 0;
foreach (string ligne in File.ReadAllLines("texte.txt"))
{
    mots += ligne.Split(' ', StringSplitOptions.RemoveEmptyEntries).Length;
}
Console.WriteLine(mots);
```

```text
5
```

### Exercice 3 — Lecture prudente

Écrivez une méthode `string LireOuDefaut(string chemin, string defaut)` qui renvoie le contenu du fichier, ou `defaut` si le fichier n'existe pas. Testez avec un fichier absent.

```solution-csharp
Console.WriteLine(LireOuDefaut("absent.txt", "(fichier vide)"));

string LireOuDefaut(string chemin, string defaut)
{
    try
    {
        return File.ReadAllText(chemin);
    }
    catch (FileNotFoundException)
    {
        return defaut;
    }
}
```

```text
(fichier vide)
```
"""

M5_L2 = r"""
## Pourquoi l'asynchrone ?

Beaucoup d'opérations passent l'essentiel de leur temps à **attendre** : une réponse d'un serveur web, la lecture d'un fichier sur disque, une requête à une base de données. Pendant cette attente, le processeur n'a rien à faire.

- Dans une application **avec interface graphique**, bloquer pendant l'attente fige la fenêtre.
- Dans un **serveur web**, chaque requête bloquée immobilise une ressource qui pourrait en traiter d'autres.

La **programmation asynchrone** permet de lancer une opération, de **libérer** le fil d'exécution pendant l'attente, puis de **reprendre** quand le résultat est prêt. C# la rend presque aussi simple à écrire que du code ordinaire grâce à `async` et `await`.

## `Task` et `await`

Une **tâche** (`Task`) représente une opération en cours, qui se terminera plus tard. `Task<T>` est une tâche qui produira un résultat de type `T`. Le mot-clé **`await`** attend la fin d'une tâche **sans bloquer** le fil d'exécution, puis récupère son résultat.

```csharp
Console.WriteLine("Début");
await Task.Delay(1000);          // attend une seconde sans bloquer
Console.WriteLine("Fin, une seconde plus tard");
```

```text
Début
Fin, une seconde plus tard
```

`Task.Delay` simule ici une opération longue. Avec les instructions de premier niveau, `await` est utilisable directement dans `Program.cs`.

## Écrire une méthode asynchrone

Une méthode qui utilise `await` doit être marquée **`async`** et renvoyer `Task` (pas de résultat) ou `Task<T>` (résultat de type `T`). Par convention, son nom se termine par **`Async`** :

```csharp
string message = await PreparerMessageAsync("Lucas");
Console.WriteLine(message);

async Task<string> PreparerMessageAsync(string prenom)
{
    await Task.Delay(500);        // par exemple : lecture en base de données
    return $"Bonjour {prenom}, vos données sont prêtes.";
}
```

```text
Bonjour Lucas, vos données sont prêtes.
```

- la méthode déclare `Task<string>` mais fait `return` d'une simple `string` : le compilateur l'enveloppe dans la tâche ;
- l'appelant écrit `await PreparerMessageAsync(…)` pour obtenir la `string`.

| Signature | Quand l'utiliser |
|---|---|
| `async Task Methode()` | opération asynchrone sans résultat |
| `async Task<T> Methode()` | opération asynchrone qui produit un `T` |
| `async void Methode()` | **uniquement** pour les gestionnaires d'événements d'interface ; à éviter ailleurs (ses erreurs ne peuvent pas être interceptées par l'appelant) |

## Les versions asynchrones des fichiers

La plupart des API d'entrée-sortie de .NET existent en version `…Async` :

```csharp
await File.WriteAllTextAsync("message.txt", "bonjour");
string contenu = await File.ReadAllTextAsync("message.txt");
await File.WriteAllTextAsync("message-maj.txt", contenu.ToUpper());
Console.WriteLine(await File.ReadAllTextAsync("message-maj.txt"));
```

```text
BONJOUR
```

On trouve de même `File.ReadAllLinesAsync`, `File.WriteAllLinesAsync`, `StreamReader.ReadLineAsync`, etc.

## Appeler un service web

Le cas d'usage le plus courant est l'appel HTTP avec la classe `HttpClient`. L'exemple ci-dessous illustre la forme du code (l'adresse est fictive : remplacez-la par une API réelle pour l'essayer) :

```csharp
using var client = new HttpClient();
try
{
    string json = await client.GetStringAsync("https://api.exemple.fr/meteo?ville=Lyon");
    Console.WriteLine(json);
}
catch (HttpRequestException ex)
{
    Console.WriteLine($"Requête impossible : {ex.Message}");
}
```

- `GetStringAsync` renvoie une `Task<string>` : le programme reste disponible pendant que le serveur répond ;
- une erreur réseau ou une réponse d'erreur du serveur lève une `HttpRequestException`, que l'on intercepte comme toute exception ;
- dans une vraie application, on **réutilise** une même instance de `HttpClient` plutôt que d'en créer une par requête.

## Lancer plusieurs tâches en parallèle

`await` à la suite exécute les opérations **l'une après l'autre**. Pour lancer plusieurs attentes **en même temps**, on démarre les tâches, puis on attend leur ensemble avec `Task.WhenAll` :

```csharp
var chrono = System.Diagnostics.Stopwatch.StartNew();

Task<int> t1 = TelechargerAsync("Petit fichier", 500);
Task<int> t2 = TelechargerAsync("Gros fichier", 1500);
int[] tailles = await Task.WhenAll(t1, t2);

Console.WriteLine($"Total : {tailles.Sum()} Ko");
Console.WriteLine($"Durée : environ {chrono.ElapsedMilliseconds} ms");

async Task<int> TelechargerAsync(string nom, int dureeMs)
{
    await Task.Delay(dureeMs);           // simule le téléchargement
    Console.WriteLine($"{nom} terminé");
    return dureeMs / 10;                 // taille fictive en Ko
}
```

Ce programme affiche d'abord `Petit fichier terminé`, puis `Gros fichier terminé`, puis `Total : 200 Ko`. La durée affichée est d'environ 1 500 ms (un peu plus selon la machine) : les deux attentes se recouvrent. Avec deux `await` successifs, il aurait fallu environ 2 000 ms.

- `Task.WhenAll` renvoie un tableau des résultats, dans l'ordre des tâches passées ;
- `Task.WhenAny` se termine dès que **la première** tâche est finie.

## Les pièges à éviter

**Oublier `await`.** Sans `await`, la méthode est lancée mais on n'attend ni sa fin, ni ses erreurs. Le compilateur émet un avertissement (`CS4014`) : ne l'ignorez pas.

```csharp
File.WriteAllTextAsync("log.txt", "ok");          // tâche non attendue : risqué
await File.WriteAllTextAsync("log.txt", "ok");    // correct
```

**Bloquer avec `.Result` ou `.Wait()`.** Lire `tache.Result` bloque le fil d'exécution jusqu'à la fin de la tâche : on perd tout l'intérêt de l'asynchrone, et dans certaines applications (interfaces graphiques, anciennes applications ASP.NET) cela peut provoquer un **interblocage**. Règle : **« async jusqu'au bout »** — une méthode qui appelle du code asynchrone devient elle-même `async`.

**Croire que `async` crée un thread.** `async` / `await` n'exécute pas le code « en parallèle » par magie : il libère le fil pendant les **attentes**. Pour un calcul lourd sur le processeur, on utilise `Task.Run`, mais c'est un sujet plus avancé.

**Ne pas pouvoir annuler.** Les méthodes asynchrones de .NET acceptent souvent un `CancellationToken`, qui permet d'interrompre une opération trop longue (par exemple quand l'utilisateur ferme la page). Retenez son existence ; vous l'utiliserez dans les applications web.

## À retenir

- L'asynchrone libère le fil d'exécution pendant les attentes (réseau, disque, base de données).
- `async Task` / `async Task<T>` ; nom en `…Async` ; `await` pour récupérer le résultat.
- Versions asynchrones des API : `File.ReadAllTextAsync`, `HttpClient.GetStringAsync`…
- `Task.WhenAll` attend plusieurs tâches lancées en même temps.
- Jamais de `.Result` ni de `.Wait()` ; pas d'`async void` hors gestionnaires d'événements ; toujours `await`.

## Exercices

### Exercice 1 — Addition asynchrone

Écrivez une méthode `AdditionnerAsync(int a, int b)` qui attend 200 ms puis renvoie la somme. Affichez le résultat pour 20 et 22.

```solution-csharp
int total = await AdditionnerAsync(20, 22);
Console.WriteLine(total);

async Task<int> AdditionnerAsync(int a, int b)
{
    await Task.Delay(200);
    return a + b;
}
```

```text
42
```

### Exercice 2 — Compter les lignes en asynchrone

Écrivez `CompterLignesAsync(string chemin)` qui renvoie le nombre de lignes d'un fichier en utilisant `File.ReadAllLinesAsync`. Testez-la sur un fichier de trois lignes que vous créez avec `File.WriteAllLinesAsync`.

```solution-csharp
await File.WriteAllLinesAsync("courses.txt", new[] { "pain", "lait", "riz" });
Console.WriteLine(await CompterLignesAsync("courses.txt"));

async Task<int> CompterLignesAsync(string chemin)
{
    string[] lignes = await File.ReadAllLinesAsync(chemin);
    return lignes.Length;
}
```

```text
3
```

### Exercice 3 — Trouvez les problèmes

Ce code contient trois mauvaises pratiques. Lesquelles ?

```csharp
async void Sauvegarder(string texte)
{
    File.WriteAllTextAsync("sauvegarde.txt", texte);
}

string Charger()
{
    return File.ReadAllTextAsync("sauvegarde.txt").Result;
}
```

```solution-text
1. async void : l'appelant ne peut ni attendre la fin de Sauvegarder ni intercepter ses erreurs. Il faut async Task SauvegarderAsync(…).
2. WriteAllTextAsync n'est pas attendu : il manque await (avertissement CS4014).
3. .Result bloque le fil d'exécution (risque d'interblocage) : Charger doit devenir async Task<string> ChargerAsync() et utiliser await.
Version corrigée :
async Task SauvegarderAsync(string texte) => await File.WriteAllTextAsync("sauvegarde.txt", texte);
async Task<string> ChargerAsync() => await File.ReadAllTextAsync("sauvegarde.txt");
```
"""

M5_L3 = r"""
## Le projet

Vous allez construire un **gestionnaire de tâches en console** qui mobilise toute la formation :

- **classes, enums et encapsulation** (module 3) pour modéliser une tâche ;
- **collections et LINQ** (module 4) pour stocker, trier et analyser les tâches ;
- **exceptions** (module 4) pour refuser proprement les saisies invalides ;
- **fichiers et async/await** (module 5) pour conserver les tâches d'une exécution à l'autre ;
- **conditions, boucles et méthodes** (modules 1 et 2) pour le menu.

Fonctionnalités attendues :

1. lister les tâches, les non terminées d'abord, par priorité décroissante ;
2. ajouter une tâche avec un titre et une priorité (Basse, Normale, Haute) ;
3. marquer une tâche comme terminée ;
4. supprimer une tâche ;
5. afficher des statistiques ;
6. enregistrer les tâches dans un fichier à la sortie et les recharger au démarrage.

Créez le projet avec `dotnet new console -o GestionTaches`. Pour simplifier la lecture, tout le code tient dans `Program.cs` ; dans un vrai projet, chaque classe irait dans son propre fichier.

## Étape 1 — Modéliser une tâche

Une tâche a un numéro, un titre, une priorité et un état. Le constructeur **valide** le titre : une tâche n'est jamais invalide. Deux méthodes convertissent une tâche vers et depuis une ligne de fichier au format `id;titre;priorite;terminee`.

```csharp
enum Priorite { Basse, Normale, Haute }

class Tache
{
    public int Id { get; }
    public string Titre { get; }
    public Priorite Priorite { get; }
    public bool Terminee { get; private set; }

    public Tache(int id, string titre, Priorite priorite, bool terminee = false)
    {
        if (string.IsNullOrWhiteSpace(titre))
        {
            throw new ArgumentException("Le titre ne peut pas être vide.");
        }
        if (titre.Contains(';'))
        {
            throw new ArgumentException("Le titre ne doit pas contenir de point-virgule.");
        }
        Id = id;
        Titre = titre.Trim();
        Priorite = priorite;
        Terminee = terminee;
    }

    public void Terminer() => Terminee = true;

    public string VersLigne() => $"{Id};{Titre};{Priorite};{Terminee}";

    public static Tache DepuisLigne(string ligne)
    {
        string[] champs = ligne.Split(';');
        if (champs.Length != 4)
        {
            throw new FormatException($"Ligne invalide : {ligne}");
        }
        return new Tache(int.Parse(champs[0]), champs[1], Enum.Parse<Priorite>(champs[2]), bool.Parse(champs[3]));
    }

    public override string ToString() => $"[{(Terminee ? "x" : " ")}] #{Id} {Titre} ({Priorite})";
}
```

Points à remarquer :

- la propriété `Priorite` porte le même nom que son type : C# l'accepte et c'est une pratique courante ;
- `Terminee` n'est modifiable que par `Terminer()` (`private set`) ;
- le point-virgule est interdit dans un titre, car il sert de séparateur dans le fichier ;
- `DepuisLigne` est **statique** : elle fabrique une tâche à partir d'une ligne ; `bool.Parse` lit `True` / `False`, exactement ce qu'écrit `VersLigne`.

## Étape 2 — Le gestionnaire

La classe `GestionnaireTaches` **encapsule** la liste : le reste du programme ne peut pas la modifier directement. Elle attribue les numéros, recherche les tâches et calcule les statistiques avec LINQ.

```csharp
class GestionnaireTaches
{
    private readonly List<Tache> _taches = new();
    private int _prochainId = 1;

    public int Nombre => _taches.Count;

    public Tache Ajouter(string titre, Priorite priorite)
    {
        var tache = new Tache(_prochainId, titre, priorite);
        _taches.Add(tache);
        _prochainId++;
        return tache;
    }

    public IEnumerable<Tache> Lister() =>
        _taches
            .OrderBy(t => t.Terminee)                 // false avant true : à faire d'abord
            .ThenByDescending(t => t.Priorite)        // Haute, Normale, Basse
            .ThenBy(t => t.Id);

    public void Terminer(int id) => Trouver(id).Terminer();

    public void Supprimer(int id) => _taches.Remove(Trouver(id));

    private Tache Trouver(int id) =>
        _taches.FirstOrDefault(t => t.Id == id)
        ?? throw new KeyNotFoundException($"Aucune tâche n°{id}.");

    public List<string> Statistiques()
    {
        int total = _taches.Count;
        int terminees = _taches.Count(t => t.Terminee);
        int pourcentage = total == 0 ? 0 : terminees * 100 / total;
        var lignes = new List<string> { $"{terminees} terminée(s) sur {total} ({pourcentage} %)" };
        foreach (var groupe in _taches.Where(t => !t.Terminee).GroupBy(t => t.Priorite).OrderByDescending(g => g.Key))
        {
            lignes.Add($"À faire, priorité {groupe.Key} : {groupe.Count()}");
        }
        return lignes;
    }
}
```

- `ThenBy` / `ThenByDescending` ajoutent des critères de tri secondaires ;
- un enum se trie selon sa valeur entière : `Haute` (2) passe avant `Basse` (0) en ordre décroissant ;
- `?? throw` lève une exception si `FirstOrDefault` ne trouve rien ;
- le pourcentage est calculé en entiers (division entière), ce qui évite tout problème d'affichage décimal.

## Étape 3 — Enregistrer et recharger

Ajoutez ces deux méthodes **dans** la classe `GestionnaireTaches`. Le chargement construit d'abord une liste temporaire : si une ligne est invalide, l'exception est levée **avant** de toucher aux tâches en mémoire.

```csharp
    public async Task ChargerAsync(string chemin)
    {
        if (!File.Exists(chemin))
        {
            return;                               // premier lancement : rien à charger
        }
        string[] lignes = await File.ReadAllLinesAsync(chemin);
        var chargees = lignes
            .Where(l => !string.IsNullOrWhiteSpace(l))
            .Select(Tache.DepuisLigne)
            .ToList();
        _taches.Clear();
        _taches.AddRange(chargees);
        _prochainId = _taches.Count == 0 ? 1 : _taches.Max(t => t.Id) + 1;
    }

    public async Task SauvegarderAsync(string chemin) =>
        await File.WriteAllLinesAsync(chemin, _taches.Select(t => t.VersLigne()));
```

`Select(Tache.DepuisLigne)` passe directement la méthode statique à `Select`, sans écrire de lambda. Le prochain numéro reprend après le plus grand numéro chargé, pour ne jamais réutiliser un identifiant.

## Étape 4 — Le programme principal

Le code principal se place **en tête** de `Program.cs`, avant les déclarations de l'enum et des classes. Il charge les tâches, affiche un menu en boucle, traite les erreurs de saisie, puis enregistre en quittant.

```csharp
const string Fichier = "taches.txt";
var gestionnaire = new GestionnaireTaches();

try
{
    await gestionnaire.ChargerAsync(Fichier);
}
catch (Exception ex) when (ex is FormatException or ArgumentException or IOException)
{
    Console.WriteLine("Fichier de tâches illisible : démarrage avec une liste vide.");
}
Console.WriteLine($"{gestionnaire.Nombre} tâche(s) chargée(s).");

bool continuer = true;
while (continuer)
{
    Console.WriteLine();
    Console.WriteLine("1. Lister  2. Ajouter  3. Terminer  4. Supprimer  5. Statistiques  0. Quitter");
    Console.Write("Votre choix : ");
    string choix = Console.ReadLine() ?? "0";

    try
    {
        switch (choix.Trim())
        {
            case "1":
                Afficher(gestionnaire.Lister());
                break;
            case "2":
                Console.Write("Titre : ");
                string titre = Console.ReadLine() ?? "";
                Console.Write("Priorité (Basse, Normale, Haute) : ");
                Priorite priorite = LirePriorite(Console.ReadLine());
                Tache nouvelle = gestionnaire.Ajouter(titre, priorite);
                Console.WriteLine($"Ajoutée : {nouvelle}");
                break;
            case "3":
                gestionnaire.Terminer(LireId());
                Console.WriteLine("Tâche terminée.");
                break;
            case "4":
                gestionnaire.Supprimer(LireId());
                Console.WriteLine("Tâche supprimée.");
                break;
            case "5":
                Afficher(gestionnaire.Statistiques());
                break;
            case "0":
                continuer = false;
                break;
            default:
                Console.WriteLine("Choix inconnu.");
                break;
        }
    }
    catch (ArgumentException ex)
    {
        Console.WriteLine($"Erreur : {ex.Message}");
    }
    catch (KeyNotFoundException ex)
    {
        Console.WriteLine($"Erreur : {ex.Message}");
    }
}

await gestionnaire.SauvegarderAsync(Fichier);
Console.WriteLine("Tâches enregistrées. À bientôt !");

static void Afficher<T>(IEnumerable<T> elements)
{
    bool vide = true;
    foreach (T element in elements)
    {
        Console.WriteLine(element);
        vide = false;
    }
    if (vide)
    {
        Console.WriteLine("Aucune tâche.");
    }
}

static int LireId()
{
    Console.Write("Numéro : ");
    if (!int.TryParse(Console.ReadLine(), out int id))
    {
        throw new ArgumentException("Numéro invalide.");
    }
    return id;
}

static Priorite LirePriorite(string? saisie) =>
    Enum.TryParse(saisie?.Trim(), true, out Priorite p) && Enum.IsDefined(p) ? p : Priorite.Normale;
```

Quelques choix expliqués :

- `Afficher<T>` est une méthode **générique** : elle affiche aussi bien des tâches que des lignes de statistiques ;
- `LirePriorite` ignore la casse et revient à `Normale` si la saisie est vide ou inconnue. `Enum.IsDefined` écarte une saisie numérique comme `7`, que `TryParse` accepterait ;
- les erreurs prévisibles (titre vide, numéro inconnu) sont des exceptions interceptées **dans** la boucle : le programme affiche un message et continue ;
- le filtre `when` du chargement n'intercepte que les erreurs attendues d'un fichier abîmé.

## Exemple de session

Au premier lancement, voici un échange possible (les saisies de l'utilisateur suivent les deux-points ; le menu répété est abrégé) :

```text
0 tâche(s) chargée(s).

1. Lister  2. Ajouter  3. Terminer  4. Supprimer  5. Statistiques  0. Quitter
Votre choix : 2
Titre : Réviser LINQ
Priorité (Basse, Normale, Haute) : haute
Ajoutée : [ ] #1 Réviser LINQ (Haute)
...
Votre choix : 2
Titre : Acheter du café
Priorité (Basse, Normale, Haute) : basse
Ajoutée : [ ] #2 Acheter du café (Basse)
...
Votre choix : 2
Titre : Appeler Léa
Priorité (Basse, Normale, Haute) :
Ajoutée : [ ] #3 Appeler Léa (Normale)
...
Votre choix : 3
Numéro : 1
Tâche terminée.
...
Votre choix : 1
[ ] #3 Appeler Léa (Normale)
[ ] #2 Acheter du café (Basse)
[x] #1 Réviser LINQ (Haute)
...
Votre choix : 5
1 terminée(s) sur 3 (33 %)
À faire, priorité Normale : 1
À faire, priorité Basse : 1
...
Votre choix : 4
Numéro : 9
Erreur : Aucune tâche n°9.
...
Votre choix : 0
Tâches enregistrées. À bientôt !
```

Le fichier `taches.txt` contient alors :

```text
1;Réviser LINQ;Haute;True
2;Acheter du café;Basse;False
3;Appeler Léa;Normale;False
```

Au lancement suivant, le programme affiche `3 tâche(s) chargée(s).` et la prochaine tâche ajoutée recevra le numéro 4.

## Tester votre application

Vérifiez au moins ces scénarios, qui exercent chaque partie du code :

| Scénario | Résultat attendu |
|---|---|
| Ajouter une tâche au titre vide | `Erreur : Le titre ne peut pas être vide.` |
| Titre contenant `;` | message d'erreur, aucune tâche créée |
| Priorité `HAUTE`, `haute`, vide, `xyz` | Haute, Haute, Normale, Normale |
| Terminer le numéro `abc` | `Erreur : Numéro invalide.` |
| Supprimer une tâche inexistante | `Erreur : Aucune tâche n°…` |
| Quitter puis relancer | les tâches et leur état sont conservés |
| Abîmer une ligne de `taches.txt` à la main | message « illisible », démarrage avec une liste vide |

## Pour aller plus loin

- **Échéances** : ajoutez une propriété `DateOnly? Echeance` et listez les tâches en retard (attention : l'affichage des dates dépend aussi de la culture).
- **Recherche** : un choix « Rechercher » qui filtre les titres contenant un mot, sans tenir compte de la casse.
- **Format JSON** : remplacez le format `;` par `System.Text.Json.JsonSerializer`, qui gère tous les caractères dans les titres.
- **Organisation** : déplacez `Tache`, `Priorite` et `GestionnaireTaches` dans des fichiers séparés, puis créez une interface `IStockageTaches` avec deux implémentations (fichier texte et JSON) — vous retrouverez le principe des interfaces du module 3.
- **Tests** : créez un projet `dotnet new xunit` et écrivez des tests automatisés pour `GestionnaireTaches` (ajout, tri, statistiques).

## À retenir

- Un programme bien structuré sépare le **modèle** (`Tache`), la **logique** (`GestionnaireTaches`) et l'**interface** (le menu).
- L'encapsulation garantit qu'une tâche est toujours valide et que la liste ne change que par des méthodes contrôlées.
- LINQ exprime tris et statistiques en quelques lignes lisibles.
- Les exceptions ciblées permettent de signaler une erreur sans arrêter le programme.
- `async` / `await` avec `File.ReadAllLinesAsync` et `WriteAllLinesAsync` assure la persistance sans bloquer.
"""

QUIZ_M3 = [
    ("single", "Quelle est la différence entre une classe et un objet ?", None,
     ["Aucune, ce sont deux synonymes", "Une classe est un plan ; un objet est une instance créée à partir de ce plan", "Un objet est un plan ; une classe est une instance", "Une classe ne contient que des méthodes, un objet que des données"], [1],
     "La classe décrit les données et le comportement ; new crée un objet concret (une instance) à partir de cette description."),
    ("single", "Que permet une propriété déclarée public decimal Solde { get; private set; } ?", None,
     ["Lire et modifier Solde depuis n'importe où", "Modifier Solde partout, mais le lire seulement dans la classe", "Ni lire ni modifier Solde hors de la classe", "Lire Solde partout, mais le modifier seulement à l'intérieur de la classe"], [3],
     "get est public, set est private : c'est le schéma typique de l'encapsulation, où seules les méthodes de la classe changent la valeur."),
    ("single", "Qu'affiche ce code ?", "var a = new Produit { Stock = 5 };\nvar b = a;\nb.Stock = 8;\nConsole.WriteLine(a.Stock);\n\nclass Produit { public int Stock { get; set; } }",
     ["5", "0", "8", "Une erreur"], [2],
     "Produit est une classe, donc un type référence : a et b désignent le même objet. Modifier b.Stock modifie aussi ce que voit a."),
    ("single", "À quoi sert un constructeur ?", None,
     ["À initialiser un objet au moment de sa création avec new", "À détruire un objet", "À hériter d'une autre classe", "À rendre une classe statique"], [0],
     "Le constructeur porte le nom de la classe, n'a pas de type de retour et s'exécute lors du new pour rendre l'objet valide dès sa création."),
    ("multiple", "Quelles affirmations sur l'héritage en C# sont exactes ?", None,
     ["Une classe peut hériter de plusieurs classes à la fois.", "Toutes les classes dérivent, directement ou non, de object.", "Une méthode virtual peut être redéfinie avec override.", "On ne peut pas instancier une classe abstract."], [1, 2, 3],
     "C# n'autorise qu'une seule classe de base (mais plusieurs interfaces). Les trois autres affirmations sont exactes."),
    ("single", "Qu'affiche ce code ?", "Animal a = new Chat();\nConsole.WriteLine(a.Crier());\n\nclass Animal { public virtual string Crier() => \"...\"; }\nclass Chat : Animal { public override string Crier() => \"Miaou\"; }",
     ["...", "Animal", "Une erreur de compilation", "Miaou"], [3],
     "C'est le polymorphisme : la variable est de type Animal, mais l'objet réel est un Chat, dont la version redéfinie de Crier s'exécute."),
    ("single", "Quelle est la principale différence entre une interface et une classe abstraite ?", None,
     ["Une interface peut contenir des champs de données", "Une classe abstraite ne peut pas avoir de méthodes", "Une classe peut implémenter plusieurs interfaces, mais n'hériter que d'une seule classe", "Une interface s'instancie avec new"], [2],
     "Une interface est un contrat (« sait faire ») ; une classe peut en implémenter autant que nécessaire, alors qu'elle n'a qu'une seule classe de base."),
    ("single", "Que vaut (int)Couleur.Bleu avec enum Couleur { Rouge, Vert, Bleu } ?", None,
     ["0", "1", "2", "3"], [2],
     "Sans valeur explicite, les membres d'un enum valent 0, 1, 2… dans l'ordre de déclaration : Bleu vaut 2."),
    ("multiple", "Avec record Point(int X, int Y);, quelles affirmations sont exactes ?", None,
     ["new Point(1, 2) == new Point(1, 2) vaut True.", "Les propriétés X et Y sont modifiables après la création.", "p with { X = 5 } crée une copie modifiée.", "Console.WriteLine(new Point(1, 2)) affiche le contenu du record."], [0, 2, 3],
     "Un record compare les valeurs, génère un ToString lisible et se « modifie » par copie avec with. Ses propriétés positionnelles sont en lecture seule (init)."),
    ("true_false", "Une variable de type struct est copiée intégralement lors d'une affectation.", None,
     ["Vrai", "Faux"], [0],
     "Un struct est un type valeur : var b = a; crée une copie indépendante, contrairement à une classe où seule la référence est copiée."),
]

QUIZ_M4 = [
    ("single", "Quelle collection choisir pour retrouver rapidement le prix d'un produit à partir de son code ?", None,
     ["List<decimal>", "HashSet<string>", "Dictionary<string, decimal>", "string[]"], [2],
     "Un dictionnaire associe une clé unique (le code) à une valeur (le prix) et la retrouve sans parcourir toute la collection."),
    ("single", "Que se passe-t-il si l'on lit stock[\"bananes\"] alors que la clé est absente du dictionnaire ?", None,
     ["La valeur 0 est renvoyée", "La clé est créée automatiquement", "null est renvoyé", "Une KeyNotFoundException est levée"], [3],
     "La lecture par indexeur d'une clé absente lève une KeyNotFoundException. Pour lire sans risque, on utilise TryGetValue ou ContainsKey."),
    ("single", "Que renvoie HashSet<string>.Add(\"lea\") si \"lea\" est déjà présent ?", None,
     ["true", "false", "Une exception", "Le nombre d'éléments"], [1],
     "Un HashSet ne contient pas de doublons : Add renvoie false et l'ensemble reste inchangé."),
    ("single", "Que vaut x ?", "string? nom = null;\nint x = nom?.Length ?? -1;",
     ["0", "-1", "null", "Une NullReferenceException est levée"], [1],
     "nom?.Length renvoie null car nom est null (sans erreur) ; l'opérateur ?? fournit alors la valeur de remplacement -1."),
    ("single", "Qu'affiche ce code ?", "var n = new List<int> { 4, 9, 2, 7 };\nConsole.WriteLine(string.Join(\",\", n.Where(x => x > 3).OrderBy(x => x)));",
     ["4,7,9", "9,7,4", "4,9,7", "2,4,7,9"], [0],
     "Where garde 4, 9 et 7 (supérieurs à 3), puis OrderBy les trie par ordre croissant : 4,7,9."),
    ("multiple", "Avec var n = new List<int> { 1, 2, 3 };, quelles expressions valent true ?", None,
     ["n.Any(x => x > 2)", "n.All(x => x > 1)", "n.Contains(2)", "n.Count(x => x % 2 == 1) == 2"], [0, 2, 3],
     "3 est supérieur à 2, 2 est présent, et deux éléments sont impairs (1 et 3). En revanche 1 n'est pas supérieur à 1 : All renvoie false."),
    ("single", "Quelle est la différence entre First et FirstOrDefault quand aucun élément ne correspond ?", None,
     ["Aucune", "First renvoie null, FirstOrDefault lève une exception", "First lève une exception, FirstOrDefault renvoie la valeur par défaut du type", "Les deux renvoient le dernier élément"], [2],
     "First lève une InvalidOperationException si rien ne correspond ; FirstOrDefault renvoie default (0 pour un int, null pour une référence)."),
    ("single", "Qu'affiche ce code ?", "var liste = new List<int> { 1, 2 };\nvar requete = liste.Select(x => x * 10);\nliste.Add(3);\nConsole.WriteLine(requete.Count());",
     ["2", "3", "0", "Une erreur"], [1],
     "Exécution différée : la requête n'est évaluée qu'au moment du Count(), quand la liste contient déjà trois éléments."),
    ("single", "Dans quel ordre faut-il écrire ces deux blocs catch ?", None,
     ["catch (Exception) puis catch (FormatException)", "catch (FormatException) puis catch (Exception)", "L'ordre n'a aucune importance", "On ne peut pas avoir deux catch"], [1],
     "Les catch sont examinés dans l'ordre : le plus précis doit venir en premier, sinon Exception intercepterait tout et le compilateur refuse le code."),
    ("true_false", "Le bloc finally est exécuté même si une exception est levée dans le bloc try.", None,
     ["Vrai", "Faux"], [0],
     "finally s'exécute dans tous les cas, avec ou sans exception ; c'est pourquoi on y libère les ressources."),
]

QUIZ_M5 = [
    ("single", "Que fait File.WriteAllText(\"notes.txt\", \"Bonjour\") si le fichier existe déjà ?", None,
     ["Ajoute « Bonjour » à la fin", "Lève une exception", "Remplace tout le contenu par « Bonjour »", "Ne fait rien"], [2],
     "WriteAllText crée le fichier ou écrase son contenu. Pour ajouter à la fin, il faut AppendAllText."),
    ("single", "Pourquoi utiliser Path.Combine(\"donnees\", \"notes.txt\") plutôt que \"donnees/notes.txt\" ?", None,
     ["C'est plus rapide", "Path.Combine choisit le séparateur adapté au système d'exploitation", "Path.Combine crée le dossier automatiquement", "Path.Combine vérifie que le fichier existe"], [1],
     "Le séparateur de dossiers diffère selon le système (\\ sous Windows, / sous Linux et macOS) ; Path.Combine assemble le chemin correctement."),
    ("single", "Quel est le rôle de using dans using (var writer = new StreamWriter(\"log.txt\")) { … } ?", None,
     ["Importer un espace de noms", "Fermer et libérer automatiquement le flux à la fin du bloc", "Ouvrir le fichier en lecture seule", "Rendre l'écriture asynchrone"], [1],
     "L'instruction using garantit la libération de la ressource (ici la fermeture du fichier) à la fin du bloc, même en cas d'exception."),
    ("multiple", "Quelles exceptions peut-on rencontrer en lisant un fichier ?", None,
     ["FileNotFoundException", "UnauthorizedAccessException", "IOException", "DivideByZeroException"], [0, 1, 2],
     "Fichier absent, droits insuffisants et erreurs d'entrée-sortie sont typiques. DivideByZeroException concerne la division entière par zéro."),
    ("single", "Que renvoie une méthode déclarée async Task<int> CompterAsync() ?", None,
     ["Un int immédiatement", "Rien", "Un tableau d'entiers", "Une tâche qui produira un int ; on récupère l'entier avec await"], [3],
     "Task<int> représente une opération en cours dont le résultat sera un int. await CompterAsync() attend la fin et fournit cet entier."),
    ("single", "Quel est l'intérêt principal de await lors d'un appel réseau ?", None,
     ["Libérer le fil d'exécution pendant l'attente au lieu de le bloquer", "Rendre la requête plus rapide côté serveur", "Exécuter le code sur plusieurs processeurs", "Éviter d'avoir à gérer les erreurs"], [0],
     "L'asynchrone ne rend pas le serveur plus rapide : il évite de bloquer le fil d'exécution pendant l'attente, qui peut servir à autre chose."),
    ("single", "Deux tâches durent environ 1 s et 2 s. Combien de temps prend await Task.WhenAll(t1, t2) si elles ont été lancées ensemble ?", None,
     ["Environ 1 s", "Environ 3 s", "Environ 2 s", "Cela dépend de l'ordre des arguments"], [2],
     "Les deux attentes se recouvrent : WhenAll se termine quand la plus longue est finie, soit environ 2 s (contre 3 s avec deux await successifs)."),
    ("multiple", "Quelles pratiques sont à éviter en programmation asynchrone ?", None,
     ["Lire tache.Result pour obtenir le résultat", "Déclarer async void une méthode ordinaire", "Suffixer les méthodes asynchrones par Async", "Appeler une méthode asynchrone sans await"], [0, 1, 3],
     ".Result bloque le fil (risque d'interblocage), async void empêche d'attendre et d'intercepter les erreurs, et oublier await perd la tâche. Le suffixe Async est au contraire la convention recommandée."),
    ("single", "Dans le mini-projet, pourquoi le titre d'une tâche ne doit-il pas contenir de point-virgule ?", None,
     ["Parce que C# interdit ce caractère dans les chaînes", "Parce que Console.WriteLine ne sait pas l'afficher", "Parce que LINQ ne sait pas le trier", "Parce que le point-virgule sépare les champs dans le fichier de sauvegarde"], [3],
     "Le fichier utilise le format id;titre;priorite;terminee : un point-virgule dans le titre décalerait les champs et rendrait la ligne illisible au rechargement."),
    ("true_false", "Dans le mini-projet, OrderBy(t => t.Terminee) place les tâches non terminées avant les tâches terminées.", None,
     ["Vrai", "Faux"], [0],
     "false est considéré comme inférieur à true : un tri croissant sur Terminee place donc d'abord les tâches non terminées (false)."),
]
