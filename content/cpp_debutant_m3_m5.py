"""Modules 3 à 5 de « C++ pour débutants » (importé par content/cpp_debutant.py)."""

# ---------------------------------------------------------------------------
# Module 3 — Classes et RAII
# ---------------------------------------------------------------------------
M3_L1 = r"""
## De la structure à la classe

En C, une `struct` regroupe des données, et des fonctions séparées les manipulent. En C++, une **classe** réunit les **données** (les *attributs*) et les **fonctions** qui agissent dessus (les *méthodes*). Une variable d'un type classe s'appelle un **objet**.

```cpp
#include <iostream>
#include <string>

struct Point {
    double x;
    double y;

    void deplacer(double dx, double dy) {
        x += dx;
        y += dy;
    }
};

int main() {
    Point p{1.0, 2.0};
    p.deplacer(3.0, -1.0);
    std::cout << "(" << p.x << ", " << p.y << ")\n";
}
```

```text
(4, 1)
```

La méthode `deplacer` est déclarée **dans** la structure : elle accède directement à `x` et `y`, ceux de l'objet sur lequel on l'appelle (`p`). On appelle une méthode avec le point : `objet.methode(…)`.

## L'encapsulation : `public` et `private`

Dans l'exemple précédent, n'importe quel code peut écrire `p.x = …`. Pour un point, ce n'est pas grave. Pour un compte bancaire, si : rien n'empêcherait d'écrire `compte.solde = -5000;`.

L'**encapsulation** consiste à **cacher** les données et à n'autoriser leur modification qu'à travers des méthodes qui vérifient les règles :

```cpp
#include <iostream>
#include <string>

class Compte {
public:
    void deposer(double montant) {
        if (montant > 0) {
            solde_ += montant;
        }
    }

    bool retirer(double montant) {
        if (montant <= 0 || montant > solde_) {
            return false;            // retrait refusé
        }
        solde_ -= montant;
        return true;
    }

    double solde() const {
        return solde_;
    }

private:
    double solde_ = 0.0;
};

int main() {
    Compte compte;
    compte.deposer(100);
    std::cout << std::boolalpha << compte.retirer(30) << '\n';
    std::cout << compte.retirer(500) << '\n';
    std::cout << "Solde : " << compte.solde() << '\n';
}
```

```text
true
false
Solde : 70
```

- `public:` : ce qui suit est accessible de partout (l'**interface** de la classe) ;
- `private:` : ce qui suit n'est accessible **qu'aux méthodes de la classe**. Écrire `compte.solde_ = -5000;` dans `main` est une erreur de compilation ;
- `double solde_ = 0.0;` : un **initialiseur de membre**, la valeur de départ de l'attribut.

La règle que la classe protège (« le solde n'est jamais négatif ») s'appelle un **invariant**. Grâce à `private`, seul le code de la classe peut le briser : en cas de bug, vous savez où chercher.

> Convention : beaucoup de projets distinguent les attributs privés par un suffixe `_` (`solde_`) ou un préfixe `m_` (`m_solde`). Choisissez une convention et respectez-la.

## `struct` ou `class` ?

En C++, `struct` et `class` sont presque identiques. La seule différence : les membres d'une `struct` sont **publics** par défaut, ceux d'une `class` **privés** par défaut.

| Utilisez | Quand |
|---|---|
| `struct` | un simple regroupement de données, sans règle à protéger (`Point`, `Date` d'affichage) |
| `class` | un objet avec un invariant et des méthodes qui le garantissent (`Compte`, `Panier`) |

## Les méthodes `const`

La méthode `solde()` est suivie du mot-clé `const` : elle **promet de ne pas modifier** l'objet. C'est indispensable pour l'appeler sur un objet constant ou une référence constante :

```cpp
#include <iostream>
#include <string>

class Produit {
public:
    std::string nom = "Clavier";
    double prix = 49.9;

    double prixTtc() const {          // ne modifie rien : const
        return prix * 1.2;
    }
};

void afficher(const Produit& p) {     // référence constante
    std::cout << p.nom << " : " << p.prixTtc() << " euros TTC\n";
}

int main() {
    Produit clavier;
    afficher(clavier);
}
```

```text
Clavier : 59.88 euros TTC
```

Si `prixTtc()` n'était pas marquée `const`, l'appel `p.prixTtc()` sur la référence constante serait refusé. Règle simple : **toute méthode qui ne modifie pas l'objet doit être `const`**.

## Définir les méthodes hors de la classe

Pour des méthodes longues, on **déclare** la méthode dans la classe et on la **définit** ensuite, avec l'opérateur de portée `::`. C'est la forme utilisée dans les projets, avec la déclaration de classe dans un fichier `.h` et les définitions dans un `.cpp`.

```cpp
#include <iostream>

class Rectangle {
public:
    double largeur = 0;
    double hauteur = 0;

    double aire() const;
    double perimetre() const;
};

double Rectangle::aire() const {
    return largeur * hauteur;
}

double Rectangle::perimetre() const {
    return 2 * (largeur + hauteur);
}

int main() {
    Rectangle r;
    r.largeur = 4;
    r.hauteur = 2.5;
    std::cout << r.aire() << ' ' << r.perimetre() << '\n';
}
```

```text
10 13
```

`Rectangle::aire` se lit « la méthode `aire` de la classe `Rectangle` ».

## Le pointeur `this`

Dans une méthode, le mot-clé `this` est un pointeur vers l'objet courant. On s'en sert rarement explicitement, mais il permet par exemple de renvoyer l'objet lui-même pour **enchaîner** les appels :

```cpp
#include <iostream>

class Compteur {
public:
    Compteur& ajouter(int n) {
        valeur_ += n;
        return *this;            // l'objet lui-même, par référence
    }
    int valeur() const { return valeur_; }

private:
    int valeur_ = 0;
};

int main() {
    Compteur c;
    c.ajouter(5).ajouter(10).ajouter(1);
    std::cout << c.valeur() << '\n';
}
```

```text
16
```

## À retenir

- Une classe réunit attributs et méthodes ; un objet est une variable de ce type.
- `private` cache les données, `public` expose l'interface : c'est l'encapsulation.
- La classe garantit ses **invariants** en contrôlant toute modification.
- `struct` : public par défaut ; `class` : privé par défaut.
- Toute méthode qui ne modifie pas l'objet est marquée `const`.

## Exercices

### Exercice 1 — Classe `Thermostat`

Écrivez une classe `Thermostat` dont la température de consigne (privée, initialement 19) ne peut être réglée qu'entre 10 et 30 via `regler(int)` ; une valeur hors limites est ignorée. Ajoutez une méthode `consigne() const`.

```solution-cpp
#include <iostream>

class Thermostat {
public:
    void regler(int temperature) {
        if (temperature >= 10 && temperature <= 30) {
            consigne_ = temperature;
        }
    }
    int consigne() const { return consigne_; }

private:
    int consigne_ = 19;
};

int main() {
    Thermostat t;
    t.regler(22);
    t.regler(45);          // ignoré
    std::cout << t.consigne() << '\n';
}
```

```text
22
```

### Exercice 2 — Panier

Écrivez une classe `Panier` qui stocke des prix dans un `std::vector<double>` privé, avec `ajouter(double)`, `nombreArticles() const` et `total() const`.

```solution-cpp
#include <iostream>
#include <vector>

class Panier {
public:
    void ajouter(double prix) {
        if (prix > 0) {
            prix_.push_back(prix);
        }
    }
    std::size_t nombreArticles() const { return prix_.size(); }
    double total() const {
        double somme = 0;
        for (double p : prix_) {
            somme += p;
        }
        return somme;
    }

private:
    std::vector<double> prix_;
};

int main() {
    Panier panier;
    panier.ajouter(12.5);
    panier.ajouter(7.25);
    std::cout << panier.nombreArticles() << " articles, " << panier.total() << " euros\n";
}
```

```text
2 articles, 19.75 euros
```

### Exercice 3 — Pourquoi `private` ?

Un collègue propose de rendre `solde_` public « pour simplifier ». Que répondez-vous ?

```solution-text
Un attribut public peut être modifié de n'importe où (compte.solde_ = -5000), ce qui permet de briser
l'invariant « solde jamais négatif » sans passer par les contrôles de retirer(). En le gardant privé,
seules les méthodes de la classe le modifient : la règle est garantie, et l'on pourra changer la
représentation interne plus tard sans modifier le code qui utilise la classe.
```
"""

M3_L2 = r"""
## Le constructeur : un objet valide dès sa création

Un **constructeur** est une méthode spéciale, du même nom que la classe et sans type de retour, appelée automatiquement à la création de l'objet. Son rôle : garantir que l'objet est **valide dès le départ**.

```cpp
#include <iostream>
#include <string>

class Etudiant {
public:
    Etudiant(std::string nom, int annee)
        : nom_{std::move(nom)}, annee_{annee} {
    }

    void presenter() const {
        std::cout << nom_ << ", inscrit(e) en " << annee_ << '\n';
    }

private:
    std::string nom_;
    int annee_;
};

int main() {
    Etudiant e{"Amina Diallo", 2025};
    e.presenter();
}
```

```text
Amina Diallo, inscrit(e) en 2025
```

La partie `: nom_{…}, annee_{annee}` est la **liste d'initialisation** : elle initialise les attributs **avant** l'exécution du corps du constructeur. C'est la forme à privilégier (plutôt qu'une affectation dans le corps) : elle évite une initialisation suivie d'une affectation, et c'est la seule possible pour les attributs `const` ou références.

`std::move(nom)` (en-tête `<utility>`, inclus ici par `<string>`) **déplace** le texte reçu dans l'attribut au lieu de le copier. Nous expliquons le déplacement dans la leçon suivante ; retenez la forme « paramètre par valeur + `std::move` » pour les chaînes reçues par un constructeur.

> Les attributs sont initialisés dans **l'ordre de leur déclaration dans la classe**, pas dans l'ordre de la liste. Écrivez la liste dans le même ordre pour éviter les surprises (g++ avertit sinon, avec `-Wall`).

## Plusieurs constructeurs et constructeur par défaut

Les constructeurs se surchargent comme les fonctions. Un constructeur sans paramètre est le **constructeur par défaut** :

```cpp
#include <iostream>

class Duree {
public:
    Duree() = default;                              // 0 minute
    explicit Duree(int minutes) : minutes_{minutes} {}
    Duree(int heures, int minutes) : minutes_{heures * 60 + minutes} {}

    int minutes() const { return minutes_; }

private:
    int minutes_ = 0;
};

int main() {
    Duree a;
    Duree b{90};
    Duree c{1, 45};
    std::cout << a.minutes() << ' ' << b.minutes() << ' ' << c.minutes() << '\n';
}
```

```text
0 90 105
```

- `= default` demande au compilateur de générer le constructeur par défaut ; il utilise ici l'initialiseur `minutes_ = 0` ;
- dès que vous écrivez un constructeur, le compilateur ne génère plus le constructeur par défaut : il faut le demander ;
- `explicit` interdit les **conversions implicites** : sans lui, une fonction attendant une `Duree` accepterait un simple `int` (`attendre(90)`), ce qui masque souvent une erreur. Marquez `explicit` les constructeurs à un seul paramètre.

## Refuser un objet invalide : les exceptions

Que faire si on demande `Etudiant{"", 2025}` ? Un constructeur ne renvoie rien : pour signaler l'erreur, il **lève une exception** avec `throw`. L'objet n'est alors pas créé, et l'exception remonte jusqu'à un bloc `try … catch` qui la traite.

```cpp
#include <iostream>
#include <stdexcept>
#include <string>

class Note {
public:
    explicit Note(double valeur) : valeur_{valeur} {
        if (valeur < 0 || valeur > 20) {
            throw std::invalid_argument("note hors de l'intervalle 0-20");
        }
    }
    double valeur() const { return valeur_; }

private:
    double valeur_;
};

int main() {
    try {
        Note a{15.5};
        std::cout << "Note créée : " << a.valeur() << '\n';
        Note b{25};
        std::cout << "Cette ligne n'est jamais affichée\n";
    } catch (const std::invalid_argument& e) {
        std::cout << "Erreur : " << e.what() << '\n';
    }
    std::cout << "Le programme continue\n";
}
```

```text
Note créée : 15.5
Erreur : note hors de l'intervalle 0-20
Le programme continue
```

- `throw` interrompt immédiatement l'exécution et remonte les appels jusqu'au premier `catch` compatible ;
- on intercepte une exception **par référence constante** (`const std::invalid_argument& e`) ; `e.what()` renvoie le message ;
- l'en-tête `<stdexcept>` fournit des exceptions standard : `std::invalid_argument`, `std::out_of_range`, `std::runtime_error`… et toutes dérivent de `std::exception`, que l'on peut intercepter en dernier recours ;
- une exception non interceptée termine le programme.

> Les exceptions servent aux situations **exceptionnelles** (donnée invalide, fichier introuvable) ; pas au déroulement normal du programme.

## Le destructeur et la durée de vie

Le **destructeur** `~NomDeLaClasse()` est appelé automatiquement quand l'objet **disparaît**. Pour une variable locale, c'est à la fin du bloc `{ }` où elle est déclarée. Observons-le :

```cpp
#include <iostream>
#include <string>

class Trace {
public:
    explicit Trace(std::string nom) : nom_{std::move(nom)} {
        std::cout << "Construction de " << nom_ << '\n';
    }
    ~Trace() {
        std::cout << "Destruction de " << nom_ << '\n';
    }

private:
    std::string nom_;
};

int main() {
    Trace a{"A"};
    {
        Trace b{"B"};
        Trace c{"C"};
        std::cout << "Fin du bloc intérieur\n";
    }
    std::cout << "Fin de main\n";
}
```

```text
Construction de A
Construction de B
Construction de C
Fin du bloc intérieur
Destruction de C
Destruction de B
Fin de main
Destruction de A
```

Deux règles fondamentales :

1. la destruction est **automatique** et **déterministe** : on sait exactement quand elle a lieu (pas de ramasse-miettes comme en Java ou en Python) ;
2. les objets d'un même bloc sont détruits **dans l'ordre inverse** de leur construction.

Ces deux propriétés sont la base de la technique RAII, sujet de la leçon suivante.

## Afficher un objet avec `<<`

On peut définir l'opérateur `<<` pour afficher un objet comme un type de base : c'est la **surcharge d'opérateur**.

```cpp
#include <iostream>

class Fraction {
public:
    Fraction(int numerateur, int denominateur)
        : num_{numerateur}, den_{denominateur} {}
    int num() const { return num_; }
    int den() const { return den_; }

private:
    int num_;
    int den_;
};

std::ostream& operator<<(std::ostream& flux, const Fraction& f) {
    return flux << f.num() << '/' << f.den();
}

int main() {
    Fraction f{3, 4};
    std::cout << "f = " << f << '\n';
}
```

```text
f = 3/4
```

La fonction reçoit le flux par référence et le **renvoie**, ce qui permet d'enchaîner les `<<`.

## À retenir

- Le constructeur rend l'objet valide dès sa création ; initialisez les attributs dans la **liste d'initialisation**.
- `= default` pour le constructeur par défaut ; `explicit` sur les constructeurs à un paramètre.
- Une donnée invalide → `throw std::invalid_argument(…)` ; interception avec `try { } catch (const … & e) { }`.
- Le destructeur `~Classe()` est appelé automatiquement à la fin de la portée, dans l'ordre inverse des constructions.
- `operator<<` permet d'afficher un objet avec `std::cout`.

## Exercices

### Exercice 1 — Produit validé

Écrivez une classe `Produit` dont le constructeur reçoit un nom et un prix, et lève `std::invalid_argument` si le prix est négatif. Testez avec un prix valide puis un prix de `-3`.

```solution-cpp
#include <iostream>
#include <stdexcept>
#include <string>

class Produit {
public:
    Produit(std::string nom, double prix) : nom_{std::move(nom)}, prix_{prix} {
        if (prix < 0) {
            throw std::invalid_argument("prix négatif pour " + nom_);
        }
    }
    const std::string& nom() const { return nom_; }

private:
    std::string nom_;
    double prix_;
};

int main() {
    try {
        Produit souris{"Souris", 19.9};
        std::cout << souris.nom() << " créé\n";
        Produit erreur{"Écran", -3};
    } catch (const std::invalid_argument& e) {
        std::cout << "Refusé : " << e.what() << '\n';
    }
}
```

```text
Souris créé
Refusé : prix négatif pour Écran
```

### Exercice 2 — Prédisez l'affichage

Avec la classe `Trace` de la leçon, qu'affiche ce `main` ? `Trace x{"X"}; for (int i = 0; i < 2; ++i) { Trace t{"T"}; }`

```solution-cpp
#include <iostream>
#include <string>

class Trace {
public:
    explicit Trace(std::string nom) : nom_{std::move(nom)} {
        std::cout << "Construction de " << nom_ << '\n';
    }
    ~Trace() {
        std::cout << "Destruction de " << nom_ << '\n';
    }

private:
    std::string nom_;
};

int main() {
    Trace x{"X"};
    for (int i = 0; i < 2; ++i) {
        Trace t{"T"};
    }
}
```

```text
Construction de X
Construction de T
Destruction de T
Construction de T
Destruction de T
Destruction de X
```

À chaque tour, `t` est créé puis détruit à la fin du bloc de la boucle ; `x` est détruit en dernier, à la fin de `main`.

### Exercice 3 — Affichage d'une durée

Ajoutez à la classe `Duree` un `operator<<` qui affiche `1 h 45 min` pour 105 minutes.

```solution-cpp
#include <iostream>

class Duree {
public:
    explicit Duree(int minutes) : minutes_{minutes} {}
    int minutes() const { return minutes_; }

private:
    int minutes_;
};

std::ostream& operator<<(std::ostream& flux, const Duree& d) {
    return flux << d.minutes() / 60 << " h " << d.minutes() % 60 << " min";
}

int main() {
    std::cout << Duree{105} << '\n';
}
```

```text
1 h 45 min
```
"""

M3_L3 = r"""
## Le problème : les ressources gérées à la main

Une **ressource** est quelque chose qu'il faut acquérir puis **rendre** : de la mémoire allouée, un fichier ouvert, une connexion réseau, un verrou. En C, et en C++ « à l'ancienne », on écrit :

```cpp
#include <iostream>

int calculer(bool erreur) {
    int* tableau = new int[1000];   // acquisition
    if (erreur) {
        return -1;                  // oubli : la mémoire n'est jamais libérée !
    }
    tableau[0] = 42;
    int resultat = tableau[0];
    delete[] tableau;               // libération
    return resultat;
}

int main() {
    std::cout << calculer(false) << '\n';
    std::cout << calculer(true) << '\n';
}
```

```text
42
-1
```

Le programme fonctionne en apparence, mais le second appel provoque une **fuite de mémoire** (*memory leak*) : le `return` anticipé saute le `delete[]`. Même problème si une exception est levée entre l'acquisition et la libération. Plus le code grandit, plus il y a de chemins de sortie, et plus il est difficile de n'en oublier aucun.

## La solution : RAII

**RAII** (*Resource Acquisition Is Initialization*, « l'acquisition d'une ressource est une initialisation ») est **l'idée centrale du C++** :

1. on confie chaque ressource à un **objet** ;
2. le **constructeur** acquiert la ressource ;
3. le **destructeur** la libère.

Comme le destructeur est appelé automatiquement à la fin de la portée — quelle que soit la sortie : fin normale, `return`, exception — la ressource est **toujours** libérée. Voici une classe RAII minimale, qui simule une connexion :

```cpp
#include <iostream>
#include <stdexcept>
#include <string>

class Connexion {
public:
    explicit Connexion(std::string serveur) : serveur_{std::move(serveur)} {
        std::cout << "Ouverture de " << serveur_ << '\n';
    }
    ~Connexion() {
        std::cout << "Fermeture de " << serveur_ << '\n';
    }
    Connexion(const Connexion&) = delete;            // pas de copie
    Connexion& operator=(const Connexion&) = delete;

private:
    std::string serveur_;
};

void traiter(bool echec) {
    Connexion c{"serveur.exemple.fr"};
    if (echec) {
        throw std::runtime_error("traitement impossible");
    }
    std::cout << "Traitement terminé\n";
}

int main() {
    traiter(false);
    try {
        traiter(true);
    } catch (const std::runtime_error& e) {
        std::cout << "Erreur : " << e.what() << '\n';
    }
}
```

```text
Ouverture de serveur.exemple.fr
Traitement terminé
Fermeture de serveur.exemple.fr
Ouverture de serveur.exemple.fr
Fermeture de serveur.exemple.fr
Erreur : traitement impossible
```

Lors du second appel, l'exception quitte `traiter`, et **la connexion est fermée avant même** que le `catch` ne s'exécute. Les lignes `= delete` interdisent la copie : deux objets qui croiraient posséder la même connexion la fermeraient deux fois.

## Vous utilisez déjà RAII

`std::string` et `std::vector` sont des classes RAII : elles allouent leur mémoire et la libèrent dans leur destructeur. Les fichiers aussi : `std::ofstream` (écriture) et `std::ifstream` (lecture), en-tête `<fstream>`, ferment le fichier automatiquement.

```cpp
#include <fstream>
#include <iostream>
#include <string>

int main() {
    {
        std::ofstream fichier{"notes.txt"};
        if (!fichier) {
            std::cout << "Impossible de créer le fichier\n";
            return 1;
        }
        fichier << "Amina 15\n" << "Lucas 12\n";
    }   // fermeture automatique ici : les données sont écrites

    std::ifstream lecture{"notes.txt"};
    std::string nom;
    int note = 0;
    while (lecture >> nom >> note) {
        std::cout << nom << " : " << note << '\n';
    }
}
```

```text
Amina : 15
Lucas : 12
```

Aucun `fclose` : la fermeture a lieu à la fin du bloc. Et la lecture utilise la même syntaxe que `std::cin`.

## `std::unique_ptr` : un propriétaire unique

Quand un objet doit être alloué dynamiquement (taille inconnue, objet polymorphe au module 5, durée de vie à contrôler), on n'écrit plus `new`/`delete` : on utilise un **pointeur intelligent** (*smart pointer*), en-tête `<memory>`.

`std::unique_ptr<T>` **possède** l'objet pointé et le détruit dans son destructeur :

```cpp
#include <iostream>
#include <memory>
#include <string>

class Document {
public:
    explicit Document(std::string titre) : titre_{std::move(titre)} {
        std::cout << "Création de " << titre_ << '\n';
    }
    ~Document() { std::cout << "Destruction de " << titre_ << '\n'; }
    const std::string& titre() const { return titre_; }

private:
    std::string titre_;
};

int main() {
    auto doc = std::make_unique<Document>("Rapport");
    std::cout << "Titre : " << doc->titre() << '\n';

    std::unique_ptr<Document> autre = std::move(doc);   // transfert de propriété
    std::cout << std::boolalpha << (doc == nullptr) << '\n';
    std::cout << "Fin de main\n";
}
```

```text
Création de Rapport
Titre : Rapport
true
Fin de main
Destruction de Rapport
```

- `std::make_unique<T>(arguments)` crée l'objet et son propriétaire en une étape ;
- `->` accède aux membres, comme avec un pointeur ordinaire ;
- un `unique_ptr` **ne se copie pas** (il n'y a qu'un propriétaire) : `auto autre = doc;` ne compile pas ;
- il se **déplace** avec `std::move` : la propriété passe à `autre`, et `doc` devient vide (`nullptr`).

## Le déplacement en deux mots

**Déplacer** un objet, c'est transférer ses ressources vers un autre au lieu de les dupliquer. Pour un `std::vector` d'un million d'éléments, la copie duplique le million d'éléments ; le déplacement se contente de transférer le bloc mémoire. Après `std::move`, l'objet source reste valide mais dans un état non précisé (vide, en pratique pour `std::string` et `std::vector`) : ne l'utilisez plus sans lui réaffecter une valeur.

## `std::shared_ptr` : la propriété partagée

Plus rarement, plusieurs objets doivent **partager** la propriété d'une ressource. `std::shared_ptr` compte ses propriétaires et détruit l'objet quand le dernier disparaît :

```cpp
#include <iostream>
#include <memory>
#include <string>

int main() {
    auto config = std::make_shared<std::string>("mode=production");
    std::cout << config.use_count() << '\n';
    {
        auto copie = config;                 // copie autorisée : 2 propriétaires
        std::cout << config.use_count() << '\n';
    }
    std::cout << config.use_count() << '\n';
    std::cout << *config << '\n';
}
```

```text
1
2
1
mode=production
```

> Préférez `unique_ptr` par défaut : il ne coûte rien de plus qu'un pointeur brut. N'utilisez `shared_ptr` que si la propriété est **réellement** partagée.

## La règle du zéro

Si vos attributs sont des types RAII (`std::string`, `std::vector`, `std::unique_ptr`…), vous n'avez à écrire **ni destructeur, ni constructeur de copie, ni opérateur d'affectation** : ceux générés par le compilateur font la bonne chose. C'est la **règle du zéro**. Écrire un destructeur n'est nécessaire que dans une classe qui gère elle-même une ressource brute (comme `Connexion`) ; il faut alors aussi décider du sort de la copie et du déplacement (règle « des trois » ou « des cinq »).

Un pointeur brut `T*` reste acceptable pour **observer** un objet sans le posséder (paramètre optionnel, par exemple). Ce qui disparaît du C++ moderne, ce sont les `new` et `delete` écrits à la main.

## À retenir

- RAII : le constructeur acquiert la ressource, le destructeur la libère, quelle que soit la sortie de la portée.
- `std::string`, `std::vector`, `std::ofstream`/`std::ifstream` sont des classes RAII.
- `std::make_unique<T>(…)` : propriétaire unique, non copiable, déplaçable avec `std::move`.
- `std::make_shared<T>(…)` : propriété partagée, comptée ; à utiliser seulement si nécessaire.
- Règle du zéro : avec des attributs RAII, pas de destructeur à écrire ; plus de `new`/`delete` à la main.

## Exercices

### Exercice 1 — Corrigez la fuite

Réécrivez la fonction `calculer` du début de la leçon sans `new` ni `delete`.

```solution-cpp
#include <iostream>
#include <vector>

int calculer(bool erreur) {
    std::vector<int> tableau(1000);   // 1000 entiers initialisés à 0
    if (erreur) {
        return -1;                    // le vector est libéré automatiquement
    }
    tableau[0] = 42;
    return tableau[0];
}

int main() {
    std::cout << calculer(false) << '\n';
    std::cout << calculer(true) << '\n';
}
```

```text
42
-1
```

Attention aux parenthèses : `std::vector<int>(1000)` crée 1000 éléments, alors que `std::vector<int>{1000}` crée un seul élément valant 1000.

### Exercice 2 — Chronomètre de portée

Écrivez une classe RAII `Section` qui affiche `>> début de <nom>` à sa construction et `<< fin de <nom>` à sa destruction, et utilisez-la dans deux blocs imbriqués.

```solution-cpp
#include <iostream>
#include <string>

class Section {
public:
    explicit Section(std::string nom) : nom_{std::move(nom)} {
        std::cout << ">> début de " << nom_ << '\n';
    }
    ~Section() { std::cout << "<< fin de " << nom_ << '\n'; }
    Section(const Section&) = delete;
    Section& operator=(const Section&) = delete;

private:
    std::string nom_;
};

int main() {
    Section principale{"chargement"};
    {
        Section interne{"lecture du fichier"};
    }
}
```

```text
>> début de chargement
>> début de lecture du fichier
<< fin de lecture du fichier
<< fin de chargement
```

### Exercice 3 — unique_ptr ou shared_ptr ?

Pour chaque cas, choisissez : (a) un objet `Partie` créé dynamiquement et possédé par une seule classe `Jeu` ; (b) une image en cache utilisée par plusieurs fenêtres, qui doit rester en mémoire tant qu'au moins une fenêtre l'affiche.

```solution-text
(a) std::unique_ptr<Partie> : un seul propriétaire, coût nul, destruction automatique avec le Jeu.
(b) std::shared_ptr<Image> : plusieurs propriétaires ; l'image est détruite quand la dernière fenêtre
    qui la référence disparaît.
```
"""

# ---------------------------------------------------------------------------
# Module 4 — La bibliothèque standard
# ---------------------------------------------------------------------------
M4_L1 = r"""
## La bibliothèque standard en un coup d'œil

La **bibliothèque standard** du C++ fournit des **conteneurs** (des structures pour stocker des données), des **algorithmes** (trier, chercher, compter…) et des **itérateurs** qui relient les deux. Ces composants sont des **modèles** (*templates*) : `std::vector<int>`, `std::vector<std::string>`… le type des éléments est donné entre chevrons.

Ils sont testés, efficaces et connus de tous les développeurs C++ : avant d'écrire une structure de données vous-même, cherchez si elle existe déjà.

## `std::vector`, encore plus loin

```cpp
#include <iostream>
#include <string>
#include <vector>

struct Livre {
    std::string titre;
    int annee;
};

int main() {
    std::vector<Livre> livres;
    livres.reserve(3);                          // prévoit la place pour 3 éléments
    livres.push_back(Livre{"Les Misérables", 1862});
    livres.emplace_back("Germinal", 1885);      // construit l'élément sur place

    std::vector<int> v{10, 20, 30, 40};
    v.insert(v.begin() + 1, 15);                // insère à l'indice 1
    v.erase(v.begin() + 3);                     // supprime l'indice 3
    for (int x : v) std::cout << x << ' ';
    std::cout << '\n' << livres.size() << " livres, capacité " << livres.capacity() << '\n';
}
```

```text
10 15 20 40
2 livres, capacité 3
```

- `reserve(n)` réserve la mémoire à l'avance : utile quand on connaît le nombre d'éléments, pour éviter des réallocations successives ;
- `emplace_back(arguments)` construit l'élément directement dans le vector ;
- `insert` et `erase` prennent une **position** sous forme d'itérateur (`v.begin() + i`, voir leçon suivante). Ils décalent tous les éléments suivants : sur un grand vector, ils sont coûteux au milieu, rapides à la fin.

> Les éléments d'un vector sont **contigus** en mémoire, ce qui le rend très rapide à parcourir : c'est pourquoi il reste le meilleur choix dans la grande majorité des cas, même face à des structures théoriquement plus adaptées.

## `std::array` : taille fixe

Quand la taille est connue à la compilation, `std::array<T, N>` (en-tête `<array>`) remplace le tableau du C, sans aucun surcoût, mais avec `size()`, `at()` et la copie :

```cpp
#include <array>
#include <iostream>

int main() {
    std::array<int, 7> ventes{12, 8, 15, 9, 20, 25, 5};
    int total = 0;
    for (int v : ventes) total += v;
    std::cout << ventes.size() << " jours, " << total << " ventes\n";
}
```

```text
7 jours, 94 ventes
```

## `std::map` : associer des clés à des valeurs

`std::map<Cle, Valeur>` (en-tête `<map>`) est un **dictionnaire** : il associe chaque clé unique à une valeur, et conserve les clés **triées**.

```cpp
#include <iostream>
#include <map>
#include <string>

int main() {
    std::map<std::string, int> stock;
    stock["pommes"] = 50;
    stock["bananes"] = 30;
    stock["cerises"] = 12;
    stock["pommes"] -= 5;                      // modification

    for (const auto& [produit, quantite] : stock) {
        std::cout << produit << " : " << quantite << '\n';
    }

    if (stock.contains("kiwis")) {
        std::cout << "Kiwis en stock\n";
    } else {
        std::cout << "Pas de kiwis\n";
    }
    std::cout << stock.size() << " produits\n";
}
```

```text
bananes : 30
cerises : 12
pommes : 45
Pas de kiwis
3 produits
```

- la boucle d'intervalle donne des paires clé-valeur, que la liaison structurée `[produit, quantite]` sépare ; l'ordre est **alphabétique** (tri des clés) ;
- `contains(cle)` (C++20) teste la présence d'une clé ; avant C++20, on utilisait `find(cle) != stock.end()` ;
- `at(cle)` lève `std::out_of_range` si la clé est absente.

> Piège : `stock["kiwis"]` en **lecture** crée la clé `"kiwis"` avec la valeur 0 si elle n'existe pas ! Pour tester une présence, utilisez `contains` ou `find`, jamais `[]`.

Cette particularité de `[]` est en revanche idéale pour **compter** :

```cpp
#include <iostream>
#include <map>
#include <sstream>
#include <string>

int main() {
    std::istringstream texte{"le chat et le chien et le lapin"};
    std::map<std::string, int> frequences;
    std::string mot;
    while (texte >> mot) {
        ++frequences[mot];        // crée la clé à 0 si besoin, puis ajoute 1
    }
    for (const auto& [m, n] : frequences) {
        std::cout << m << " " << n << '\n';
    }
}
```

```text
chat 1
chien 1
et 2
lapin 1
le 3
```

## `std::unordered_map` : sans ordre, plus rapide en moyenne

`std::unordered_map` (en-tête `<unordered_map>`) s'utilise comme `std::map`, mais range les clés dans une **table de hachage** : la recherche est en moyenne en temps constant, plus rapide qu'une `map` sur de gros volumes, mais l'**ordre de parcours n'est pas défini** (il peut varier d'une implémentation à l'autre).

```cpp
#include <iostream>
#include <string>
#include <unordered_map>

int main() {
    std::unordered_map<std::string, std::string> capitales{
        {"France", "Paris"}, {"Italie", "Rome"}, {"Japon", "Tokyo"}};
    std::cout << capitales.at("Italie") << '\n';
    std::cout << capitales.count("Espagne") << '\n';
}
```

```text
Rome
0
```

## `std::set` : des valeurs uniques et triées

`std::set<T>` (en-tête `<set>`) stocke des valeurs **sans doublon**, triées :

```cpp
#include <iostream>
#include <set>
#include <string>

int main() {
    std::set<std::string> tags{"cpp", "web", "cpp", "algo", "web"};
    tags.insert("debutant");
    for (const auto& t : tags) std::cout << t << ' ';
    std::cout << '\n' << tags.size() << " tags distincts\n";
}
```

```text
algo cpp debutant web
4 tags distincts
```

## Quel conteneur choisir ?

| Besoin | Conteneur |
|---|---|
| une liste, cas général | `std::vector` |
| une taille fixe connue à la compilation | `std::array` |
| associer clé → valeur, parcours trié | `std::map` |
| associer clé → valeur, recherche rapide, ordre indifférent | `std::unordered_map` |
| un ensemble de valeurs uniques | `std::set` (ou `std::unordered_set`) |

La bibliothèque propose aussi `std::deque` (ajouts rapides aux deux extrémités), `std::list` (liste chaînée, rarement le bon choix) ou `std::queue` et `std::stack` (files et piles).

## À retenir

- `std::vector` par défaut ; `reserve`, `emplace_back`, `insert`, `erase`.
- `std::array<T, N>` remplace les tableaux du C de taille fixe.
- `std::map` : clés triées ; `++m[cle]` pour compter ; `contains` ou `find` pour tester une clé.
- `std::unordered_map` : recherche rapide, ordre de parcours non défini.
- `std::set` : valeurs uniques et triées.

## Exercices

### Exercice 1 — Annuaire

Créez une `std::map<std::string, std::string>` associant trois prénoms à des emails en `@exemple.fr`, puis affichez l'email de `"Sofia"` s'il existe, et `Inconnu` pour `"Paul"`.

```solution-cpp
#include <iostream>
#include <map>
#include <string>

void chercher(const std::map<std::string, std::string>& annuaire, const std::string& nom) {
    auto it = annuaire.find(nom);
    if (it != annuaire.end()) {
        std::cout << nom << " : " << it->second << '\n';
    } else {
        std::cout << nom << " : Inconnu\n";
    }
}

int main() {
    std::map<std::string, std::string> annuaire{
        {"Amina", "amina@exemple.fr"},
        {"Lucas", "lucas@exemple.fr"},
        {"Sofia", "sofia@exemple.fr"}};
    chercher(annuaire, "Sofia");
    chercher(annuaire, "Paul");
}
```

```text
Sofia : sofia@exemple.fr
Paul : Inconnu
```

`find` renvoie un itérateur vers la paire trouvée (`it->first` est la clé, `it->second` la valeur), ou `end()` si la clé est absente.

### Exercice 2 — Lettres distinctes

Affichez les lettres distinctes du mot `"programmation"`, triées, à l'aide d'un `std::set<char>`.

```solution-cpp
#include <iostream>
#include <set>
#include <string>

int main() {
    std::string mot = "programmation";
    std::set<char> lettres(mot.begin(), mot.end());
    for (char c : lettres) std::cout << c;
    std::cout << '\n';
}
```

```text
agimnoprt
```

### Exercice 3 — Total par catégorie

Avec les dépenses `{"loyer", 800}, {"courses", 60}, {"transport", 45}, {"courses", 85}`, calculez le total par catégorie dans une `std::map`.

```solution-cpp
#include <iostream>
#include <map>
#include <string>
#include <utility>
#include <vector>

int main() {
    std::vector<std::pair<std::string, int>> depenses{
        {"loyer", 800}, {"courses", 60}, {"transport", 45}, {"courses", 85}};
    std::map<std::string, int> totaux;
    for (const auto& [categorie, montant] : depenses) {
        totaux[categorie] += montant;
    }
    for (const auto& [categorie, total] : totaux) {
        std::cout << categorie << " : " << total << '\n';
    }
}
```

```text
courses : 145
loyer : 800
transport : 45
```
"""

M4_L2 = r"""
## Les itérateurs : des positions dans un conteneur

Un **itérateur** désigne une **position** dans un conteneur. Il s'utilise comme un pointeur : `*it` donne l'élément, `++it` avance d'une position.

- `c.begin()` désigne le premier élément ;
- `c.end()` désigne la position **juste après** le dernier (ce n'est pas un élément : ne le déréférencez jamais).

```cpp
#include <iostream>
#include <vector>

int main() {
    std::vector<int> v{3, 1, 4};
    for (auto it = v.begin(); it != v.end(); ++it) {
        std::cout << *it << ' ';
    }
    std::cout << '\n';
}
```

```text
3 1 4
```

La boucle d'intervalle `for (int x : v)` fait exactement cela, en plus lisible. Les itérateurs prennent tout leur intérêt avec les **algorithmes** : un algorithme reçoit un intervalle `[début, fin)` et fonctionne avec **n'importe quel** conteneur qui fournit des itérateurs.

## Trier, inverser, chercher

L'en-tête `<algorithm>` regroupe plus d'une centaine d'algorithmes. Les plus courants :

```cpp
#include <algorithm>
#include <iostream>
#include <vector>

int main() {
    std::vector<int> v{42, 7, 19, 7, 3, 25};

    std::sort(v.begin(), v.end());
    for (int x : v) std::cout << x << ' ';
    std::cout << '\n';

    std::reverse(v.begin(), v.end());
    for (int x : v) std::cout << x << ' ';
    std::cout << '\n';

    std::cout << "Nombre de 7 : " << std::count(v.begin(), v.end(), 7) << '\n';

    auto it = std::find(v.begin(), v.end(), 19);
    if (it != v.end()) {
        std::cout << "19 trouvé à l'indice " << it - v.begin() << '\n';
    }
}
```

```text
3 7 7 19 25 42
42 25 19 7 7 3
Nombre de 7 : 2
19 trouvé à l'indice 2
```

- `std::sort` trie par ordre croissant ;
- `std::find` renvoie un itérateur vers le premier élément égal, ou `end()` s'il n'y en a pas : **testez toujours** le résultat ;
- la différence de deux itérateurs d'un vector donne une distance, donc un indice.

## Minimum, maximum et somme

```cpp
#include <algorithm>
#include <iostream>
#include <numeric>
#include <vector>

int main() {
    std::vector<double> prix{19.9, 5.5, 42.0, 12.6};

    auto plusCher = std::max_element(prix.begin(), prix.end());
    auto moinsCher = std::min_element(prix.begin(), prix.end());
    double total = std::accumulate(prix.begin(), prix.end(), 0.0);

    std::cout << "Max : " << *plusCher << ", min : " << *moinsCher << '\n';
    std::cout << "Total : " << total << '\n';
}
```

```text
Max : 42, min : 5.5
Total : 80
```

`std::accumulate` (en-tête `<numeric>`) additionne les éléments à partir d'une valeur initiale. **Piège** : le type du résultat est celui de la valeur initiale. Avec `0` (un `int`) au lieu de `0.0`, chaque somme intermédiaire serait convertie en entier et le résultat faux.

`min_element` et `max_element` renvoient des **itérateurs** (on lit la valeur avec `*`), ce qui permet aussi de connaître la position.

## Les versions « ranges » (C++20)

C++20 a ajouté dans l'espace de noms `std::ranges` des versions des algorithmes qui prennent **directement le conteneur**, sans `begin()`/`end()` :

```cpp
#include <algorithm>
#include <iostream>
#include <string>
#include <vector>

int main() {
    std::vector<std::string> noms{"Lucas", "Amina", "Sofia", "Karim"};
    std::ranges::sort(noms);
    for (const auto& n : noms) std::cout << n << ' ';
    std::cout << '\n';

    auto it = std::ranges::find(noms, "Sofia");
    std::cout << std::boolalpha << (it != noms.end()) << '\n';
    std::cout << std::ranges::count(noms, "Paul") << '\n';
}
```

```text
Amina Karim Lucas Sofia
true
0
```

Moins verbeuses et moins sujettes aux erreurs (impossible de mélanger les itérateurs de deux conteneurs), ces versions sont à privilégier quand votre compilateur prend en charge C++20. Vous rencontrerez cependant longtemps la forme classique dans le code existant.

## Supprimer des éléments

Supprimer toutes les occurrences d'une valeur dans un vector se faisait autrefois avec l'idiome « *erase-remove* ». C++20 fournit des fonctions directes, `std::erase` et `std::erase_if` :

```cpp
#include <iostream>
#include <vector>

int main() {
    std::vector<int> v{5, 0, 8, 0, 3, 0};
    auto retires = std::erase(v, 0);       // supprime tous les 0
    std::cout << retires << " éléments supprimés : ";
    for (int x : v) std::cout << x << ' ';
    std::cout << '\n';
}
```

```text
3 éléments supprimés : 5 8 3
```

`std::erase_if` supprime les éléments qui vérifient une **condition** : nous l'utiliserons avec les lambdas dans la leçon suivante.

> Ne supprimez jamais d'éléments d'un vector **pendant** une boucle d'intervalle sur ce même vector : la suppression invalide les itérateurs utilisés par la boucle, ce qui est un comportement indéfini.

## Éliminer les doublons

`std::unique` regroupe les doublons **consécutifs** : on trie donc d'abord, puis on efface la fin :

```cpp
#include <algorithm>
#include <iostream>
#include <vector>

int main() {
    std::vector<int> v{4, 2, 4, 1, 2, 4};
    std::sort(v.begin(), v.end());
    v.erase(std::unique(v.begin(), v.end()), v.end());
    for (int x : v) std::cout << x << ' ';
    std::cout << '\n';
}
```

```text
1 2 4
```

`std::unique` ne change pas la taille du vector : il déplace les valeurs à garder au début et renvoie un itérateur vers la nouvelle « fin », que l'on passe à `erase`.

## Pourquoi utiliser les algorithmes ?

- Le **nom** dit l'intention : `std::count` se lit mieux qu'une boucle avec un compteur.
- Ils sont **testés** et optimisés.
- Ils fonctionnent sur **tous** les conteneurs : `std::find` marche sur un `std::vector`, une `std::list` ou un `std::array`.

## À retenir

- Un itérateur est une position : `*it`, `++it` ; `end()` est après le dernier élément.
- `<algorithm>` : `sort`, `reverse`, `find`, `count`, `min_element`, `max_element`, `unique`.
- `<numeric>` : `accumulate` ; attention au type de la valeur initiale (`0.0` pour des `double`).
- C++20 : `std::ranges::sort(v)`, `std::ranges::find(v, x)` ; `std::erase(v, x)`, `std::erase_if`.
- Testez toujours le résultat de `find` contre `end()`.

## Exercices

### Exercice 1 — Médiane

Triez `{12, 3, 19, 8, 15}` et affichez la valeur centrale.

```solution-cpp
#include <algorithm>
#include <iostream>
#include <vector>

int main() {
    std::vector<int> v{12, 3, 19, 8, 15};
    std::ranges::sort(v);
    std::cout << "Médiane : " << v[v.size() / 2] << '\n';
}
```

```text
Médiane : 12
```

### Exercice 2 — Écart de températures

Avec `{14.5, 18.0, 9.5, 21.0, 16.5}`, affichez la température maximale, minimale et l'écart entre les deux.

```solution-cpp
#include <algorithm>
#include <iostream>
#include <vector>

int main() {
    std::vector<double> t{14.5, 18.0, 9.5, 21.0, 16.5};
    double maxi = *std::max_element(t.begin(), t.end());
    double mini = *std::min_element(t.begin(), t.end());
    std::cout << maxi << ' ' << mini << " écart " << maxi - mini << '\n';
}
```

```text
21 9.5 écart 11.5
```

Le déréférencement `*` est sûr ici car le vector n'est pas vide ; sur un vector vide, `max_element` renverrait `end()`.

### Exercice 3 — Corrigez la somme

Ce code affiche `6` au lieu de `7.5`. Pourquoi ? `std::vector<double> v{2.5, 2.5, 2.5}; std::cout << std::accumulate(v.begin(), v.end(), 0);`

```solution-cpp
#include <iostream>
#include <numeric>
#include <vector>

int main() {
    std::vector<double> v{2.5, 2.5, 2.5};
    std::cout << std::accumulate(v.begin(), v.end(), 0.0) << '\n';
}
```

```text
7.5
```

Avec `0`, la valeur initiale est un `int` : chaque somme intermédiaire est convertie en entier (2, puis 4, puis 6). Avec `0.0`, le calcul se fait en `double`.
"""

M4_L3 = r"""
## Qu'est-ce qu'une lambda ?

Une **lambda** est une **fonction anonyme** écrite directement là où on en a besoin. Sa syntaxe :

`[captures](paramètres) { corps }`

```cpp
#include <iostream>
#include <string>

int main() {
    auto carre = [](int n) { return n * n; };
    auto saluer = [](const std::string& prenom) {
        std::cout << "Bonjour " << prenom << '\n';
    };
    std::cout << carre(7) << '\n';
    saluer("Emma");
}
```

```text
49
Bonjour Emma
```

On stocke une lambda dans une variable `auto` (son type exact est généré par le compilateur), puis on l'appelle comme une fonction. Le type de retour est déduit du `return`.

Leur vrai intérêt : **personnaliser les algorithmes** de la bibliothèque standard.

## Lambdas et algorithmes

Beaucoup d'algorithmes ont une variante `_if` qui prend un **prédicat** (une fonction qui renvoie `bool`) :

```cpp
#include <algorithm>
#include <iostream>
#include <vector>

int main() {
    std::vector<int> notes{12, 8, 15, 19, 10, 6};

    auto validees = std::ranges::count_if(notes, [](int n) { return n >= 10; });
    std::cout << validees << " notes validées\n";

    auto it = std::ranges::find_if(notes, [](int n) { return n < 10; });
    if (it != notes.end()) {
        std::cout << "Première note insuffisante : " << *it << '\n';
    }

    bool toutesPositives = std::ranges::all_of(notes, [](int n) { return n >= 0; });
    std::cout << std::boolalpha << toutesPositives << '\n';
}
```

```text
4 notes validées
Première note insuffisante : 8
true
```

| Algorithme | Rôle |
|---|---|
| `count_if` | compte les éléments qui vérifient le prédicat |
| `find_if` | premier élément qui le vérifie |
| `all_of`, `any_of`, `none_of` | tous, au moins un, aucun |
| `std::erase_if(v, pred)` | supprime ceux qui le vérifient |

## Trier selon un critère

`std::sort` accepte un **comparateur** : une lambda qui reçoit deux éléments et renvoie `true` si le premier doit être placé **avant** le second.

```cpp
#include <algorithm>
#include <iostream>
#include <string>
#include <vector>

struct Etudiant {
    std::string nom;
    double moyenne;
};

int main() {
    std::vector<Etudiant> promo{
        {"Lucas", 12.5}, {"Amina", 16.0}, {"Karim", 9.5}, {"Sofia", 14.0}};

    std::ranges::sort(promo, [](const Etudiant& a, const Etudiant& b) {
        return a.moyenne > b.moyenne;          // ordre décroissant
    });

    for (const auto& e : promo) {
        std::cout << e.nom << " " << e.moyenne << '\n';
    }
}
```

```text
Amina 16
Sofia 14
Lucas 12.5
Karim 9.5
```

Les paramètres sont des `const Etudiant&` : comme pour toute fonction, on évite de copier des objets.

Les versions `ranges` acceptent aussi une **projection** : `std::ranges::sort(promo, {}, &Etudiant::moyenne);` trie par moyenne croissante, sans écrire de comparateur (`{}` désigne le comparateur par défaut, « plus petit que »).

## Les captures : utiliser des variables extérieures

Par défaut, une lambda n'a **pas accès** aux variables locales qui l'entourent. Les **captures**, entre crochets, les lui donnent :

```cpp
#include <algorithm>
#include <iostream>
#include <vector>

int main() {
    std::vector<int> ventes{120, 45, 300, 80, 210};
    int seuil = 100;

    auto grosses = std::ranges::count_if(ventes, [seuil](int v) { return v > seuil; });
    std::cout << grosses << " ventes au-dessus de " << seuil << '\n';

    int total = 0;
    std::ranges::for_each(ventes, [&total](int v) { total += v; });
    std::cout << "Total : " << total << '\n';
}
```

```text
3 ventes au-dessus de 100
Total : 755
```

| Capture | Effet |
|---|---|
| `[seuil]` | copie de `seuil` (lecture seule dans la lambda) |
| `[&total]` | référence vers `total` (la lambda peut le modifier) |
| `[=]` | copie de toutes les variables utilisées |
| `[&]` | référence vers toutes les variables utilisées |
| `[this]` | accès aux membres de l'objet courant (dans une méthode) |

> Préférez les captures **explicites** (`[seuil, &total]`) : on voit d'un coup d'œil ce que la lambda utilise. Et méfiez-vous des captures par référence dans une lambda conservée plus longtemps que les variables capturées : elle utiliserait des variables détruites.

## Transformer et filtrer

`std::ranges::transform` applique une fonction à chaque élément et écrit le résultat ailleurs ; `std::erase_if` filtre « sur place » :

```cpp
#include <algorithm>
#include <iostream>
#include <string>
#include <vector>

int main() {
    std::vector<double> prixHt{10.0, 25.0, 4.5};
    std::vector<double> prixTtc(prixHt.size());
    std::ranges::transform(prixHt, prixTtc.begin(), [](double p) { return p * 1.2; });
    for (double p : prixTtc) std::cout << p << ' ';
    std::cout << '\n';

    std::vector<std::string> fichiers{"cours.pdf", "photo.jpg", "notes.pdf", "video.mp4"};
    std::erase_if(fichiers, [](const std::string& f) { return !f.ends_with(".pdf"); });
    for (const auto& f : fichiers) std::cout << f << ' ';
    std::cout << '\n';
}
```

```text
12 30 5.4
cours.pdf notes.pdf
```

Le vector de destination `prixTtc` doit avoir **la bonne taille** avant `transform` : l'algorithme écrit dans des cases existantes, il n'en crée pas.

## Stocker une lambda : `std::function`

Pour passer une lambda à **votre** fonction ou la ranger dans un conteneur, on utilise `std::function<TypeRetour(Paramètres)>` (en-tête `<functional>`) :

```cpp
#include <functional>
#include <iostream>
#include <map>
#include <string>

int main() {
    std::map<std::string, std::function<double(double, double)>> operations{
        {"+", [](double a, double b) { return a + b; }},
        {"*", [](double a, double b) { return a * b; }},
        {"max", [](double a, double b) { return a > b ? a : b; }}};

    for (const auto& [nom, f] : operations) {
        std::cout << nom << " -> " << f(6, 4) << '\n';
    }
}
```

```text
* -> 24
+ -> 10
max -> 6
```

`std::function` a un petit coût à l'exécution : pour un simple paramètre de fonction, on peut aussi utiliser `auto` comme type de paramètre (C++20), qui accepte n'importe quelle lambda sans ce coût.

## À retenir

- Lambda : `[captures](paramètres) { corps }`, stockée dans une variable `auto`.
- Prédicats avec `count_if`, `find_if`, `all_of`, `any_of`, `none_of`, `std::erase_if`.
- `sort` avec un comparateur `(a, b) -> bool` : `true` si `a` passe avant `b`.
- Captures : `[x]` par copie, `[&x]` par référence ; préférez les captures explicites.
- `std::function<R(A…)>` pour stocker une lambda dans une variable ou un conteneur.

## Exercices

### Exercice 1 — Mots courts

Avec `{"cpp", "algorithme", "lambda", "map", "conteneur"}`, comptez les mots de moins de 4 caractères avec `count_if`.

```solution-cpp
#include <algorithm>
#include <iostream>
#include <string>
#include <vector>

int main() {
    std::vector<std::string> mots{"cpp", "algorithme", "lambda", "map", "conteneur"};
    auto n = std::ranges::count_if(mots, [](const std::string& m) { return m.size() < 4; });
    std::cout << n << '\n';
}
```

```text
2
```

### Exercice 2 — Tri par longueur puis alphabétique

Triez `{"poire", "kiwi", "banane", "figue", "noix"}` par longueur croissante, et par ordre alphabétique à longueur égale.

```solution-cpp
#include <algorithm>
#include <iostream>
#include <string>
#include <vector>

int main() {
    std::vector<std::string> fruits{"poire", "kiwi", "banane", "figue", "noix"};
    std::ranges::sort(fruits, [](const std::string& a, const std::string& b) {
        if (a.size() != b.size()) {
            return a.size() < b.size();
        }
        return a < b;
    });
    for (const auto& f : fruits) std::cout << f << ' ';
    std::cout << '\n';
}
```

```text
kiwi noix figue poire banane
```

### Exercice 3 — Remise conditionnelle

Avec `std::vector<double> prix{80, 15, 120, 40}` et `double remise = 0.1`, appliquez la remise (capturée) aux seuls prix supérieurs à 50, sur place, avec `std::ranges::for_each`.

```solution-cpp
#include <algorithm>
#include <iostream>
#include <vector>

int main() {
    std::vector<double> prix{80, 15, 120, 40};
    double remise = 0.1;
    std::ranges::for_each(prix, [remise](double& p) {
        if (p > 50) {
            p *= 1 - remise;
        }
    });
    for (double p : prix) std::cout << p << ' ';
    std::cout << '\n';
}
```

```text
72 15 108 40
```

Le paramètre `double& p` est une référence : la lambda modifie directement les éléments du vector.
"""

# ---------------------------------------------------------------------------
# Module 5 — Héritage, polymorphisme et mini-projet
# ---------------------------------------------------------------------------
M5_L1 = r"""
## L'idée de l'héritage

L'**héritage** permet de définir une classe à partir d'une autre : la **classe dérivée** (ou *fille*) reçoit les attributs et méthodes de la **classe de base** (ou *mère*), et y ajoute ses propres éléments. Il exprime une relation « **est un** » : un `Salarie` **est un** `Employe`, une `Voiture` **est un** `Vehicule`.

```cpp
#include <iostream>
#include <string>

class Vehicule {
public:
    explicit Vehicule(std::string immatriculation)
        : immatriculation_{std::move(immatriculation)} {}

    void afficher() const {
        std::cout << "Véhicule " << immatriculation_ << '\n';
    }
    const std::string& immatriculation() const { return immatriculation_; }

private:
    std::string immatriculation_;
};

class Voiture : public Vehicule {
public:
    Voiture(std::string immatriculation, int places)
        : Vehicule{std::move(immatriculation)}, places_{places} {}

    int places() const { return places_; }

private:
    int places_;
};

int main() {
    Voiture v{"AB-123-CD", 5};
    v.afficher();                          // hérité de Vehicule
    std::cout << v.places() << " places\n";
}
```

```text
Véhicule AB-123-CD
5 places
```

- `class Voiture : public Vehicule` : `Voiture` hérite **publiquement** de `Vehicule` ; ce qui est public dans `Vehicule` reste public dans `Voiture`. C'est la forme d'héritage à utiliser presque toujours ;
- le constructeur de `Voiture` appelle celui de `Vehicule` **dans sa liste d'initialisation** : la partie « base » de l'objet est construite en premier.

## Ce que la classe dérivée peut voir : `protected`

Les membres **privés** de la base existent dans l'objet dérivé, mais la classe dérivée n'y a **pas accès** directement : `Voiture` doit passer par `immatriculation()`. Le niveau intermédiaire `protected` ouvre l'accès aux classes dérivées seulement :

| Niveau | La classe elle-même | Classes dérivées | Reste du programme |
|---|---|---|---|
| `public` | oui | oui | oui |
| `protected` | oui | oui | non |
| `private` | oui | non | non |

> Préférez garder les **attributs** privés et offrir des méthodes `protected` ou `public` : si une classe dérivée peut modifier directement un attribut, la base ne peut plus garantir ses invariants.

## Ordre de construction et de destruction

```cpp
#include <iostream>

class Base {
public:
    Base() { std::cout << "Construction Base\n"; }
    ~Base() { std::cout << "Destruction Base\n"; }
};

class Derivee : public Base {
public:
    Derivee() { std::cout << "Construction Derivee\n"; }
    ~Derivee() { std::cout << "Destruction Derivee\n"; }
};

int main() {
    Derivee d;
    std::cout << "--- objet prêt ---\n";
}
```

```text
Construction Base
Construction Derivee
--- objet prêt ---
Destruction Derivee
Destruction Base
```

La base est construite **avant** la partie dérivée, et détruite **après** : la classe dérivée peut ainsi compter sur une base valide pendant toute sa vie.

## Redéfinir une méthode… et sa limite

Une classe dérivée peut déclarer une méthode du même nom que dans la base. Mais attention à ce qui se passe quand on manipule l'objet **à travers une référence vers la base** :

```cpp
#include <iostream>
#include <string>

class Employe {
public:
    explicit Employe(std::string nom) : nom_{std::move(nom)} {}
    double salaireMensuel() const { return 2000; }
    const std::string& nom() const { return nom_; }

private:
    std::string nom_;
};

class Manager : public Employe {
public:
    using Employe::Employe;                    // reprend les constructeurs de Employe
    double salaireMensuel() const { return 3500; }
};

void afficherPaie(const Employe& e) {
    std::cout << e.nom() << " : " << e.salaireMensuel() << '\n';
}

int main() {
    Manager m{"Sofia"};
    std::cout << "Direct : " << m.salaireMensuel() << '\n';
    afficherPaie(m);
}
```

```text
Direct : 3500
Sofia : 2000
```

Appelée directement sur `m`, la version de `Manager` est utilisée. Mais dans `afficherPaie`, qui reçoit un `const Employe&`, c'est la version d'`Employe` qui est appelée : le compilateur choisit la méthode d'après le **type déclaré** (`Employe`), pas d'après l'objet réel. On dit que la méthode de `Manager` **masque** celle de la base sans la remplacer.

Passer un `Manager` là où on attend un `Employe&` est permis, puisqu'un manager **est un** employé. Pour que l'appel choisisse la bonne version selon l'objet réel, il faut le mot-clé `virtual` : c'est le **polymorphisme**, sujet de la leçon suivante.

`using Employe::Employe;` est un raccourci : `Manager` hérite des constructeurs d'`Employe` au lieu de les réécrire.

## Héritage ou composition ?

L'héritage est une relation forte. Une autre façon de réutiliser du code est la **composition** : une classe **contient** un objet d'une autre classe (relation « **a un** »).

```cpp
#include <iostream>
#include <string>

class Moteur {
public:
    explicit Moteur(int puissance) : puissance_{puissance} {}
    int puissance() const { return puissance_; }

private:
    int puissance_;
};

class Voiture {
public:
    Voiture(std::string modele, int puissance)
        : modele_{std::move(modele)}, moteur_{puissance} {}
    void decrire() const {
        std::cout << modele_ << ", " << moteur_.puissance() << " ch\n";
    }

private:
    std::string modele_;
    Moteur moteur_;              // une voiture A UN moteur
};

int main() {
    Voiture v{"Citadine", 90};
    v.decrire();
}
```

```text
Citadine, 90 ch
```

Une voiture n'**est** pas un moteur, elle **a** un moteur : la composition est le bon choix. Règle générale : **préférez la composition**, et réservez l'héritage aux vraies relations « est un », surtout quand vous avez besoin de polymorphisme.

## À retenir

- `class Fille : public Mere` : la fille hérite des membres de la mère (relation « est un »).
- Le constructeur dérivé appelle celui de la base dans sa liste d'initialisation ; `using Base::Base;` hérite des constructeurs.
- Base construite en premier, détruite en dernier.
- `private` : invisible pour les dérivées ; `protected` : visible pour elles seulement.
- Sans `virtual`, une méthode est choisie d'après le type déclaré ; préférez la composition quand la relation est « a un ».

## Exercices

### Exercice 1 — Animal et Chien

Écrivez une classe `Animal` (nom privé, méthode `nom() const`) et une classe `Chien` qui en hérite et ajoute `aboyer() const` affichant `<nom> : Wouf !`.

```solution-cpp
#include <iostream>
#include <string>

class Animal {
public:
    explicit Animal(std::string nom) : nom_{std::move(nom)} {}
    const std::string& nom() const { return nom_; }

private:
    std::string nom_;
};

class Chien : public Animal {
public:
    using Animal::Animal;
    void aboyer() const { std::cout << nom() << " : Wouf !\n"; }
};

int main() {
    Chien rex{"Rex"};
    rex.aboyer();
}
```

```text
Rex : Wouf !
```

### Exercice 2 — Est un ou a un ?

Pour chaque paire, choisissez héritage ou composition : (a) `Facture` et `LigneDeFacture` ; (b) `CompteEpargne` et `Compte` ; (c) `Ordinateur` et `Clavier`.

```solution-text
(a) Composition : une facture A des lignes (par exemple un std::vector<LigneDeFacture>).
(b) Héritage : un compte épargne EST un compte, avec des règles en plus.
(c) Composition : un ordinateur A un clavier.
```

### Exercice 3 — Prédisez l'affichage

Avec les classes `Employe` et `Manager` de la leçon, qu'affiche `Manager m{"Lucas"}; const Employe& e = m; std::cout << e.salaireMensuel();` et pourquoi ?

```solution-text
2000. La référence e est de type const Employe& : sans virtual, le compilateur appelle
Employe::salaireMensuel d'après le type déclaré, même si l'objet réel est un Manager.
```
"""

M5_L2 = r"""
## Le polymorphisme avec `virtual`

Le **polymorphisme** (du grec « plusieurs formes ») permet d'écrire du code qui manipule des objets **à travers leur classe de base**, tout en appelant la méthode **de leur classe réelle**. En C++, on l'obtient en déclarant la méthode `virtual` dans la base et en la redéfinissant avec `override` dans les dérivées :

```cpp
#include <iostream>
#include <string>

class Employe {
public:
    explicit Employe(std::string nom) : nom_{std::move(nom)} {}
    virtual ~Employe() = default;
    virtual double salaireMensuel() const { return 2000; }
    const std::string& nom() const { return nom_; }

private:
    std::string nom_;
};

class Manager : public Employe {
public:
    using Employe::Employe;
    double salaireMensuel() const override { return 3500; }
};

void afficherPaie(const Employe& e) {
    std::cout << e.nom() << " : " << e.salaireMensuel() << '\n';
}

int main() {
    Employe a{"Lucas"};
    Manager b{"Sofia"};
    afficherPaie(a);
    afficherPaie(b);
}
```

```text
Lucas : 2000
Sofia : 3500
```

Cette fois, `afficherPaie` appelle la version de `Manager` pour Sofia : le choix se fait **à l'exécution**, d'après l'objet réel. On parle de **liaison dynamique** (*dynamic dispatch*). Elle ne fonctionne qu'à travers une **référence** ou un **pointeur** vers la base.

> Si l'on passait l'`Employe` **par valeur** (`void afficherPaie(Employe e)`), la partie `Manager` serait « tranchée » lors de la copie (*object slicing*) et c'est la version d'`Employe` qui serait appelée. Passez toujours les objets polymorphes par référence ou par pointeur.

## Toujours écrire `override`

Le mot-clé `override` (C++11) demande au compilateur de vérifier que la méthode **redéfinit bien** une méthode virtuelle de la base. Sans lui, une faute de frappe ou un `const` oublié créerait silencieusement une **nouvelle** méthode, et le polymorphisme ne fonctionnerait pas — sans aucune erreur. Avec `override`, c'est une erreur de compilation. Écrivez-le systématiquement.

Le mot-clé `final` interdit, lui, toute redéfinition ou dérivation supplémentaire (`class Manager final : public Employe`).

## Classes abstraites et méthodes virtuelles pures

Souvent, la classe de base n'a pas de comportement par défaut sensé : quelle est l'aire d'une « forme » en général ? On déclare alors une **méthode virtuelle pure** avec `= 0`. Une classe qui en possède une est **abstraite** : on ne peut pas créer d'objet de ce type, seulement de ses classes dérivées, qui **doivent** redéfinir la méthode.

```cpp
#include <iostream>
#include <memory>
#include <numbers>
#include <string>
#include <vector>

class Forme {
public:
    virtual ~Forme() = default;
    virtual double aire() const = 0;            // virtuelle pure
    virtual std::string nom() const = 0;
};

class Rectangle : public Forme {
public:
    Rectangle(double l, double h) : l_{l}, h_{h} {}
    double aire() const override { return l_ * h_; }
    std::string nom() const override { return "Rectangle"; }

private:
    double l_;
    double h_;
};

class Cercle : public Forme {
public:
    explicit Cercle(double rayon) : r_{rayon} {}
    double aire() const override { return std::numbers::pi * r_ * r_; }
    std::string nom() const override { return "Cercle"; }

private:
    double r_;
};

int main() {
    std::vector<std::unique_ptr<Forme>> formes;
    formes.push_back(std::make_unique<Rectangle>(4, 2.5));
    formes.push_back(std::make_unique<Cercle>(1));
    formes.push_back(std::make_unique<Rectangle>(3, 3));

    double total = 0;
    for (const auto& f : formes) {
        std::cout << f->nom() << " : " << f->aire() << '\n';
        total += f->aire();
    }
    std::cout << "Aire totale : " << total << '\n';
}
```

```text
Rectangle : 10
Cercle : 3.14159
Rectangle : 9
Aire totale : 22.1416
```

Points clés de ce programme :

- une **collection polymorphe** se stocke sous la forme `std::vector<std::unique_ptr<Base>>` : on ne peut pas mettre directement des `Forme` dans un vector (elle est abstraite, et les objets seraient tranchés) ;
- les `unique_ptr` détruisent automatiquement chaque forme à la fin de `main` : aucun `delete` ;
- `std::numbers::pi` (en-tête `<numbers>`, C++20) fournit la constante π ;
- `Forme` définit une **interface** : le code de `main` ne connaît que `aire()` et `nom()`. Ajouter une classe `Triangle` ne demande aucune modification de ce code.

## Le destructeur virtuel : indispensable

Quand un objet dérivé est détruit **à travers un pointeur vers la base** (ce que fait `unique_ptr<Forme>`), seul un destructeur **virtuel** garantit que le destructeur de la classe dérivée est appelé. Sans lui, le comportement est indéfini (en pratique, les ressources de la partie dérivée ne sont pas libérées).

```cpp
#include <iostream>
#include <memory>

class Base {
public:
    virtual ~Base() { std::cout << "~Base\n"; }
};

class Fichier : public Base {
public:
    ~Fichier() override { std::cout << "~Fichier : fermeture\n"; }
};

int main() {
    std::unique_ptr<Base> p = std::make_unique<Fichier>();
}
```

```text
~Fichier : fermeture
~Base
```

> Règle : **toute classe destinée à servir de base polymorphe a un destructeur virtuel**, au minimum `virtual ~Base() = default;`. Avec `-Wall`, g++ signale un `delete` explicite à travers un pointeur vers une classe polymorphe sans destructeur virtuel, mais pas forcément la même erreur commise via un `unique_ptr` : ne comptez pas sur le compilateur, appliquez la règle.

## Quand utiliser le polymorphisme ?

| Situation | Outil |
|---|---|
| des objets de types différents traités de manière uniforme (formes, paiements, notifications) | classe de base abstraite + `virtual` |
| réutiliser du code sans relation « est un » | composition |
| un simple choix entre quelques valeurs | `enum class` + `switch` |

Le polymorphisme a un léger coût (un appel indirect) et complique un peu le code : utilisez-le quand il simplifie vraiment l'ajout de nouveaux cas.

## À retenir

- `virtual` dans la base + `override` dans la dérivée = choix de la méthode à l'exécution.
- Le polymorphisme passe par une **référence** ou un **pointeur** ; une copie tranche l'objet.
- `= 0` déclare une méthode virtuelle pure ; la classe devient abstraite (une interface).
- Collection polymorphe : `std::vector<std::unique_ptr<Base>>`.
- Toute base polymorphe a un destructeur virtuel : `virtual ~Base() = default;`.

## Exercices

### Exercice 1 — Notifications

Créez une interface `Notification` (méthode virtuelle pure `envoyer(const std::string&) const`) et deux implémentations `Email` et `Sms` qui affichent `[Email] …` et `[SMS] …`. Envoyez `Cours disponible` par les deux canaux à l'aide d'un vector de `unique_ptr`.

```solution-cpp
#include <iostream>
#include <memory>
#include <string>
#include <vector>

class Notification {
public:
    virtual ~Notification() = default;
    virtual void envoyer(const std::string& message) const = 0;
};

class Email : public Notification {
public:
    void envoyer(const std::string& message) const override {
        std::cout << "[Email] " << message << '\n';
    }
};

class Sms : public Notification {
public:
    void envoyer(const std::string& message) const override {
        std::cout << "[SMS] " << message << '\n';
    }
};

int main() {
    std::vector<std::unique_ptr<Notification>> canaux;
    canaux.push_back(std::make_unique<Email>());
    canaux.push_back(std::make_unique<Sms>());
    for (const auto& canal : canaux) {
        canal->envoyer("Cours disponible");
    }
}
```

```text
[Email] Cours disponible
[SMS] Cours disponible
```

### Exercice 2 — Ajouter un triangle

Ajoutez au programme des formes une classe `Triangle` (base, hauteur) et calculez l'aire totale d'un rectangle 2 × 3 et d'un triangle de base 4 et de hauteur 5.

```solution-cpp
#include <iostream>
#include <memory>
#include <string>
#include <vector>

class Forme {
public:
    virtual ~Forme() = default;
    virtual double aire() const = 0;
};

class Rectangle : public Forme {
public:
    Rectangle(double l, double h) : l_{l}, h_{h} {}
    double aire() const override { return l_ * h_; }

private:
    double l_;
    double h_;
};

class Triangle : public Forme {
public:
    Triangle(double base, double hauteur) : b_{base}, h_{hauteur} {}
    double aire() const override { return b_ * h_ / 2; }

private:
    double b_;
    double h_;
};

int main() {
    std::vector<std::unique_ptr<Forme>> formes;
    formes.push_back(std::make_unique<Rectangle>(2, 3));
    formes.push_back(std::make_unique<Triangle>(4, 5));
    double total = 0;
    for (const auto& f : formes) total += f->aire();
    std::cout << total << '\n';
}
```

```text
16
```

### Exercice 3 — Trouvez le bug

Dans une classe dérivée de `Forme`, un collègue a écrit `double aire() { return 1.0; }` (sans `const` ni `override`). Que se passe-t-il, et comment `override` aurait aidé ?

```solution-text
Sans const, la signature ne correspond pas à « double aire() const » : c'est une nouvelle méthode,
qui ne redéfinit pas la méthode virtuelle. La classe reste donc abstraite (aire() const n'est pas
définie) et ne peut pas être instanciée ; dans d'autres cas (méthode virtuelle non pure), l'ancienne
version serait appelée silencieusement. Avec override, le compilateur signale immédiatement que la
méthode ne redéfinit rien, et l'on voit qu'il manque const.
```
"""

M5_L3 = r"""
## Le projet

Vous allez réaliser le cœur d'un logiciel de **médiathèque** : un catalogue de livres et de films, avec emprunts, retours, recherches et statistiques. Ce mini-projet mobilise toute la formation :

| Notion | Où elle intervient |
|---|---|
| classes, encapsulation, constructeurs | `Media`, `Livre`, `Film`, `Mediatheque` |
| exceptions | emprunt d'un média déjà sorti, identifiant inconnu |
| héritage et polymorphisme | `Media` abstraite, `description()` et `dureeEmprunt()` virtuelles |
| RAII et `unique_ptr` | le catalogue possède ses médias, export dans un fichier |
| conteneurs | `std::vector`, `std::map` |
| algorithmes et lambdas | tri, recherche, comptage |

## Le cahier des charges

1. Un **média** a un identifiant, un titre, une année et un état (disponible ou emprunté).
2. Un **livre** a en plus un auteur et un nombre de pages ; il s'emprunte **21 jours**.
3. Un **film** a un réalisateur et une durée en minutes ; il s'emprunte **7 jours**.
4. La **médiathèque** permet d'ajouter un média, d'emprunter et de rendre par identifiant, de lister le catalogue trié par année, de chercher par mot du titre, et d'afficher des statistiques par type.
5. Toute opération invalide lève une exception avec un message clair.
6. Le catalogue peut être exporté dans un fichier texte.

## Le programme complet

Lisez le programme en entier, puis les explications qui suivent. Compilez-le avec `g++ -std=c++20 -Wall -Wextra -o mediatheque mediatheque.cpp`.

```cpp
#include <algorithm>
#include <fstream>
#include <iostream>
#include <map>
#include <memory>
#include <stdexcept>
#include <string>
#include <vector>

// ---------- Classe de base abstraite ----------
class Media {
public:
    Media(int id, std::string titre, int annee)
        : id_{id}, titre_{std::move(titre)}, annee_{annee} {
        if (titre_.empty()) {
            throw std::invalid_argument("titre vide");
        }
    }
    virtual ~Media() = default;

    int id() const { return id_; }
    const std::string& titre() const { return titre_; }
    int annee() const { return annee_; }
    bool disponible() const { return disponible_; }

    void emprunter() {
        if (!disponible_) {
            throw std::logic_error("« " + titre_ + " » est déjà emprunté");
        }
        disponible_ = false;
    }
    void rendre() { disponible_ = true; }

    virtual std::string type() const = 0;
    virtual std::string description() const = 0;
    virtual int dureeEmprunt() const = 0;

private:
    int id_;
    std::string titre_;
    int annee_;
    bool disponible_ = true;
};

// ---------- Classes dérivées ----------
class Livre : public Media {
public:
    Livre(int id, std::string titre, int annee, std::string auteur, int pages)
        : Media{id, std::move(titre), annee}, auteur_{std::move(auteur)}, pages_{pages} {}

    std::string type() const override { return "Livre"; }
    std::string description() const override {
        return titre() + " (" + std::to_string(annee()) + "), " + auteur_ + ", "
               + std::to_string(pages_) + " p.";
    }
    int dureeEmprunt() const override { return 21; }

private:
    std::string auteur_;
    int pages_;
};

class Film : public Media {
public:
    Film(int id, std::string titre, int annee, std::string realisateur, int minutes)
        : Media{id, std::move(titre), annee}, realisateur_{std::move(realisateur)},
          minutes_{minutes} {}

    std::string type() const override { return "Film"; }
    std::string description() const override {
        return titre() + " (" + std::to_string(annee()) + "), " + realisateur_ + ", "
               + std::to_string(minutes_) + " min";
    }
    int dureeEmprunt() const override { return 7; }

private:
    std::string realisateur_;
    int minutes_;
};

// ---------- La médiathèque ----------
class Mediatheque {
public:
    void ajouter(std::unique_ptr<Media> media) {
        medias_.push_back(std::move(media));
    }

    int emprunter(int id) {
        Media& m = trouver(id);
        m.emprunter();
        return m.dureeEmprunt();
    }

    void rendre(int id) { trouver(id).rendre(); }

    void afficherCatalogue() const {
        std::vector<const Media*> tries;
        for (const auto& m : medias_) {
            tries.push_back(m.get());
        }
        std::ranges::sort(tries, [](const Media* a, const Media* b) {
            return a->annee() < b->annee();
        });
        for (const Media* m : tries) {
            std::cout << "  [" << m->id() << "] " << m->type() << " - " << m->description()
                      << (m->disponible() ? "" : " (emprunté)") << '\n';
        }
    }

    std::vector<const Media*> rechercher(const std::string& mot) const {
        std::vector<const Media*> resultats;
        for (const auto& m : medias_) {
            if (m->titre().find(mot) != std::string::npos) {
                resultats.push_back(m.get());
            }
        }
        return resultats;
    }

    std::map<std::string, int> statistiques() const {
        std::map<std::string, int> parType;
        for (const auto& m : medias_) {
            ++parType[m->type()];
        }
        return parType;
    }

    long nombreDisponibles() const {
        return std::ranges::count_if(medias_, [](const auto& m) { return m->disponible(); });
    }

    void exporter(const std::string& chemin) const {
        std::ofstream fichier{chemin};
        if (!fichier) {
            throw std::runtime_error("impossible d'ouvrir " + chemin);
        }
        for (const auto& m : medias_) {
            fichier << m->id() << ';' << m->type() << ';' << m->titre() << '\n';
        }
    }   // le fichier est fermé ici (RAII)

private:
    Media& trouver(int id) {
        auto it = std::ranges::find_if(medias_, [id](const auto& m) { return m->id() == id; });
        if (it == medias_.end()) {
            throw std::out_of_range("aucun média n° " + std::to_string(id));
        }
        return **it;
    }

    std::vector<std::unique_ptr<Media>> medias_;
};

// ---------- Programme principal ----------
int main() {
    Mediatheque mt;
    mt.ajouter(std::make_unique<Livre>(1, "Le Jardin des algorithmes", 2019, "C. Martin", 320));
    mt.ajouter(std::make_unique<Film>(2, "Nuit sur le port", 2004, "L. Bernard", 112));
    mt.ajouter(std::make_unique<Livre>(3, "Cuisine des saisons", 2011, "A. Petit", 184));
    mt.ajouter(std::make_unique<Film>(4, "Le Jardin secret du port", 2021, "S. Moreau", 95));

    std::cout << "Catalogue :\n";
    mt.afficherCatalogue();

    std::cout << "\nEmprunts :\n";
    std::cout << "  Média 2 emprunté pour " << mt.emprunter(2) << " jours\n";
    std::cout << "  Média 1 emprunté pour " << mt.emprunter(1) << " jours\n";
    for (int id : {2, 9}) {
        try {
            mt.emprunter(id);
        } catch (const std::exception& e) {
            std::cout << "  Refusé : " << e.what() << '\n';
        }
    }
    mt.rendre(1);

    std::cout << "\nRecherche « Jardin » :\n";
    for (const Media* m : mt.rechercher("Jardin")) {
        std::cout << "  " << m->titre() << '\n';
    }

    std::cout << "\nStatistiques :\n";
    for (const auto& [type, nombre] : mt.statistiques()) {
        std::cout << "  " << type << " : " << nombre << '\n';
    }
    std::cout << "  Disponibles : " << mt.nombreDisponibles() << '\n';

    mt.exporter("catalogue.txt");
    std::ifstream relu{"catalogue.txt"};
    std::string ligne;
    int lignes = 0;
    while (std::getline(relu, ligne)) {
        ++lignes;
    }
    std::cout << "\nExport : " << lignes << " lignes écrites\n";
}
```

```text
Catalogue :
  [2] Film - Nuit sur le port (2004), L. Bernard, 112 min
  [3] Livre - Cuisine des saisons (2011), A. Petit, 184 p.
  [1] Livre - Le Jardin des algorithmes (2019), C. Martin, 320 p.
  [4] Film - Le Jardin secret du port (2021), S. Moreau, 95 min

Emprunts :
  Média 2 emprunté pour 7 jours
  Média 1 emprunté pour 21 jours
  Refusé : « Nuit sur le port » est déjà emprunté
  Refusé : aucun média n° 9

Recherche « Jardin » :
  Le Jardin des algorithmes
  Le Jardin secret du port

Statistiques :
  Film : 2
  Livre : 2
  Disponibles : 3

Export : 4 lignes écrites
```

## Les choix de conception expliqués

**La classe abstraite `Media`.** Elle porte tout ce qui est commun (identifiant, titre, année, état) et garantit ses invariants : titre non vide à la construction, impossible d'emprunter deux fois. Les attributs sont **privés** : les classes dérivées passent par `titre()` et `annee()`. Les trois méthodes virtuelles pures (`type`, `description`, `dureeEmprunt`) obligent chaque type de média à fournir son comportement. Son destructeur est **virtuel**, car les médias sont détruits à travers des `unique_ptr<Media>`.

**Les classes dérivées.** `Livre` et `Film` appellent le constructeur de `Media` dans leur liste d'initialisation, et redéfinissent les méthodes avec `override`. Ajouter un type `Magazine` ne demanderait **aucune** modification de `Mediatheque` : c'est le bénéfice du polymorphisme.

**La propriété des objets.** `Mediatheque` possède ses médias via `std::vector<std::unique_ptr<Media>>`. `ajouter` reçoit un `unique_ptr` **par valeur** et le déplace dans le vector : l'appelant cède explicitement la propriété. Aucun `delete` n'apparaît : à la fin de `main`, le vector est détruit, qui détruit chaque `unique_ptr`, qui détruit chaque média — dans la bonne classe grâce au destructeur virtuel.

**Les pointeurs bruts qui observent.** `afficherCatalogue` et `rechercher` utilisent des `const Media*` : ce sont des **observateurs** qui ne possèdent rien (obtenus avec `get()`). Trier ces pointeurs permet d'afficher le catalogue par année **sans modifier** l'ordre interne et sans copier les médias. Ils restent valides tant que la médiathèque existe.

**Les exceptions.** Trois types standard, choisis selon le sens de l'erreur : `std::invalid_argument` (donnée invalide), `std::logic_error` (opération interdite dans l'état actuel), `std::out_of_range` (identifiant inconnu). Comme ils dérivent tous de `std::exception`, un seul `catch (const std::exception& e)` les intercepte. Le programme continue après chaque refus.

**Les algorithmes et lambdas.** `std::ranges::sort` avec un comparateur, `std::ranges::find_if` avec une capture `[id]`, `std::ranges::count_if` : aucune boucle de recherche écrite à la main. Dans `trouver`, `it` désigne un `unique_ptr` : `*it` donne le `unique_ptr`, `**it` le média lui-même.

**La `std::map` des statistiques.** `++parType[m->type()]` compte par type, et la map affiche les types par ordre alphabétique.

**RAII pour le fichier.** `exporter` ouvre un `std::ofstream`, vérifie l'ouverture, et ne ferme rien explicitement : la fermeture a lieu à la sortie de la fonction, même si une exception était levée pendant l'écriture.

## Pour aller plus loin

Voici des évolutions pour vous entraîner ; chacune ne touche qu'une petite partie du programme.

1. **Ajoutez un type `Magazine`** (numéro, emprunt de 3 jours). Vérifiez que vous n'avez rien à changer dans `Mediatheque` ni dans `main`, à part l'ajout.
2. **Interdisez les identifiants en double** : `ajouter` lève `std::invalid_argument` si l'identifiant existe déjà (utilisez `std::ranges::any_of`).
3. **Recherche insensible à la casse** : convertissez titre et mot en minuscules avant la comparaison (avec `std::tolower` et `std::ranges::transform`).
4. **Statistique « pages lues »** : ajoutez une méthode `pages() const` à `Livre`, puis réfléchissez à la manière de la calculer depuis `Mediatheque`. Vous rencontrerez la limite d'une interface commune : faut-il une méthode virtuelle `pages()` renvoyant 0 dans `Media`, ou un `dynamic_cast<const Livre*>` ? Comparez les deux approches.
5. **Séparez le code en fichiers** : `media.h` / `media.cpp`, `mediatheque.h` / `mediatheque.cpp`, `main.cpp`, compilés ensemble avec `g++ -std=c++20 -Wall -Wextra -o mediatheque main.cpp media.cpp mediatheque.cpp`.

## Bilan de la formation

Vous savez maintenant :

- compiler un programme C++ et lire ses erreurs ;
- manipuler types, fonctions, références et références constantes ;
- concevoir des classes qui protègent leurs invariants, avec constructeurs et exceptions ;
- gérer toute ressource avec RAII et les pointeurs intelligents, sans `new` ni `delete` ;
- choisir un conteneur, utiliser les algorithmes et les lambdas ;
- organiser des objets avec l'héritage et le polymorphisme.

Pour progresser, les prochaines étapes naturelles sont les **modèles** (*templates*) pour écrire votre propre code générique, la sémantique de **déplacement** en détail, la programmation **concurrente** (`std::thread`, `std::jthread`), et un outil de construction comme **CMake** pour organiser des projets de plusieurs fichiers.

## À retenir

- Une base abstraite avec destructeur virtuel, des dérivées avec `override` : ajouter un type ne modifie pas le reste du code.
- Le propriétaire détient des `unique_ptr` ; les autres observent avec des pointeurs bruts ou des références.
- Des exceptions standard choisies selon le sens de l'erreur, interceptées par `const std::exception&`.
- Algorithmes + lambdas plutôt que des boucles écrites à la main ; `std::map` pour regrouper et compter.
- RAII partout : mémoire, fichiers, et toute autre ressource.
"""

# ---------------------------------------------------------------------------
# Quiz
# ---------------------------------------------------------------------------
QUIZ_M3 = [
    ("single", "Quelle est la différence entre struct et class en C++ ?", None,
     ["Les membres sont publics par défaut dans une struct, privés par défaut dans une class", "struct ne peut pas avoir de méthodes", "class est réservée à l'héritage", "Il n'y en a aucune"], [0],
     "struct et class sont presque identiques ; seul l'accès par défaut diffère (public pour struct, private pour class)."),
    ("single", "Pourquoi déclarer un attribut private ?", None,
     ["Pour accélérer le programme", "Pour qu'il ne prenne pas de mémoire", "Pour que seules les méthodes de la classe puissent le modifier et garantir ses invariants", "Pour pouvoir le modifier depuis main"], [2],
     "L'encapsulation empêche le reste du programme de modifier directement les données : la classe contrôle toute modification et garantit ses règles."),
    ("single", "Que signifie le mot-clé const après une méthode, comme dans double solde() const ?", None,
     ["La méthode renvoie une constante", "La méthode est évaluée à la compilation", "La méthode ne peut être appelée qu'une fois", "La méthode ne modifie pas l'objet et peut être appelée sur un objet constant"], [3],
     "Une méthode const promet de ne pas modifier l'objet ; c'est nécessaire pour l'appeler via une référence constante."),
    ("single", "Dans quel ordre ces objets locaux sont-ils détruits ?", "{\n    Trace a{\"A\"};\n    Trace b{\"B\"};\n    Trace c{\"C\"};\n}",
     ["A, B, C", "B, A, C", "C, B, A", "L'ordre n'est pas défini"], [2],
     "Les objets locaux sont détruits automatiquement à la fin du bloc, dans l'ordre inverse de leur construction."),
    ("single", "Quel est l'avantage de la liste d'initialisation : nom_{nom}, annee_{annee} dans un constructeur ?", None,
     ["Elle initialise les attributs directement, avant le corps du constructeur", "Elle est obligatoire pour tous les attributs", "Elle rend les attributs publics", "Elle évite d'écrire un destructeur"], [0],
     "La liste d'initialisation construit les attributs directement avec la bonne valeur, sans initialisation suivie d'une affectation ; elle est indispensable pour les attributs const ou références."),
    ("multiple", "Quelles affirmations sur les exceptions sont exactes ?", None,
     ["Un constructeur peut lever une exception pour refuser des données invalides.", "On intercepte de préférence une exception par référence constante.", "Une exception non interceptée est ignorée et le programme continue.", "e.what() renvoie le message de l'exception."], [0, 1, 3],
     "Une exception non interceptée termine le programme ; elle n'est jamais ignorée. Les trois autres affirmations sont exactes."),
    ("single", "Que signifie RAII ?", None,
     ["Une ressource est acquise par le constructeur d'un objet et libérée par son destructeur", "Une technique pour accélérer les accès mémoire", "Un ramasse-miettes intégré au C++", "Une règle de nommage des classes"], [0],
     "RAII (Resource Acquisition Is Initialization) lie une ressource à la durée de vie d'un objet : le destructeur la libère automatiquement, quelle que soit la sortie de la portée."),
    ("single", "Que se passe-t-il avec ce code ?", "auto a = std::make_unique<int>(5);\nauto b = a;",
     ["b et a partagent l'entier", "Erreur de compilation : un unique_ptr ne se copie pas", "b vaut nullptr", "L'entier est copié"], [1],
     "unique_ptr a un propriétaire unique : la copie est interdite. Pour transférer la propriété, on écrit auto b = std::move(a);"),
    ("single", "Quand un std::shared_ptr détruit-il l'objet qu'il gère ?", None,
     ["Dès que l'un de ses propriétaires disparaît", "Quand le dernier shared_ptr qui le possède disparaît", "Jamais, il faut appeler delete", "À la fin du programme seulement"], [1],
     "shared_ptr compte ses propriétaires (use_count) et détruit l'objet quand ce compteur tombe à zéro."),
    ("true_false", "Avec la règle du zéro, une classe dont les attributs sont des std::string et des std::vector n'a pas besoin de destructeur écrit à la main.", None,
     ["Vrai", "Faux"], [0],
     "Ces attributs sont des types RAII : le destructeur généré par le compilateur les détruit correctement, ce qui libère leur mémoire."),
]

QUIZ_M4 = [
    ("single", "Quel conteneur choisir par défaut pour une liste d'éléments ?", None,
     ["std::list", "std::map", "std::vector", "std::set"], [2],
     "std::vector stocke ses éléments de façon contiguë : il est simple et très rapide à parcourir. C'est le choix par défaut."),
    ("single", "Que se passe-t-il si l'on lit stock[\"kiwis\"] sur une std::map<std::string, int> qui ne contient pas cette clé ?", None,
     ["La clé est créée avec la valeur 0", "Une exception est levée", "Le programme s'arrête", "La valeur -1 est renvoyée"], [0],
     "L'opérateur [] crée la clé absente avec une valeur par défaut (0 pour un int). Pour tester une présence, on utilise contains ou find."),
    ("single", "Dans quel ordre une boucle sur une std::map<std::string, int> parcourt-elle les éléments ?", None,
     ["Dans l'ordre d'insertion", "Dans un ordre aléatoire", "Dans l'ordre croissant des clés", "Dans l'ordre croissant des valeurs"], [2],
     "std::map maintient ses clés triées ; c'est std::unordered_map dont l'ordre de parcours n'est pas défini."),
    ("single", "Qu'affiche ce programme ?", "#include <iostream>\n#include <set>\nint main() {\n    std::set<int> s{3, 1, 3, 2, 1};\n    std::cout << s.size() << '\\n';\n}",
     ["5", "1", "2", "3"], [3],
     "Un set ne garde que des valeurs distinctes : {1, 2, 3}, soit 3 éléments."),
    ("single", "Que renvoie std::find(v.begin(), v.end(), x) si x est absent ?", None,
     ["-1", "nullptr", "v.end()", "v.begin()"], [2],
     "Les algorithmes de recherche renvoient l'itérateur de fin pour signaler l'absence ; il faut comparer le résultat à v.end()."),
    ("single", "Pourquoi std::accumulate(v.begin(), v.end(), 0) donne-t-il un résultat faux pour un vector de double ?", None,
     ["accumulate ne fonctionne qu'avec des int", "Il faut trier le vector avant", "La valeur initiale 0 est un int : chaque somme intermédiaire est convertie en entier", "accumulate renvoie toujours un entier"], [2],
     "Le type du résultat est celui de la valeur initiale. Il faut écrire 0.0 pour calculer en double."),
    ("multiple", "Quelles écritures trient le vector v par ordre croissant ?", None,
     ["std::sort(v.begin(), v.end());", "std::ranges::sort(v);", "v.sort();", "std::sort(v);"], [0, 1],
     "std::vector n'a pas de méthode sort, et std::sort classique attend deux itérateurs ; std::ranges::sort (C++20) accepte directement le conteneur."),
    ("single", "Que compte cette instruction ?", "auto n = std::ranges::count_if(notes, [](int x) { return x >= 10; });",
     ["Le nombre de notes supérieures ou égales à 10", "Le nombre total de notes", "La somme des notes", "Le nombre de notes égales à 10"], [0],
     "count_if compte les éléments pour lesquels la lambda (le prédicat) renvoie true, ici les notes d'au moins 10."),
    ("single", "Dans une lambda, que signifie la capture [&total] ?", None,
     ["total est copié dans la lambda", "La lambda accède à total par référence et peut le modifier", "total est passé en paramètre", "toutes les variables sont capturées"], [1],
     "Le & capture par référence : la lambda agit sur la variable d'origine. [total] en ferait une copie en lecture seule."),
    ("true_false", "Un comparateur passé à std::sort doit renvoyer true quand le premier élément doit être placé avant le second.", None,
     ["Vrai", "Faux"], [0],
     "C'est la convention « plus petit que » de la bibliothèque standard : sort place a avant b quand comp(a, b) vaut true."),
]

QUIZ_M5 = [
    ("single", "Quelle relation l'héritage public doit-il exprimer ?", None,
     ["« est un »", "« a un »", "« utilise un »", "« contient plusieurs »"], [0],
     "L'héritage exprime une relation « est un » (un Manager est un Employe). Pour « a un », on utilise la composition."),
    ("single", "Dans quel ordre sont construites la partie base et la partie dérivée d'un objet ?", None,
     ["La partie dérivée, puis la base", "En même temps", "La base, puis la partie dérivée", "L'ordre n'est pas défini"], [2],
     "La base est construite en premier (la dérivée peut compter sur elle) et détruite en dernier."),
    ("single", "Une classe dérivée peut-elle accéder directement à un attribut private de sa classe de base ?", None,
     ["Oui, toujours", "Seulement dans son constructeur", "Oui, si l'héritage est public", "Non ; elle doit passer par des méthodes publiques ou protégées"], [3],
     "Les membres private ne sont accessibles qu'à la classe elle-même ; protected ouvrirait l'accès aux classes dérivées."),
    ("single", "Qu'affiche ce programme ?", "#include <iostream>\nstruct A {\n    virtual ~A() = default;\n    virtual void f() const { std::cout << \"A\\n\"; }\n};\nstruct B : A {\n    void f() const override { std::cout << \"B\\n\"; }\n};\nint main() {\n    B b;\n    const A& r = b;\n    r.f();\n}",
     ["A", "AB", "B", "Erreur de compilation"], [2],
     "f est virtuelle : l'appel via la référence r choisit la version de l'objet réel, B."),
    ("single", "Même programme, mais f n'est PAS déclarée virtual dans A (et sans override dans B). Qu'affiche-t-il ?", None,
     ["A", "B", "AB", "Rien"], [0],
     "Sans virtual, la méthode est choisie d'après le type déclaré de la référence (A) : c'est A::f qui est appelée."),
    ("single", "À quoi sert le mot-clé override ?", None,
     ["À rendre une méthode virtuelle pure", "À demander au compilateur de vérifier que la méthode redéfinit bien une méthode virtuelle de la base", "À empêcher toute redéfinition", "À appeler la méthode de la base"], [1],
     "override transforme une erreur silencieuse (signature légèrement différente) en erreur de compilation. final, lui, interdit la redéfinition."),
    ("single", "Que déclare virtual double aire() const = 0; ?", None,
     ["Une méthode qui renvoie toujours 0", "Une méthode virtuelle pure : la classe devient abstraite", "Une méthode supprimée", "Une méthode statique"], [1],
     "= 0 déclare une méthode virtuelle pure ; la classe ne peut plus être instanciée et les dérivées doivent fournir la méthode."),
    ("multiple", "Quelles affirmations sur une classe de base polymorphe sont exactes ?", None,
     ["Elle doit avoir un destructeur virtuel.", "On stocke ses objets dérivés dans un std::vector<std::unique_ptr<Base>>.", "On peut passer ses objets par valeur sans perte.", "Le polymorphisme fonctionne via une référence ou un pointeur."], [0, 1, 3],
     "Passer par valeur copie seulement la partie base (object slicing) : le comportement dérivé est perdu. Les trois autres affirmations sont exactes."),
    ("single", "Dans le mini-projet, pourquoi Mediatheque stocke-t-elle des std::unique_ptr<Media> ?", None,
     ["Parce que Media est abstraite et que la médiathèque doit posséder des objets de types dérivés différents", "Pour pouvoir copier facilement la médiathèque", "Parce que std::vector n'accepte pas les classes", "Pour partager les médias entre plusieurs médiathèques"], [0],
     "Une classe abstraite ne peut pas être stockée par valeur ; les unique_ptr permettent une collection polymorphe dont la médiathèque est l'unique propriétaire."),
    ("single", "Toujours dans le mini-projet, pourquoi un seul catch (const std::exception& e) intercepte-t-il std::logic_error et std::out_of_range ?", None,
     ["Parce que catch intercepte toutes les erreurs du programme", "Parce que ces exceptions dérivent de std::exception et sont interceptées par référence", "Parce que ce sont les mêmes classes", "Parce que what() est statique"], [1],
     "Les exceptions standard dérivent toutes de std::exception ; l'interception par référence conserve le type réel, donc what() renvoie le bon message."),
]
