"""Modules 3 à 5 de « LangChain » (importé par content/langchain.py)."""

# ---------------------------------------------------------------------------
# Module 3 — Sorties structurées et RAG
# ---------------------------------------------------------------------------
M3_L1 = r"""
## Du texte libre aux données exploitables

Un modèle produit du texte. Or votre application a souvent besoin de **données** : une catégorie parmi une liste, un niveau d'urgence entier, une liste de mots-clés. Vous avez vu dans la formation LLM comment demander du JSON et le valider à la main. LangChain propose deux mécanismes :

1. les **analyseurs de sortie** (*output parsers*) : des Runnables placés après le modèle, qui transforment son texte en objet Python ;
2. la méthode **`with_structured_output`** : elle s'appuie sur les capacités natives du fournisseur (appel d'outil ou mode JSON) pour obtenir directement un objet validé.

## Les analyseurs simples

`StrOutputParser` extrait le texte d'un `AIMessage`. D'autres analyseurs transforment ce texte :

```python
from langchain_core.language_models.fake_chat_models import FakeListChatModel
from langchain_core.output_parsers import CommaSeparatedListOutputParser, JsonOutputParser

# Doubles de test : les réponses imitent ce qu'un vrai modèle pourrait renvoyer.
liste = FakeListChatModel(responses=["export, facture, CSV"]) | CommaSeparatedListOutputParser()
print(liste.invoke("Mots-clés ?"))

cloture = "`" * 3   # trois accents graves : le modèle entoure souvent son JSON d'un bloc Markdown
reponse = cloture + 'json\n{"categorie": "facturation", "urgence": 2}\n' + cloture
print((FakeListChatModel(responses=[reponse]) | JsonOutputParser()).invoke("Analyse ?"))
```

```text
['export', 'facture', 'CSV']
{'categorie': 'facturation', 'urgence': 2}
```

`JsonOutputParser` tolère les balises de code Markdown que les modèles ajoutent souvent autour du JSON. Il ne vérifie en revanche **ni les clés ni les types** : un champ manquant ou une urgence écrite « deux » passeraient sans erreur.

## Valider avec Pydantic : `PydanticOutputParser`

**Pydantic** est la bibliothèque de validation de données la plus utilisée en Python. On décrit la structure attendue par une classe, avec des types et des contraintes ; Pydantic vérifie chaque champ. `PydanticOutputParser` l'utilise pour valider la sortie du modèle et fournit aussi des **instructions de format** à insérer dans le prompt.

```python
from typing import Literal

from pydantic import BaseModel, Field
from langchain_core.output_parsers import PydanticOutputParser

class Ticket(BaseModel):
    '''Fiche d'analyse d'un message de support.'''
    categorie: Literal["connexion", "facturation", "export", "autre"]
    urgence: int = Field(ge=1, le=3, description="1 = faible, 3 = bloquant")
    resume: str = Field(description="une phrase")

analyseur = PydanticOutputParser(pydantic_object=Ticket)
instructions = analyseur.get_format_instructions()
print(instructions.splitlines()[0])
print(len(instructions), "caractères d'instructions, schéma JSON compris")
```

```text
The output should be formatted as a JSON instance that conforms to the JSON schema below.
891 caractères d'instructions, schéma JSON compris
```

Les instructions (en anglais) expliquent au modèle qu'il doit répondre par un JSON conforme au schéma. On les injecte dans le prompt avec `partial`, puis on place l'analyseur en fin de chaîne :

```python
from typing import Literal

from pydantic import BaseModel, Field
from langchain_core.language_models.fake_chat_models import FakeListChatModel
from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.prompts import ChatPromptTemplate

class Ticket(BaseModel):
    categorie: Literal["connexion", "facturation", "export", "autre"]
    urgence: int = Field(ge=1, le=3)
    resume: str

analyseur = PydanticOutputParser(pydantic_object=Ticket)
prompt = ChatPromptTemplate.from_messages([
    ("system", "Analysez le message de support.\n{format}"),
    ("human", "{message}"),
]).partial(format=analyseur.get_format_instructions())

# Double de test : renvoie le JSON qu'un vrai modèle aurait pu produire.
modele = FakeListChatModel(responses=['{"categorie": "facturation", "urgence": 2, "resume": "Mars facturé deux fois."}'])
chaine = prompt | modele | analyseur

ticket = chaine.invoke({"message": "Vous m'avez prélevé deux fois en mars !"})
print(type(ticket).__name__, ticket.categorie, ticket.urgence)
print(ticket.model_dump())
```

```text
Ticket facturation 2
{'categorie': 'facturation', 'urgence': 2, 'resume': 'Mars facturé deux fois.'}
```

Le résultat est un véritable objet `Ticket` : votre code manipule des attributs typés, pas un dictionnaire incertain.

## Quand la sortie est invalide

Si le modèle renvoie un JSON qui ne respecte pas le schéma, l'analyseur lève une `OutputParserException`. C'est voulu : mieux vaut une erreur explicite qu'une donnée fausse qui se propage.

```python
from typing import Literal

from pydantic import BaseModel, Field
from langchain_core.exceptions import OutputParserException
from langchain_core.language_models.fake_chat_models import FakeListChatModel
from langchain_core.output_parsers import PydanticOutputParser

class Ticket(BaseModel):
    categorie: Literal["connexion", "facturation", "export", "autre"]
    urgence: int = Field(ge=1, le=3)

chaine = FakeListChatModel(responses=[
    '{"categorie": "facturation", "urgence": 5}',   # urgence hors limites
    "Je pense que c'est de la facturation.",         # pas du JSON du tout
]) | PydanticOutputParser(pydantic_object=Ticket)

for _ in range(2):
    try:
        chaine.invoke("Analyse")
    except OutputParserException as erreur:
        print("Sortie refusée :", str(erreur).splitlines()[0][:60])
```

```text
Sortie refusée : Failed to parse Ticket from completion {"categorie": "factur
Sortie refusée : Invalid json output: Je pense que c'est de la facturation.
```

Que faire de cette erreur ? Relancer l'appel, essayer un autre modèle ou renvoyer une valeur par défaut : le module 4 montre comment, avec `with_retry` et `with_fallbacks`.

## `with_structured_output` : la voie recommandée

Les fournisseurs récents savent contraindre la sortie à un schéma, par appel d'outil ou par un mode JSON natif. `with_structured_output(Schema)` exploite cette capacité : vous lui donnez une classe Pydantic, il renvoie un Runnable dont la sortie est directement une instance validée. C'est en général plus fiable que des instructions dans le prompt.

L'implémentation de base de `langchain-core` passe par l'**appel d'outil** : elle déclare le schéma comme un outil, demande au modèle de l'appeler, puis convertit les arguments de l'appel en objet Pydantic. Les modèles factices fournis ne savent pas déclarer d'outils (leur `bind_tools` n'est pas implémenté) ; nous écrivons donc un petit **double de test** qui accepte des outils et renvoie un appel d'outil préparé. Nous le réutiliserons au module 4.

```python
from typing import Literal

from pydantic import BaseModel, Field
from langchain_core.language_models.fake_chat_models import GenericFakeChatModel
from langchain_core.messages import AIMessage
from langchain_core.utils.function_calling import convert_to_openai_tool

class ModeleFacticeOutils(GenericFakeChatModel):
    '''Double de test : accepte bind_tools et renvoie les messages préparés (avec tool_calls).'''
    def bind_tools(self, tools, *, tool_choice=None, **kwargs):
        return self.bind(tools=[convert_to_openai_tool(t) for t in tools], **kwargs)

class Ticket(BaseModel):
    '''Fiche d'analyse d'un message de support.'''
    categorie: Literal["connexion", "facturation", "export", "autre"]
    urgence: int = Field(ge=1, le=3)

appel_prepare = AIMessage(content="", tool_calls=[
    {"name": "Ticket", "args": {"categorie": "connexion", "urgence": 3}, "id": "appel_1"}
])
modele = ModeleFacticeOutils(messages=iter([appel_prepare]))
structure = modele.with_structured_output(Ticket)

ticket = structure.invoke("Impossible de me connecter depuis ce matin, c'est bloquant !")
print(repr(ticket))
```

```text
Ticket(categorie='connexion', urgence=3)
```

Le nom de l'appel préparé (`"Ticket"`) correspond au nom de la classe : c'est le nom de l'outil que `with_structured_output` a déclaré. Avec un vrai fournisseur, le code est identique, sans double de test (bloc **non exécuté**) :

```python
# NON EXÉCUTÉ ICI : paquet d'intégration, clé d'API et réseau nécessaires.
from langchain_openai import ChatOpenAI

structure = ChatOpenAI(model="nom-du-modele", temperature=0).with_structured_output(Ticket)
ticket = structure.invoke("Impossible de me connecter depuis ce matin, c'est bloquant !")
```

Selon le paquet d'intégration, un paramètre `method` permet de choisir la technique (appel d'outil, schéma JSON natif…) ; les options disponibles varient d'un fournisseur à l'autre.

## Garder la réponse brute : `include_raw=True`

Pour journaliser ou déboguer, `include_raw=True` renvoie un dictionnaire avec le message brut (`raw`), l'objet analysé (`parsed`) et l'éventuelle erreur d'analyse (`parsing_error`), **sans lever d'exception** :

```python
from pydantic import BaseModel, Field
from langchain_core.language_models.fake_chat_models import GenericFakeChatModel
from langchain_core.messages import AIMessage
from langchain_core.utils.function_calling import convert_to_openai_tool

class ModeleFacticeOutils(GenericFakeChatModel):
    '''Double de test : accepte bind_tools et renvoie les messages préparés.'''
    def bind_tools(self, tools, *, tool_choice=None, **kwargs):
        return self.bind(tools=[convert_to_openai_tool(t) for t in tools], **kwargs)

class Note(BaseModel):
    '''Note de satisfaction.'''
    note: int = Field(ge=1, le=5)

mauvais = AIMessage(content="", tool_calls=[{"name": "Note", "args": {"note": 9}, "id": "a1"}])
structure = ModeleFacticeOutils(messages=iter([mauvais])).with_structured_output(Note, include_raw=True)

resultat = structure.invoke("Votre avis ?")
print(sorted(resultat))
print(resultat["parsed"])
print(type(resultat["parsing_error"]).__name__)
print(resultat["raw"].tool_calls[0]["args"])
```

```text
['parsed', 'parsing_error', 'raw']
None
ValidationError
{'note': 9}
```

| Mécanisme | Validation | Quand l'utiliser |
|---|---|---|
| `StrOutputParser` | aucune | texte libre affiché tel quel |
| `JsonOutputParser` | JSON syntaxiquement valide | prototypes, structure souple |
| `PydanticOutputParser` | schéma complet | modèle sans sortie structurée native |
| `with_structured_output` | schéma complet, contrainte côté fournisseur | cas général avec un modèle compatible |

## À retenir

- Un **analyseur de sortie** est un Runnable qui transforme le texte du modèle en objet Python.
- `JsonOutputParser` vérifie la syntaxe JSON mais pas le contenu ; `PydanticOutputParser` valide tous les champs et fournit des instructions de format.
- Une sortie invalide lève une `OutputParserException` : traitez-la (relance, repli, valeur par défaut).
- `with_structured_output(Schema)` est la voie recommandée : elle s'appuie sur l'appel d'outil ou le mode JSON du fournisseur.
- `include_raw=True` renvoie le message brut, l'objet analysé et l'erreur éventuelle sans lever d'exception.

## Exercices

### Exercice 1 — Un schéma de facture

Définissez un modèle Pydantic `LigneFacture` avec `designation` (texte), `quantite` (entier ≥ 1) et `prix_unitaire` (nombre ≥ 0). Avec un `FakeListChatModel` et un `PydanticOutputParser`, analysez la réponse `{"designation": "Licence Facturo", "quantite": 3, "prix_unitaire": 12.5}` et affichez le montant total de la ligne.

```solution-python
from pydantic import BaseModel, Field
from langchain_core.language_models.fake_chat_models import FakeListChatModel
from langchain_core.output_parsers import PydanticOutputParser

class LigneFacture(BaseModel):
    designation: str
    quantite: int = Field(ge=1)
    prix_unitaire: float = Field(ge=0)

reponse = '{"designation": "Licence Facturo", "quantite": 3, "prix_unitaire": 12.5}'
chaine = FakeListChatModel(responses=[reponse]) | PydanticOutputParser(pydantic_object=LigneFacture)
ligne = chaine.invoke("Extrais la ligne")
print(ligne.designation, ligne.quantite * ligne.prix_unitaire)
```

```text
Licence Facturo 37.5
```

### Exercice 2 — Une valeur par défaut en cas d'échec

Écrivez une fonction `analyser(texte_modele)` qui renvoie l'objet `LigneFacture` si la sortie est valide et `None` sinon (en interceptant `OutputParserException`). Testez-la avec une quantité de 0.

```solution-python
from pydantic import BaseModel, Field
from langchain_core.exceptions import OutputParserException
from langchain_core.output_parsers import PydanticOutputParser

class LigneFacture(BaseModel):
    designation: str
    quantite: int = Field(ge=1)
    prix_unitaire: float = Field(ge=0)

analyseur = PydanticOutputParser(pydantic_object=LigneFacture)

def analyser(texte_modele):
    try:
        return analyseur.parse(texte_modele)
    except OutputParserException:
        return None

print(analyser('{"designation": "Support", "quantite": 0, "prix_unitaire": 5}'))
print(analyser('{"designation": "Support", "quantite": 2, "prix_unitaire": 5}'))
```

```text
None
designation='Support' quantite=2 prix_unitaire=5.0
```

### Exercice 3 — Choisir le mécanisme

Pour chaque cas, choisissez entre `StrOutputParser`, `JsonOutputParser`, `PydanticOutputParser` et `with_structured_output` : (a) afficher une réponse de chat à l'utilisateur ; (b) extraire des champs obligatoires d'une facture avec un modèle qui gère l'appel d'outils ; (c) même besoin avec un petit modèle local sans sortie structurée native.

```solution-text
(a) StrOutputParser : on veut le texte tel quel, aucune structure.
(b) with_structured_output(LigneFacture) : le fournisseur contraint la sortie au schéma et Pydantic la valide.
(c) PydanticOutputParser : on injecte ses instructions de format dans le prompt et on valide la réponse ;
    prévoir une relance ou une valeur par défaut, car un petit modèle se trompera plus souvent de format.
```
"""

M3_L2 = r"""
## Les documents dans LangChain

La formation RAG vous a appris pourquoi et comment découper, représenter et rechercher des passages. Cette leçon montre comment faire la même chose avec les briques **standard** de LangChain, pour pouvoir ensuite les remplacer par des composants de production sans réécrire la chaîne.

L'unité de base est le **`Document`** : un texte (`page_content`) accompagné de **métadonnées** (`metadata`), un dictionnaire libre où l'on range la source, la date, les droits d'accès…

```python
from langchain_core.documents import Document

doc = Document(
    page_content="Pour exporter vos factures, ouvrez le menu Factures puis cliquez sur Exporter.",
    metadata={"source": "export.md", "mise_a_jour": "2026-10-02"},
)
print(doc.page_content[:40], "|", doc.metadata["source"])
```

```text
Pour exporter vos factures, ouvrez le me | export.md
```

## Découper : `RecursiveCharacterTextSplitter`

Le paquet `langchain-text-splitters` fournit les découpeurs. Le plus utilisé, `RecursiveCharacterTextSplitter`, essaie de couper d'abord sur les paragraphes (`"\n\n"`), puis sur les lignes, puis sur les espaces, et enfin entre caractères, jusqu'à obtenir des morceaux d'au plus `chunk_size` caractères. `chunk_overlap` fait se chevaucher deux morceaux consécutifs, pour ne pas couper une idée en deux.

```python
from langchain_text_splitters import RecursiveCharacterTextSplitter

texte = (
    "Exporter vos factures\n\n"
    "Ouvrez le menu Factures. Sélectionnez une période. Cliquez sur Exporter.\n\n"
    "Formats disponibles\n\n"
    "Le format CSV convient aux tableurs. Le format PDF convient à l'archivage."
)
decoupeur = RecursiveCharacterTextSplitter(chunk_size=60, chunk_overlap=15)
for i, morceau in enumerate(decoupeur.split_text(texte)):
    print(i, repr(morceau))
```

```text
0 'Exporter vos factures'
1 'Ouvrez le menu Factures. Sélectionnez une période. Cliquez'
2 'Cliquez sur Exporter.'
3 'Formats disponibles'
4 'Le format CSV convient aux tableurs. Le format PDF convient'
5 "PDF convient à l'archivage."
```

Les titres courts restent seuls et les paragraphes trop longs sont coupés aux espaces, avec un chevauchement de quelques mots. Dans la pratique, on choisit `chunk_size` en fonction du modèle de plongement et de la nature des documents (souvent plusieurs centaines de caractères) ; la formation RAG détaille ces compromis.

`split_documents` découpe des `Document` en **conservant leurs métadonnées**, et `add_start_index=True` ajoute la position de chaque morceau dans le texte d'origine, utile pour citer précisément la source :

```python
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter

docs = [Document("Le support répond du lundi au vendredi. Il répond par chat et par e-mail.",
                 metadata={"source": "support.md"})]
decoupeur = RecursiveCharacterTextSplitter(chunk_size=45, chunk_overlap=0, add_start_index=True)
for morceau in decoupeur.split_documents(docs):
    print(morceau.metadata, "|", morceau.page_content)
```

```text
{'source': 'support.md', 'start_index': 0} | Le support répond du lundi au vendredi. Il
{'source': 'support.md', 'start_index': 43} | répond par chat et par e-mail.
```

## Découper selon la structure : `MarkdownHeaderTextSplitter`

Une documentation en Markdown a déjà une structure : ses titres. `MarkdownHeaderTextSplitter` coupe à chaque titre et range la hiérarchie des titres dans les métadonnées. On peut ensuite redécouper les sections trop longues avec le découpeur récursif.

```python
from langchain_text_splitters import MarkdownHeaderTextSplitter

markdown = '''# Guide Facturo
## Connexion
Utilisez le lien « Mot de passe oublié » pour recevoir un lien de réinitialisation.
## Abonnement
### Résiliation
La résiliation se fait dans Paramètres > Abonnement.
'''
decoupeur = MarkdownHeaderTextSplitter(headers_to_split_on=[("#", "guide"), ("##", "section"), ("###", "sous_section")])
for doc in decoupeur.split_text(markdown):
    print(doc.metadata, "->", doc.page_content[:45])
```

```text
{'guide': 'Guide Facturo', 'section': 'Connexion'} -> Utilisez le lien « Mot de passe oublié » pour
{'guide': 'Guide Facturo', 'section': 'Abonnement', 'sous_section': 'Résiliation'} -> La résiliation se fait dans Paramètres > Abon
```

## L'interface `Embeddings`

Un modèle de **plongement** (*embedding*) transforme un texte en vecteur de nombres, de sorte que des textes de sens proche donnent des vecteurs proches. Dans LangChain, tous les modèles de plongement implémentent l'interface `Embeddings` et ses deux méthodes :

- `embed_documents(textes)` : une liste de vecteurs, pour indexer des passages ;
- `embed_query(texte)` : un vecteur, pour la question.

Avec un vrai fournisseur, on utilise par exemple `OpenAIEmbeddings` (paquet `langchain-openai`) ou un modèle local (bloc **non exécuté**) :

```python
# NON EXÉCUTÉ ICI : paquet langchain-openai, clé OPENAI_API_KEY et réseau nécessaires.
from langchain_openai import OpenAIEmbeddings

plongements = OpenAIEmbeddings(model="nom-du-modele-de-plongement")
vecteur = plongements.embed_query("Comment exporter mes factures ?")
```

## Les doubles de test de plongement

`langchain-core` fournit `DeterministicFakeEmbedding` : il produit un vecteur pseudo-aléatoire calculé à partir d'une empreinte du texte. Le même texte donne toujours le même vecteur, ce qui est parfait pour des tests reproductibles. Mais ces vecteurs **n'ont aucun sens** : deux textes presque identiques sont sans rapport.

```python
import numpy as np
from langchain_core.embeddings import DeterministicFakeEmbedding

plongements = DeterministicFakeEmbedding(size=64)   # double de test

def cosinus(a, b):
    a, b = np.array(a), np.array(b)
    return float(a @ b / (np.linalg.norm(a) * np.linalg.norm(b)))

v1 = plongements.embed_query("exporter mes factures")
print(round(cosinus(v1, plongements.embed_query("exporter mes factures")), 3))
print(round(cosinus(v1, plongements.embed_query("exporter ma facture")), 3))
```

```text
1.0
0.022
```

Le même texte donne une similarité de 1 ; une variante presque identique donne une valeur sans rapport. Pour **montrer** une recherche qui a du sens sans modèle réel, écrivons notre propre classe qui implémente l'interface `Embeddings`. Elle représente un texte par ses **groupes de 3 et 4 caractères** (n-grammes de caractères), hachés dans un vecteur grâce à scikit-learn. Ce n'est pas un vrai plongement sémantique : il rapproche les textes qui **partagent des morceaux de mots** (« facture » et « factures »), pas des synonymes (« résilier » et « annuler »). C'est un double de test plus parlant, rien de plus.

```python
from sklearn.feature_extraction.text import HashingVectorizer
from langchain_core.embeddings import Embeddings

class PlongementsLexicaux(Embeddings):
    '''Double de test : n-grammes de caractères hachés. Déterministe, mais seulement lexical.'''
    def __init__(self):
        self.vectoriseur = HashingVectorizer(analyzer="char_wb", ngram_range=(3, 4), n_features=2048,
                                             alternate_sign=False, strip_accents="unicode")
    def embed_documents(self, textes):
        return self.vectoriseur.transform(textes).toarray().tolist()
    def embed_query(self, texte):
        return self.embed_documents([texte])[0]

plongements = PlongementsLexicaux()
v = plongements.embed_query("exporter mes factures")
print(len(v), round(sum(x * x for x in v), 3))
```

```text
2048 1.0
```

Les vecteurs ont 2 048 dimensions et sont normalisés (norme 1). Nous réutiliserons cette classe dans la suite du module.

## Une base vectorielle en mémoire : `InMemoryVectorStore`

Une **base vectorielle** (*vector store*) stocke les vecteurs des passages et retrouve les plus proches d'une question. `InMemoryVectorStore`, fourni par `langchain-core`, garde tout en mémoire et compare les vecteurs par similarité cosinus : idéal pour apprendre et pour tester. En production, on le remplace par une base persistante (pgvector, Chroma, Qdrant… chacune a son paquet d'intégration) qui implémente **la même interface**.

Trois usages dans l'exemple ci-dessous :

- `similarity_search_with_score` renvoie les passages les plus proches avec leur score ;
- le paramètre `filter`, une fonction qui reçoit un `Document` et renvoie `True` pour le garder, restreint la recherche. C'est ainsi qu'on respecte les **droits d'accès** vus dans la formation RAG (les bases de production ont leur propre syntaxe de filtre, appliquée dans la base) ;
- `as_retriever()` transforme la base en **retriever** : un Runnable qui reçoit une question et renvoie une liste de `Document`. C'est cette brique qu'on branche dans une chaîne.

```python
from sklearn.feature_extraction.text import HashingVectorizer
from langchain_core.documents import Document
from langchain_core.embeddings import Embeddings
from langchain_core.vectorstores import InMemoryVectorStore

class PlongementsLexicaux(Embeddings):
    '''Double de test : n-grammes de caractères hachés (lexical, déterministe).'''
    def __init__(self):
        self.v = HashingVectorizer(analyzer="char_wb", ngram_range=(3, 4), n_features=2048,
                                   alternate_sign=False, strip_accents="unicode")
    def embed_documents(self, textes):
        return self.v.transform(textes).toarray().tolist()
    def embed_query(self, texte):
        return self.embed_documents([texte])[0]

docs = [
    Document("Pour exporter vos factures, ouvrez le menu Factures puis cliquez sur Exporter (CSV ou PDF).",
             metadata={"source": "export.md", "public": True}),
    Document("L'abonnement est résiliable à tout moment dans Paramètres > Abonnement, avec effet à la fin du mois.",
             metadata={"source": "abonnement.md", "public": True}),
    Document("Les remboursements sont possibles sous 14 jours après l'achat.",
             metadata={"source": "cgv.md", "public": True}),
    Document("Procédure interne : les remboursements de plus de 500 euros sont validés par la direction.",
             metadata={"source": "interne.md", "public": False}),
]
base = InMemoryVectorStore(PlongementsLexicaux())
base.add_documents(docs, ids=["export", "abonnement", "cgv", "interne"])

for doc, score in base.similarity_search_with_score("Comment exporter mes factures ?", k=2):
    print(f"{score:.2f}  {doc.metadata['source']}")

question = "Procédure de remboursement ?"
public = lambda d: d.metadata["public"]
print([d.metadata["source"] for d in base.similarity_search(question, k=2)])
print([d.metadata["source"] for d in base.similarity_search(question, k=2, filter=public)])

retriever = base.as_retriever(search_kwargs={"k": 1, "filter": public})
print(type(retriever).__name__, [d.page_content for d in retriever.invoke(question)])
```

```text
0.61  export.md
0.21  cgv.md
['interne.md', 'cgv.md']
['cgv.md', 'abonnement.md']
VectorStoreRetriever ["Les remboursements sont possibles sous 14 jours après l'achat."]
```

Le passage sur l'export arrive nettement en tête pour la première question. Pour la seconde, sans filtre, le document interne est le premier résultat ; avec le filtre, un client ne peut pas le recevoir, quelle que soit sa question.

> Donnez des identifiants (`ids`) explicites et stables à vos documents : sans eux, des identifiants aléatoires sont générés, et vous ne pourrez ni mettre à jour ni supprimer proprement un document modifié.

## À retenir

- Un `Document` associe un texte (`page_content`) à des métadonnées (source, date, droits…).
- `RecursiveCharacterTextSplitter` découpe en respectant au mieux paragraphes, lignes et mots ; `split_documents` conserve les métadonnées ; `MarkdownHeaderTextSplitter` coupe selon les titres.
- Tous les modèles de plongement implémentent `Embeddings` (`embed_documents`, `embed_query`) ; `DeterministicFakeEmbedding` est reproductible mais sans aucun sens.
- `InMemoryVectorStore` sert à apprendre et à tester ; une base de production implémente la même interface.
- `filter` restreint les documents (droits d'accès) et `as_retriever()` fournit le Runnable à brancher dans une chaîne.

## Exercices

### Exercice 1 — Régler un découpeur

Découpez le texte « Facturo gère les devis. Facturo gère les factures. Facturo gère les relances. » avec `chunk_size=40` et `chunk_overlap=0`, puis avec `chunk_overlap=20`. Affichez le nombre de morceaux et les morceaux.

```solution-python
from langchain_text_splitters import RecursiveCharacterTextSplitter

texte = "Facturo gère les devis. Facturo gère les factures. Facturo gère les relances."
for chevauchement in (0, 20):
    morceaux = RecursiveCharacterTextSplitter(chunk_size=40, chunk_overlap=chevauchement).split_text(texte)
    print(chevauchement, len(morceaux), morceaux)
```

```text
0 2 ['Facturo gère les devis. Facturo gère les', 'factures. Facturo gère les relances.']
20 3 ['Facturo gère les devis. Facturo gère les', 'Facturo gère les factures. Facturo gère', 'Facturo gère les relances.']
```

Avec un chevauchement, la fin d'un morceau est répétée au début du suivant, ce qui produit ici un morceau de plus.

### Exercice 2 — Une base filtrée par équipe

Créez une base `InMemoryVectorStore` avec trois documents dont les métadonnées contiennent `equipe` (« support » ou « finance »). Interrogez-la avec la question « factures en retard » en ne gardant que les documents de l'équipe « support ». Utilisez la classe `PlongementsLexicaux` de la leçon.

```solution-python
from sklearn.feature_extraction.text import HashingVectorizer
from langchain_core.documents import Document
from langchain_core.embeddings import Embeddings
from langchain_core.vectorstores import InMemoryVectorStore

class PlongementsLexicaux(Embeddings):
    def __init__(self):
        self.v = HashingVectorizer(analyzer="char_wb", ngram_range=(3, 4), n_features=2048,
                                   alternate_sign=False, strip_accents="unicode")
    def embed_documents(self, textes):
        return self.v.transform(textes).toarray().tolist()
    def embed_query(self, texte):
        return self.embed_documents([texte])[0]

docs = [
    Document("Relancer un client pour des factures en retard depuis l'écran Relances.", metadata={"equipe": "support"}),
    Document("Provisionner les factures en retard de plus de 90 jours.", metadata={"equipe": "finance"}),
    Document("Réinitialiser le mot de passe d'un client.", metadata={"equipe": "support"}),
]
base = InMemoryVectorStore(PlongementsLexicaux())
base.add_documents(docs, ids=["relances", "provisions", "mdp"])
resultats = base.similarity_search("factures en retard", k=1, filter=lambda d: d.metadata["equipe"] == "support")
print([d.page_content for d in resultats])
```

```text
["Relancer un client pour des factures en retard depuis l'écran Relances."]
```

### Exercice 3 — Le bon double de test

Vous écrivez un test qui vérifie seulement que votre chaîne transmet bien trois documents au prompt. Faut-il `DeterministicFakeEmbedding` ou un plongement « parlant » comme `PlongementsLexicaux` ? Et pour une démonstration de recherche pertinente ?

```solution-text
Pour le test de transmission : DeterministicFakeEmbedding suffit. Il est reproductible et on ne vérifie pas
la pertinence, seulement la mécanique (nombre de documents, format du prompt).
Pour une démonstration de pertinence : il faut des vecteurs qui ont un lien avec le texte, comme
PlongementsLexicaux (proximité lexicale) ou, en conditions réelles, un vrai modèle de plongement.
DeterministicFakeEmbedding renverrait des documents sans rapport avec la question.
```
"""

M3_L3 = r"""
## La chaîne RAG en LCEL

Vous avez toutes les briques : un retriever, un gabarit de prompt, un modèle et un analyseur. Une chaîne RAG les relie ainsi :

1. un `RunnableParallel` calcule le **contexte** (retriever puis mise en forme des documents) et fait suivre la **question** (`RunnablePassthrough`) ;
2. le **prompt** reçoit `contexte` et `question` ;
3. le **modèle** répond, l'**analyseur** extrait le texte.

Commençons par vérifier ce que reçoit le modèle, grâce au double `ParrotFakeChatModel`, qui renvoie le dernier message reçu. Pour ne pas répéter le code, la base est construite par une fonction `creer_base()` reprise de la leçon précédente.

```python
from sklearn.feature_extraction.text import HashingVectorizer
from langchain_core.documents import Document
from langchain_core.embeddings import Embeddings
from langchain_core.language_models.fake_chat_models import ParrotFakeChatModel
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.vectorstores import InMemoryVectorStore

class PlongementsLexicaux(Embeddings):
    '''Double de test : n-grammes de caractères hachés (lexical, déterministe).'''
    def __init__(self):
        self.v = HashingVectorizer(analyzer="char_wb", ngram_range=(3, 4), n_features=2048,
                                   alternate_sign=False, strip_accents="unicode")
    def embed_documents(self, textes):
        return self.v.transform(textes).toarray().tolist()
    def embed_query(self, texte):
        return self.embed_documents([texte])[0]

def creer_base():
    docs = {
        "export.md": "Pour exporter vos factures, ouvrez le menu Factures puis cliquez sur Exporter (CSV ou PDF).",
        "connexion.md": "Mot de passe oublié : cliquez sur le lien de la page de connexion ; un lien valable 30 minutes vous est envoyé.",
        "abonnement.md": "L'abonnement est résiliable à tout moment dans Paramètres > Abonnement, avec effet à la fin du mois.",
        "support.md": "Le support répond du lundi au vendredi, de 9 h à 18 h, par chat et par e-mail.",
    }
    base = InMemoryVectorStore(PlongementsLexicaux())
    base.add_documents([Document(t, metadata={"source": s}) for s, t in docs.items()], ids=list(docs))
    return base

def formater(documents):
    return "\n".join(f"[{d.metadata['source']}] {d.page_content}" for d in documents)

prompt = ChatPromptTemplate.from_messages([
    ("system", "Répondez uniquement à partir du contexte. Citez la source entre crochets."),
    ("human", "Contexte :\n{contexte}\n\nQuestion : {question}"),
])
retriever = creer_base().as_retriever(search_kwargs={"k": 2})
chaine = (
    {"contexte": retriever | formater, "question": RunnablePassthrough()}
    | prompt
    | ParrotFakeChatModel()          # double de test : renvoie le message reçu
    | StrOutputParser()
)
print(chaine.invoke("Comment exporter mes factures ?"))
```

```text
Contexte :
[export.md] Pour exporter vos factures, ouvrez le menu Factures puis cliquez sur Exporter (CSV ou PDF).
[abonnement.md] L'abonnement est résiliable à tout moment dans Paramètres > Abonnement, avec effet à la fin du mois.

Question : Comment exporter mes factures ?
```

Le contexte contient bien le passage pertinent (`export.md`) en premier, suivi d'un passage moins pertinent : avec `k=2`, le retriever renvoie toujours deux documents, même si le second n'a pas de rapport. Nous corrigerons cela plus bas avec un seuil.

> Les passages sont insérés **entre des délimiteurs clairs** et le message système rappelle de ne répondre qu'à partir du contexte. Comme vu dans la formation RAG, un passage peut contenir des instructions malveillantes (injection de prompt) : le modèle doit les traiter comme des données, et votre application ne doit jamais donner plus de droits au modèle qu'à l'utilisateur.

## Brancher le modèle

On remplace le perroquet par le modèle. Ici, c'est un `GenericFakeChatModel` dont la réponse est **écrite à l'avance** : il ne lit pas le contexte. Avec un vrai modèle, c'est lui qui rédigerait la réponse à partir des passages.

```python
from sklearn.feature_extraction.text import HashingVectorizer
from langchain_core.documents import Document
from langchain_core.embeddings import Embeddings
from langchain_core.language_models.fake_chat_models import GenericFakeChatModel
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.vectorstores import InMemoryVectorStore

class PlongementsLexicaux(Embeddings):
    '''Double de test : n-grammes de caractères hachés (lexical, déterministe).'''
    def __init__(self):
        self.v = HashingVectorizer(analyzer="char_wb", ngram_range=(3, 4), n_features=2048,
                                   alternate_sign=False, strip_accents="unicode")
    def embed_documents(self, textes):
        return self.v.transform(textes).toarray().tolist()
    def embed_query(self, texte):
        return self.embed_documents([texte])[0]

def creer_base():
    docs = {
        "export.md": "Pour exporter vos factures, ouvrez le menu Factures puis cliquez sur Exporter (CSV ou PDF).",
        "connexion.md": "Mot de passe oublié : cliquez sur le lien de la page de connexion ; un lien valable 30 minutes vous est envoyé.",
        "abonnement.md": "L'abonnement est résiliable à tout moment dans Paramètres > Abonnement, avec effet à la fin du mois.",
        "support.md": "Le support répond du lundi au vendredi, de 9 h à 18 h, par chat et par e-mail.",
    }
    base = InMemoryVectorStore(PlongementsLexicaux())
    base.add_documents([Document(t, metadata={"source": s}) for s, t in docs.items()], ids=list(docs))
    return base

def formater(documents):
    return "\n".join(f"[{d.metadata['source']}] {d.page_content}" for d in documents)

prompt = ChatPromptTemplate.from_messages([
    ("system", "Répondez uniquement à partir du contexte. Citez la source entre crochets."),
    ("human", "Contexte :\n{contexte}\n\nQuestion : {question}"),
])
modele = GenericFakeChatModel(messages=iter([
    "Ouvrez le menu Factures puis cliquez sur Exporter, au format CSV ou PDF [export.md]."
]))  # double de test : réponse préparée
retriever = creer_base().as_retriever(search_kwargs={"k": 2})

# Variante qui renvoie aussi les sources : on garde les documents dans le dictionnaire.
chaine = (
    RunnablePassthrough.assign(documents=lambda d: retriever.invoke(d["question"]))
    | RunnablePassthrough.assign(contexte=lambda d: formater(d["documents"]))
    | RunnablePassthrough.assign(reponse=prompt | modele | StrOutputParser())
)
resultat = chaine.invoke({"question": "Comment exporter mes factures ?"})
print(resultat["reponse"])
print("Sources :", [d.metadata["source"] for d in resultat["documents"]])
```

```text
Ouvrez le menu Factures puis cliquez sur Exporter, au format CSV ou PDF [export.md].
Sources : ['export.md', 'abonnement.md']
```

Renvoyer les **sources** avec la réponse permet à l'interface de les afficher et à l'utilisateur de vérifier. C'est aussi ce qui rend l'évaluation possible (formation RAG, module 5).

## Ajouter un seuil et refuser sans appeler le modèle

Deux défauts subsistent : des passages hors sujet sont envoyés au modèle, et une question sans rapport avec la documentation provoque quand même un appel payant. Nous écrivons notre propre étape de recherche, qui garde les passages dont le score dépasse un **seuil**, et une fonction de **routage** (module 2) : sans passage pertinent, on renvoie un refus poli **sans appeler le modèle**.

> `as_retriever(search_type="similarity_score_threshold")` existe dans l'interface générale, mais `InMemoryVectorStore` ne fournit pas la fonction de pertinence dont ce mode a besoin (on obtient une `NotImplementedError` dans la version utilisée). Filtrer soi-même avec `similarity_search_with_score` est simple et transparent.

```python
from sklearn.feature_extraction.text import HashingVectorizer
from langchain_core.documents import Document
from langchain_core.embeddings import Embeddings
from langchain_core.language_models.fake_chat_models import FakeListChatModel
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnableLambda, RunnablePassthrough
from langchain_core.vectorstores import InMemoryVectorStore

class PlongementsLexicaux(Embeddings):
    '''Double de test : n-grammes de caractères hachés (lexical, déterministe).'''
    def __init__(self):
        self.v = HashingVectorizer(analyzer="char_wb", ngram_range=(3, 4), n_features=2048,
                                   alternate_sign=False, strip_accents="unicode")
    def embed_documents(self, textes):
        return self.v.transform(textes).toarray().tolist()
    def embed_query(self, texte):
        return self.embed_documents([texte])[0]

docs = {
    "export.md": "Pour exporter vos factures, ouvrez le menu Factures puis cliquez sur Exporter (CSV ou PDF).",
    "connexion.md": "Mot de passe oublié : cliquez sur le lien de la page de connexion ; un lien valable 30 minutes vous est envoyé.",
    "abonnement.md": "L'abonnement est résiliable à tout moment dans Paramètres > Abonnement, avec effet à la fin du mois.",
    "support.md": "Le support répond du lundi au vendredi, de 9 h à 18 h, par chat et par e-mail.",
}
base = InMemoryVectorStore(PlongementsLexicaux())
base.add_documents([Document(t, metadata={"source": s}) for s, t in docs.items()], ids=list(docs))

SEUIL = 0.25

def rechercher(d):
    resultats = base.similarity_search_with_score(d["question"], k=3)
    return [doc for doc, score in resultats if score >= SEUIL]

prompt = ChatPromptTemplate.from_messages([
    ("system", "Répondez uniquement à partir du contexte. Citez la source entre crochets."),
    ("human", "Contexte :\n{contexte}\n\nQuestion : {question}"),
])
appels = {"n": 0}
def compter(valeur):
    appels["n"] += 1
    return valeur

modele = FakeListChatModel(responses=["Utilisez le lien « Mot de passe oublié » [connexion.md]."])  # double de test
generer = (
    RunnablePassthrough.assign(contexte=lambda d: "\n".join(f"[{x.metadata['source']}] {x.page_content}" for x in d["documents"]))
    | RunnablePassthrough.assign(reponse=prompt | compter | modele | StrOutputParser())
)
refuser = RunnablePassthrough.assign(reponse=lambda d: "Je ne trouve pas cette information dans la documentation de Facturo.")

def router(d):
    return generer if d["documents"] else refuser

chaine = RunnablePassthrough.assign(documents=rechercher) | RunnableLambda(router)

for question in ["J'ai oublié mon mot de passe", "Quelle est la capitale du Pérou ?"]:
    r = chaine.invoke({"question": question})
    print(question, "->", r["reponse"], [x.metadata["source"] for x in r["documents"]])
print("Appels au modèle :", appels["n"])
```

```text
J'ai oublié mon mot de passe -> Utilisez le lien « Mot de passe oublié » [connexion.md]. ['connexion.md']
Quelle est la capitale du Pérou ? -> Je ne trouve pas cette information dans la documentation de Facturo. []
Appels au modèle : 1
```

La question hors sujet est refusée et le modèle n'a été appelé qu'une fois. Le seuil `0.25` a été choisi **pour ce double de test** en observant les scores ; avec un vrai modèle de plongement, les scores ont une autre échelle et le seuil doit être réglé sur un jeu de questions annoté, comme dans la formation RAG.

## Les variantes utiles

| Besoin | Solution LCEL |
|---|---|
| Afficher la réponse au fil de l'eau | `chaine.stream(...)` : la diffusion traverse le parallèle et le modèle |
| Traiter un lot de questions | `chaine.batch([...], config={"max_concurrency": 4})` |
| Reformuler une question de suivi avant la recherche | une étape `prompt | modèle` avant le retriever (module 4) |
| Diversifier les passages | `base.max_marginal_relevance_search(...)` (MMR, vu dans la formation RAG) |
| Restreindre selon l'utilisateur | `filter` dans `search_kwargs`, calculé à partir de l'identité |

## À retenir

- Une chaîne RAG LCEL : `{"contexte": retriever | formater, "question": RunnablePassthrough()} | prompt | modèle | analyseur`.
- Le double `ParrotFakeChatModel` montre exactement le prompt reçu par le modèle : précieux pour déboguer.
- `RunnablePassthrough.assign` permet de renvoyer la réponse **et** les documents sources.
- Un seuil de score et une fonction de routage évitent d'envoyer des passages hors sujet et d'appeler le modèle pour rien.
- Le seuil dépend du modèle de plongement : réglez-le sur des questions annotées.

## Exercices

### Exercice 1 — Lire le prompt reçu

Dans la première chaîne de la leçon (avec le perroquet et `k=2`), le contexte de la question « Comment exporter mes factures ? » contenait `export.md` puis `abonnement.md`. Expliquez pourquoi le second passage est présent et proposez deux façons de l'éviter.

```solution-text
Avec k=2, le retriever renvoie TOUJOURS les deux passages les plus proches, même si le second n'a aucun
rapport : il n'y a pas de notion de « pertinent » dans une recherche des k plus proches voisins.
Deux solutions :
- réduire k à 1 (simple, mais on perd des passages utiles quand la réponse est répartie sur deux documents) ;
- garder k plus grand mais filtrer par un seuil de score, comme dans la section « Ajouter un seuil »
  (le second passage a un score bien plus faible que le premier et passe sous le seuil de 0.25).
Dans les deux cas, le perroquet permet de vérifier le prompt réellement envoyé après la modification.
```

### Exercice 2 — Compter les sources

Écrivez une fonction `formater_numerote(documents)` qui numérote les passages (`[1] texte (source)`), afin que le modèle puisse citer `[1]`, `[2]`… Testez-la sur deux `Document`.

```solution-python
from langchain_core.documents import Document

def formater_numerote(documents):
    return "\n".join(f"[{i}] {d.page_content} ({d.metadata['source']})" for i, d in enumerate(documents, start=1))

docs = [Document("Export en CSV ou PDF.", metadata={"source": "export.md"}),
        Document("Support de 9 h à 18 h.", metadata={"source": "support.md"})]
print(formater_numerote(docs))
```

```text
[1] Export en CSV ou PDF. (export.md)
[2] Support de 9 h à 18 h. (support.md)
```

### Exercice 3 — Où placer le filtre de droits ?

Un développeur propose de récupérer les 5 meilleurs passages **sans filtre**, puis de demander au modèle « d'ignorer les documents internes si l'utilisateur est un client ». Qu'en pensez-vous ?

```solution-text
C'est dangereux. Les documents internes seraient envoyés au modèle (donc au fournisseur), et une simple consigne
dans le prompt ne garantit rien : une injection ou une erreur du modèle suffirait à les divulguer.
Le filtrage des droits doit se faire AVANT le modèle, dans la recherche : filter calculé à partir de l'identité
de l'utilisateur (côté serveur, jamais d'après ce que l'utilisateur affirme). Le modèle ne doit recevoir que
des passages que l'utilisateur a le droit de lire.
```
"""

# ---------------------------------------------------------------------------
# Module 4 — Outils, mémoire et robustesse
# ---------------------------------------------------------------------------
M4_L1 = r"""
## Rappel : le modèle demande, votre code exécute

Dans la formation LLM, vous avez écrit à la main une boucle d'**utilisation d'outils** : on décrit des fonctions au modèle, il répond par une **demande d'appel** (nom + arguments), votre code exécute la fonction et renvoie le résultat, puis le modèle rédige sa réponse. Le modèle n'exécute jamais rien lui-même.

LangChain standardise chaque étape :

| Étape | Brique LangChain |
|---|---|
| décrire une fonction comme outil | décorateur `@tool` (ou une classe Pydantic) |
| déclarer les outils au modèle | `modele.bind_tools([...])` |
| lire les demandes d'appel | `AIMessage.tool_calls` |
| renvoyer le résultat | `ToolMessage`, produit par `outil.invoke(appel)` |

## Définir un outil avec `@tool`

Le décorateur `@tool` transforme une fonction en outil. Il en déduit le **nom** (nom de la fonction), la **description** (la docstring) et le **schéma des arguments** (les annotations de type). Ces trois éléments sont envoyés au modèle : une description précise est essentielle, c'est elle qui lui indique quand utiliser l'outil.

```python
from langchain_core.tools import tool

FACTURES = {"F-118": {"statut": "payée", "montant": 240.0}, "F-119": {"statut": "en attente", "montant": 99.0}}

@tool
def statut_facture(numero: str) -> str:
    '''Renvoie le statut et le montant d'une facture Facturo à partir de son numéro (format F-123).'''
    facture = FACTURES.get(numero.strip().upper())
    if facture is None:
        return f"Facture {numero} introuvable."
    return f"Facture {numero} : {facture['statut']}, {facture['montant']:.2f} euros."

print(statut_facture.name)
print(statut_facture.description)
print(statut_facture.args)
print(statut_facture.invoke({"numero": "f-119"}))
```

```text
statut_facture
Renvoie le statut et le montant d'une facture Facturo à partir de son numéro (format F-123).
{'numero': {'title': 'Numero', 'type': 'string'}}
Facture f-119 : en attente, 99.00 euros.
```

Un outil est un Runnable : on l'appelle avec `invoke` et un dictionnaire d'arguments. Les arguments sont **validés** par Pydantic avant l'exécution.

Pour décrire chaque argument et ajouter des contraintes, on fournit un schéma Pydantic avec `args_schema` :

```python
from pydantic import BaseModel, Field
from langchain_core.tools import tool

class ArgumentsRemise(BaseModel):
    montant: float = Field(gt=0, description="montant hors taxes en euros")
    pourcentage: int = Field(ge=0, le=30, description="remise en pour cent, 30 au maximum")

@tool(args_schema=ArgumentsRemise)
def appliquer_remise(montant: float, pourcentage: int) -> float:
    '''Calcule le montant après remise commerciale.'''
    return round(montant * (1 - pourcentage / 100), 2)

print(appliquer_remise.invoke({"montant": 200, "pourcentage": 15}))
try:
    appliquer_remise.invoke({"montant": 200, "pourcentage": 80})
except Exception as erreur:
    print(type(erreur).__name__, "-", str(erreur).splitlines()[1])
```

```text
170.0
ValidationError - pourcentage
```

La contrainte `le=30` protège votre application : même si le modèle demande une remise de 80 %, l'outil refuse.

## Ce que voit le modèle

`convert_to_openai_tool` montre la description envoyée au fournisseur, au format JSON Schema le plus répandu :

```python
import json

from langchain_core.tools import tool
from langchain_core.utils.function_calling import convert_to_openai_tool

@tool
def statut_facture(numero: str) -> str:
    '''Renvoie le statut d'une facture Facturo à partir de son numéro (format F-123).'''
    return "payée"

print(json.dumps(convert_to_openai_tool(statut_facture), ensure_ascii=False, indent=2))
```

```text
{
  "type": "function",
  "function": {
    "name": "statut_facture",
    "description": "Renvoie le statut d'une facture Facturo à partir de son numéro (format F-123).",
    "parameters": {
      "properties": {
        "numero": {
          "type": "string"
        }
      },
      "required": [
        "numero"
      ],
      "type": "object"
    }
  }
}
```

## `bind_tools` et `tool_calls`

`modele.bind_tools([outils])` renvoie un Runnable qui envoie la description des outils à chaque appel. La réponse peut alors contenir des **`tool_calls`** : une liste de dictionnaires avec `name`, `args` et un identifiant `id`.

Les modèles factices fournis ne savent pas déclarer d'outils. Nous utilisons le petit **double de test** de la leçon 3.1, `ModeleFacticeOutils`, qui accepte `bind_tools` et renvoie des messages préparés, dont un message contenant une demande d'appel. Avec un vrai modèle, c'est lui qui déciderait d'appeler l'outil.

```python
from langchain_core.language_models.fake_chat_models import GenericFakeChatModel
from langchain_core.messages import AIMessage
from langchain_core.tools import tool
from langchain_core.utils.function_calling import convert_to_openai_tool

class ModeleFacticeOutils(GenericFakeChatModel):
    '''Double de test : accepte bind_tools et renvoie les messages préparés (avec tool_calls).'''
    def bind_tools(self, tools, *, tool_choice=None, **kwargs):
        return self.bind(tools=[convert_to_openai_tool(t) for t in tools], **kwargs)

@tool
def statut_facture(numero: str) -> str:
    '''Renvoie le statut d'une facture Facturo à partir de son numéro (format F-123).'''
    return {"F-118": "payée"}.get(numero, "introuvable")

demande = AIMessage(content="", tool_calls=[{"name": "statut_facture", "args": {"numero": "F-118"}, "id": "appel_1"}])
modele = ModeleFacticeOutils(messages=iter([demande])).bind_tools([statut_facture])

reponse = modele.invoke("La facture F-118 est-elle payée ?")
print(repr(reponse.content), reponse.tool_calls)

resultat = statut_facture.invoke(reponse.tool_calls[0])   # on passe l'appel entier
print(type(resultat).__name__, resultat.tool_call_id, resultat.content)
```

```text
'' [{'name': 'statut_facture', 'args': {'numero': 'F-118'}, 'id': 'appel_1', 'type': 'tool_call'}]
ToolMessage appel_1 payée
```

Point pratique : quand on passe à `invoke` l'**appel d'outil complet** (le dictionnaire de `tool_calls`), l'outil renvoie directement un `ToolMessage` portant le bon `tool_call_id`, prêt à être ajouté à la conversation. Le fournisseur se sert de cet identifiant pour relier chaque résultat à sa demande.

## La boucle d'exécution complète

On assemble : appeler le modèle, exécuter les outils demandés, renvoyer les résultats, recommencer jusqu'à une réponse sans demande d'appel. Le double de test renvoie d'abord la demande d'appel, puis la réponse finale préparée.

```python
from langchain_core.language_models.fake_chat_models import GenericFakeChatModel
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage, ToolMessage
from langchain_core.tools import tool
from langchain_core.utils.function_calling import convert_to_openai_tool

class ModeleFacticeOutils(GenericFakeChatModel):
    '''Double de test : accepte bind_tools et renvoie les messages préparés (avec tool_calls).'''
    def bind_tools(self, tools, *, tool_choice=None, **kwargs):
        return self.bind(tools=[convert_to_openai_tool(t) for t in tools], **kwargs)

@tool
def statut_facture(numero: str) -> str:
    '''Renvoie le statut d'une facture Facturo à partir de son numéro (format F-123).'''
    return {"F-118": "payée le 3 novembre", "F-119": "en attente"}.get(numero, "introuvable")

OUTILS = {t.name: t for t in [statut_facture]}       # liste blanche des outils autorisés

modele = ModeleFacticeOutils(messages=iter([
    AIMessage("", tool_calls=[{"name": "statut_facture", "args": {"numero": "F-118"}, "id": "a1"},
                              {"name": "statut_facture", "args": {"numero": "F-119"}, "id": "a2"}]),
    AIMessage("La F-118 a été payée le 3 novembre ; la F-119 est encore en attente."),
])).bind_tools(list(OUTILS.values()))

def converser(question, max_tours=5):
    messages = [SystemMessage("Vous êtes l'assistant de Facturo."), HumanMessage(question)]
    for _ in range(max_tours):
        reponse = modele.invoke(messages)
        messages.append(reponse)
        if not reponse.tool_calls:
            return reponse.content, messages
        for appel in reponse.tool_calls:
            outil = OUTILS.get(appel["name"])
            if outil is None:
                messages.append(ToolMessage(f"Outil inconnu : {appel['name']}", tool_call_id=appel["id"], status="error"))
            else:
                messages.append(outil.invoke(appel))
    return "Désolé, je n'ai pas pu terminer.", messages

texte, messages = converser("Où en sont mes factures F-118 et F-119 ?")
for m in messages:
    print(f"{m.type:6} | {m.content or m.tool_calls}")
```

```text
system | Vous êtes l'assistant de Facturo.
human  | Où en sont mes factures F-118 et F-119 ?
ai     | [{'name': 'statut_facture', 'args': {'numero': 'F-118'}, 'id': 'a1', 'type': 'tool_call'}, {'name': 'statut_facture', 'args': {'numero': 'F-119'}, 'id': 'a2', 'type': 'tool_call'}]
tool   | payée le 3 novembre
tool   | en attente
ai     | La F-118 a été payée le 3 novembre ; la F-119 est encore en attente.
```

Trois garde-fous figurent dans cette boucle : une **liste blanche** d'outils, un **nombre maximal de tours** (un modèle peut boucler) et un message d'erreur renvoyé au modèle plutôt qu'un plantage.

## Les erreurs dans un outil

Si un outil lève une exception, la boucle s'interrompt. Pour renvoyer l'erreur **au modèle**, qui pourra reformuler ou s'excuser, levez une `ToolException` et activez `handle_tool_error` : l'outil renvoie alors un `ToolMessage` de statut `error` au lieu de planter.

```python
from langchain_core.tools import ToolException, tool

@tool
def telecharger_facture(numero: str) -> str:
    '''Renvoie le lien de téléchargement d'une facture (format F-123).'''
    if not numero.startswith("F-"):
        raise ToolException(f"Numéro invalide : {numero}. Format attendu : F-123.")
    return f"https://facturo.exemple.fr/factures/{numero}.pdf"

telecharger_facture.handle_tool_error = True
appel = {"name": "telecharger_facture", "args": {"numero": "118"}, "id": "a1", "type": "tool_call"}
message = telecharger_facture.invoke(appel)
print(message.status, "|", message.content)
```

```text
error | Numéro invalide : 118. Format attendu : F-123.
```

## Une boucle d'agent avec LangGraph

Écrire la boucle à la main est formateur, mais en pratique on s'appuie sur **LangGraph**, qui modélise l'application comme un **graphe** : un nœud « agent » appelle le modèle, un nœud « tools » exécute les outils (`ToolNode`), et une condition (`tools_condition`) choisit d'aller vers les outils ou de terminer.

```python
from langchain_core.language_models.fake_chat_models import GenericFakeChatModel
from langchain_core.messages import AIMessage, HumanMessage
from langchain_core.tools import tool
from langchain_core.utils.function_calling import convert_to_openai_tool
from langgraph.graph import START, MessagesState, StateGraph
from langgraph.prebuilt import ToolNode, tools_condition

class ModeleFacticeOutils(GenericFakeChatModel):
    '''Double de test : accepte bind_tools et renvoie les messages préparés (avec tool_calls).'''
    def bind_tools(self, tools, *, tool_choice=None, **kwargs):
        return self.bind(tools=[convert_to_openai_tool(t) for t in tools], **kwargs)

@tool
def statut_facture(numero: str) -> str:
    '''Renvoie le statut d'une facture Facturo à partir de son numéro (format F-123).'''
    return {"F-118": "payée"}.get(numero, "introuvable")

modele = ModeleFacticeOutils(messages=iter([
    AIMessage("", tool_calls=[{"name": "statut_facture", "args": {"numero": "F-118"}, "id": "a1"}]),
    AIMessage("Votre facture F-118 est payée."),
])).bind_tools([statut_facture])

def agent(etat: MessagesState):
    return {"messages": [modele.invoke(etat["messages"])]}

graphe = StateGraph(MessagesState)
graphe.add_node("agent", agent)
graphe.add_node("tools", ToolNode([statut_facture]))
graphe.add_edge(START, "agent")
graphe.add_conditional_edges("agent", tools_condition)   # vers "tools" ou fin
graphe.add_edge("tools", "agent")
application = graphe.compile()

sortie = application.invoke({"messages": [HumanMessage("La F-118 est-elle payée ?")]})
print([m.type for m in sortie["messages"]])
print(sortie["messages"][-1].content)
```

```text
['human', 'ai', 'tool', 'ai']
Votre facture F-118 est payée.
```

Le paquet `langchain` (non installé ici) propose aussi une fonction prête à l'emploi, `create_agent` (module `langchain.agents`), qui construit ce type de graphe à partir d'un modèle et d'une liste d'outils. Dans la version de LangGraph utilisée, l'ancienne fonction `create_react_agent` affiche d'ailleurs un avertissement de dépréciation qui renvoie vers elle.

## À retenir

- `@tool` déduit nom, description et schéma d'une fonction ; `args_schema` ajoute descriptions et contraintes Pydantic.
- `bind_tools` déclare les outils au modèle ; sa réponse contient des `tool_calls` (`name`, `args`, `id`).
- `outil.invoke(appel)` avec l'appel complet renvoie un `ToolMessage` relié par son `tool_call_id`.
- Une boucle sûre : liste blanche d'outils, nombre maximal de tours, erreurs renvoyées au modèle (`ToolException`, `handle_tool_error`).
- LangGraph (`ToolNode`, `tools_condition`) ou `create_agent` du paquet `langchain` évitent de réécrire la boucle.

## Exercices

### Exercice 1 — Un outil de conversion

Écrivez un outil `prix_ttc(prix_ht: float, taux: float = 0.2)` qui renvoie le prix TTC arrondi au centime. Affichez son schéma d'arguments, puis appelez-le avec `{"prix_ht": 49.9}` et `{"prix_ht": 100, "taux": 0.055}`.

```solution-python
from langchain_core.tools import tool

@tool
def prix_ttc(prix_ht: float, taux: float = 0.2) -> float:
    '''Calcule un prix toutes taxes comprises à partir du prix hors taxes et du taux de TVA (0.2 par défaut).'''
    return round(prix_ht * (1 + taux), 2)

print(prix_ttc.args)
print(prix_ttc.invoke({"prix_ht": 49.9}), prix_ttc.invoke({"prix_ht": 100, "taux": 0.055}))
```

```text
{'prix_ht': {'title': 'Prix Ht', 'type': 'number'}, 'taux': {'default': 0.2, 'title': 'Taux', 'type': 'number'}}
59.88 105.5
```

### Exercice 2 — Refuser un outil non autorisé

Le modèle (double de test) demande l'outil `supprimer_compte`, qui n'est pas dans votre liste blanche. Écrivez le code qui produit, pour chaque appel, soit le `ToolMessage` de l'outil, soit un `ToolMessage` d'erreur.

```solution-python
from langchain_core.messages import AIMessage, ToolMessage
from langchain_core.tools import tool

@tool
def statut_facture(numero: str) -> str:
    '''Renvoie le statut d'une facture (format F-123).'''
    return "payée"

OUTILS = {statut_facture.name: statut_facture}
reponse = AIMessage("", tool_calls=[
    {"name": "statut_facture", "args": {"numero": "F-1"}, "id": "a1"},
    {"name": "supprimer_compte", "args": {"client": "c42"}, "id": "a2"},
])
for appel in reponse.tool_calls:
    outil = OUTILS.get(appel["name"])
    message = outil.invoke(appel) if outil else ToolMessage(
        f"Outil non autorisé : {appel['name']}", tool_call_id=appel["id"], status="error")
    print(message.tool_call_id, message.status, message.content)
```

```text
a1 success payée
a2 error Outil non autorisé : supprimer_compte
```

### Exercice 3 — Les bons garde-fous

Un outil `rembourser(client, montant)` effectue un vrai remboursement. Quelles précautions prenez-vous avant de le donner à un modèle ?

```solution-text
- Valider les arguments avec un schéma strict (montant > 0, plafond, client existant) dans l'outil lui-même.
- Vérifier les droits côté serveur : l'utilisateur connecté peut-il rembourser CE client ? Ne jamais se fier
  à l'identité indiquée par le modèle ou par le texte de l'utilisateur.
- Demander une confirmation humaine pour une action irréversible (l'agent propose, un humain valide).
- Journaliser chaque appel (qui, quoi, quand) et limiter le nombre d'appels par conversation.
- Préférer, si possible, un outil qui crée une demande de remboursement plutôt qu'un remboursement direct.
```
"""

M4_L2 = r"""
## La mémoire, c'est l'historique

Vous l'avez vu au module 1 : un modèle est **sans état**. Ce qu'on appelle la « mémoire » d'un assistant, c'est l'**historique de conversation** que l'application conserve et renvoie à chaque tour. Il faut donc répondre à trois questions :

1. **où** ranger l'historique de chaque conversation (une session par utilisateur) ;
2. **combien** en renvoyer, car la fenêtre de contexte et le coût sont limités ;
3. **comment** le conserver entre deux requêtes, voire entre deux redémarrages du serveur.

## Un historique explicite avec `MessagesPlaceholder`

La solution la plus simple et la plus transparente : stocker une liste de messages par session et l'insérer dans le prompt avec `MessagesPlaceholder`.

```python
from langchain_core.language_models.fake_chat_models import FakeListChatModel
from langchain_core.messages import AIMessage, HumanMessage
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder

prompt = ChatPromptTemplate.from_messages([
    ("system", "Vous êtes l'assistant de Facturo."),
    MessagesPlaceholder("historique"),
    ("human", "{question}"),
])
modele = FakeListChatModel(responses=["Bonjour Nadia, que puis-je faire ?", "Vous vous appelez Nadia."])  # double de test
chaine = prompt | modele | StrOutputParser()

sessions: dict[str, list] = {}

def discuter(session_id: str, question: str) -> str:
    historique = sessions.setdefault(session_id, [])
    reponse = chaine.invoke({"historique": historique, "question": question})
    historique.extend([HumanMessage(question), AIMessage(reponse)])
    return reponse

print(discuter("nadia-1", "Bonjour, je suis Nadia."))
print(discuter("nadia-1", "Comment je m'appelle ?"))
print({sid: len(h) for sid, h in sessions.items()})
```

```text
Bonjour Nadia, que puis-je faire ?
Vous vous appelez Nadia.
{'nadia-1': 4}
```

Ce code fonctionne, mais l'historique disparaît au redémarrage et grossit sans limite. Réglons d'abord la taille.

## Limiter la taille : `trim_messages`

Chaque message envoyé coûte des jetons et la fenêtre de contexte est limitée. `trim_messages` garde la fin de la conversation (`strategy="last"`) dans un budget donné, en conservant le message système (`include_system=True`) et en commençant par un message humain (`start_on="human"`), pour ne pas laisser une réponse orpheline en tête.

Le paramètre `token_counter` dit comment compter : ici `len`, qui compte **des messages** (pratique pour un exemple lisible). En production, on passe le modèle lui-même (s'il sait compter ses jetons) ou la fonction approximative `count_tokens_approximately`.

```python
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage, trim_messages

historique = [
    SystemMessage("Vous êtes l'assistant de Facturo."),
    HumanMessage("Bonjour, je suis Nadia."), AIMessage("Bonjour Nadia !"),
    HumanMessage("Comment exporter ?"), AIMessage("Menu Factures > Exporter."),
    HumanMessage("Et en PDF ?"), AIMessage("Choisissez le format PDF."),
    HumanMessage("Merci, autre question : la TVA ?"),
]
garde = trim_messages(historique, max_tokens=4, token_counter=len, strategy="last",
                      include_system=True, start_on="human")
for m in garde:
    print(f"{m.type:6} | {m.content}")
```

```text
system | Vous êtes l'assistant de Facturo.
human  | Et en PDF ?
ai     | Choisissez le format PDF.
human  | Merci, autre question : la TVA ?
```

Avec un budget de 4 messages, on garde le message système et les trois derniers messages, qui commencent bien par une question. Si la coupure était tombée sur une réponse de l'assistant, `start_on="human"` l'aurait retirée (vous le verrez dans l'exercice 2). L'assistant a en revanche « oublié » que l'utilisatrice s'appelle Nadia : c'est le prix de la troncature.

```python
from langchain_core.messages import AIMessage, HumanMessage
from langchain_core.messages.utils import count_tokens_approximately

messages = [HumanMessage("Bonjour, ma facture F-118 est introuvable."), AIMessage("Je regarde cela.")]
print(count_tokens_approximately(messages))
```

```text
25
```

> `count_tokens_approximately` donne un ordre de grandeur sans tokeniseur. Pour une facturation précise, fiez-vous à l'`usage_metadata` renvoyé par le fournisseur.

## Résumer plutôt qu'oublier

Une alternative à la troncature : **résumer** les anciens échanges avec le modèle et ne garder que ce résumé plus les derniers messages. On perd des détails mais on garde l'essentiel (le prénom, le sujet). Voici le principe, avec un double de test qui renvoie un résumé préparé :

```python
from langchain_core.language_models.fake_chat_models import FakeListChatModel
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage, get_buffer_string
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate

resumeur = (
    ChatPromptTemplate.from_template("Résumez cette conversation en une phrase :\n{conversation}")
    | FakeListChatModel(responses=["Nadia cherche à exporter ses factures en PDF."])   # double de test
    | StrOutputParser()
)

def compacter(historique, garder=2):
    anciens, recents = historique[:-garder], historique[-garder:]
    if not anciens:
        return historique
    resume = resumeur.invoke({"conversation": get_buffer_string(anciens)})
    return [SystemMessage(f"Résumé de la conversation précédente : {resume}")] + recents

historique = [HumanMessage("Bonjour, je suis Nadia."), AIMessage("Bonjour Nadia !"),
              HumanMessage("Comment exporter en PDF ?"), AIMessage("Menu Factures > Exporter > PDF."),
              HumanMessage("Et la TVA ?"), AIMessage("Elle figure sur chaque ligne.")]
for m in compacter(historique):
    print(f"{m.type:6} | {m.content}")
```

```text
system | Résumé de la conversation précédente : Nadia cherche à exporter ses factures en PDF.
human  | Et la TVA ?
ai     | Elle figure sur chaque ligne.
```

Le résumé coûte un appel au modèle : on ne le déclenche que lorsque l'historique dépasse un seuil.

## Une remarque sur les anciennes API

Vous rencontrerez dans des tutoriels `RunnableWithMessageHistory`, `InMemoryChatMessageHistory` ou, plus anciens encore, `ConversationBufferMemory`. Dans la version de `langchain-core` utilisée ici, `RunnableWithMessageHistory` et `InMemoryChatMessageHistory` affichent un **avertissement de dépréciation** qui recommande la persistance de LangGraph. Nous ne les utilisons donc pas.

## La persistance avec LangGraph

LangGraph gère l'historique pour vous grâce à un **checkpointer** (un enregistreur d'état) : à chaque étape, l'état du graphe, dont la liste des messages, est sauvegardé sous un identifiant de conversation, le `thread_id`. Au tour suivant, il suffit d'envoyer **le nouveau message** : LangGraph recharge l'historique et y ajoute la suite.

```python
from langchain_core.language_models.fake_chat_models import FakeListChatModel
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph import START, MessagesState, StateGraph

modele = FakeListChatModel(responses=["Bonjour Nadia !", "Vous êtes Nadia.", "Bonjour ! Qui êtes-vous ?"])  # double de test

def appeler_modele(etat: MessagesState):
    return {"messages": [modele.invoke(etat["messages"])]}

graphe = StateGraph(MessagesState)
graphe.add_node("modele", appeler_modele)
graphe.add_edge(START, "modele")
application = graphe.compile(checkpointer=InMemorySaver())

nadia = {"configurable": {"thread_id": "nadia-1"}}
autre = {"configurable": {"thread_id": "karim-7"}}
application.invoke({"messages": [("user", "Bonjour, je suis Nadia.")]}, nadia)
etat = application.invoke({"messages": [("user", "Qui suis-je ?")]}, nadia)
print(len(etat["messages"]), "messages dans la conversation nadia-1")
print(etat["messages"][-1].content)

etat = application.invoke({"messages": [("user", "Bonjour")]}, autre)
print(len(etat["messages"]), "messages dans la conversation karim-7")
print(application.get_state(nadia).values["messages"][0].content)
```

```text
4 messages dans la conversation nadia-1
Vous êtes Nadia.
2 messages dans la conversation karim-7
Bonjour, je suis Nadia.
```

`MessagesState` est un état prédéfini dont la clé `messages` **s'allonge** à chaque étape au lieu d'être remplacée. Chaque `thread_id` a son propre historique.

`InMemorySaver` garde les états en mémoire : parfait pour apprendre et tester, mais tout est perdu au redémarrage et il ne fonctionne pas avec plusieurs serveurs. En production, on utilise un checkpointer adossé à une base de données (des paquets existent pour SQLite et PostgreSQL, par exemple). On combine aussi la persistance avec la troncature ou le résumé : un nœud du graphe peut appeler `trim_messages` avant le modèle.

| Approche | Avantages | Limites |
|---|---|---|
| liste explicite + `MessagesPlaceholder` | simple, transparent | à persister soi-même |
| `trim_messages` | coût et taille maîtrisés | oublie le début |
| résumé | garde l'essentiel | un appel de plus, perte de détails |
| LangGraph + checkpointer | persistance par `thread_id`, reprise | une dépendance et un concept de plus |

> L'historique contient des **données personnelles**. Définissez une durée de conservation, ne stockez que le nécessaire et vérifiez qu'un utilisateur ne peut jamais lire le `thread_id` d'un autre : l'identifiant doit être associé côté serveur à l'utilisateur authentifié.

## À retenir

- La « mémoire » d'un assistant est l'**historique** que l'application stocke et renvoie à chaque tour.
- `MessagesPlaceholder` insère l'historique ; un dictionnaire de sessions suffit pour un prototype.
- `trim_messages` garde la fin de la conversation dans un budget (`include_system`, `start_on="human"`) ; le résumé est une alternative.
- `RunnableWithMessageHistory` et `InMemoryChatMessageHistory` sont dépréciés dans la version utilisée.
- LangGraph persiste l'état par `thread_id` grâce à un checkpointer (`InMemorySaver` pour les tests, une base de données en production).

## Exercices

### Exercice 1 — Deux sessions indépendantes

Avec la fonction `discuter` de la leçon (historique explicite), faites parler deux sessions différentes et vérifiez que chacune a son propre nombre de messages. Le double de test peut renvoyer « D'accord. » à chaque fois.

```solution-python
from langchain_core.language_models.fake_chat_models import FakeListChatModel
from langchain_core.messages import AIMessage, HumanMessage
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder

prompt = ChatPromptTemplate.from_messages([MessagesPlaceholder("historique"), ("human", "{question}")])
chaine = prompt | FakeListChatModel(responses=["D'accord."]) | StrOutputParser()
sessions = {}

def discuter(session_id, question):
    historique = sessions.setdefault(session_id, [])
    reponse = chaine.invoke({"historique": historique, "question": question})
    historique.extend([HumanMessage(question), AIMessage(reponse)])
    return reponse

discuter("a", "Bonjour")
discuter("a", "Une question")
discuter("b", "Salut")
print({sid: len(h) for sid, h in sessions.items()})
```

```text
{'a': 4, 'b': 2}
```

### Exercice 2 — Un budget plus large

Reprenez l'historique de la section `trim_messages` et cherchez le plus petit budget (en messages) qui conserve « Bonjour, je suis Nadia. ». Écrivez une boucle qui teste les budgets de 4 à 8.

```solution-python
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage, trim_messages

historique = [
    SystemMessage("Vous êtes l'assistant de Facturo."),
    HumanMessage("Bonjour, je suis Nadia."), AIMessage("Bonjour Nadia !"),
    HumanMessage("Comment exporter ?"), AIMessage("Menu Factures > Exporter."),
    HumanMessage("Et en PDF ?"), AIMessage("Choisissez le format PDF."),
    HumanMessage("Merci, autre question : la TVA ?"),
]
for budget in range(4, 9):
    garde = trim_messages(historique, max_tokens=budget, token_counter=len, strategy="last",
                          include_system=True, start_on="human")
    print(budget, len(garde), any(m.content == "Bonjour, je suis Nadia." for m in garde))
```

```text
4 4 False
5 4 False
6 6 False
7 6 False
8 8 True
```

Il faut un budget de 8 messages, c'est-à-dire tout l'historique. Avec un budget de 5 ou de 7, les messages gardés après le système commenceraient par une réponse de l'assistant : `start_on="human"` la retire, d'où un message de moins que le budget.

### Exercice 3 — Où ranger le `thread_id` ?

Dans une application web, d'où doit venir le `thread_id` passé à LangGraph ? Le client peut-il l'envoyer librement dans le corps de la requête ?

```solution-text
Le thread_id doit être associé côté serveur à l'utilisateur authentifié (par exemple une table conversations
avec user_id et thread_id). Le client peut envoyer l'identifiant d'une conversation, mais le serveur doit
vérifier qu'elle appartient bien à l'utilisateur connecté avant de charger l'état ; sinon, n'importe qui
pourrait lire l'historique d'un autre en devinant ou en modifiant un identifiant. Utiliser des identifiants
aléatoires longs (UUID) limite les devinettes mais ne remplace pas ce contrôle d'accès.
```
"""

M4_L3 = r"""
## Tout peut échouer

Une application qui appelle un modèle par le réseau rencontre forcément des erreurs : **délai dépassé**, **limite de débit** atteinte (trop de requêtes), fournisseur **indisponible**, clé **invalide**, réponse **mal formée**. Ces erreurs ne se traitent pas toutes de la même façon :

| Erreur | Relancer ? | Que faire |
|---|---|---|
| délai dépassé, indisponibilité passagère | oui, avec une attente croissante | `with_retry`, puis repli |
| limite de débit | oui, en attendant plus longtemps | limiter la cadence, `max_concurrency` |
| clé invalide, droits insuffisants | **non** | alerter : relancer ne changera rien |
| sortie mal formée | parfois | relancer ou valeur par défaut |
| requête trop longue | non | réduire le contexte (troncature) |

Les paquets d'intégration lèvent leurs propres classes d'exceptions (souvent celles du SDK du fournisseur) et proposent aussi des paramètres `timeout` et `max_retries` à la création du modèle. LangChain ajoute des mécanismes **génériques**, valables pour n'importe quel Runnable.

## Relancer : `with_retry`

`with_retry` enveloppe un Runnable et le relance en cas d'exception. Ses paramètres :

- `retry_if_exception_type` : les types d'exceptions qui justifient une relance (par défaut, toutes : à restreindre) ;
- `stop_after_attempt` : le nombre total de tentatives ;
- `wait_exponential_jitter` : attendre de plus en plus longtemps entre les tentatives, avec une part aléatoire (désactivé ici pour que l'exemple soit rapide et reproductible).

Simulons un service qui échoue deux fois avant de répondre :

```python
from langchain_core.runnables import RunnableLambda

tentatives = []

def service_instable(question: str) -> str:
    tentatives.append(question)
    if len(tentatives) < 3:
        raise TimeoutError(f"délai dépassé (tentative {len(tentatives)})")
    return f"Réponse à : {question}"

fiable = RunnableLambda(service_instable).with_retry(
    retry_if_exception_type=(TimeoutError,),
    stop_after_attempt=3,
    wait_exponential_jitter=False,
)
print(fiable.invoke("Où est ma facture ?"))
print("tentatives :", len(tentatives))
```

```text
Réponse à : Où est ma facture ?
tentatives : 3
```

Et une erreur qui ne doit **pas** être relancée :

```python
from langchain_core.runnables import RunnableLambda

class CleInvalide(Exception):
    pass

tentatives = []

def service(question):
    tentatives.append(question)
    raise CleInvalide("clé d'API refusée")

fiable = RunnableLambda(service).with_retry(retry_if_exception_type=(TimeoutError, ConnectionError),
                                            stop_after_attempt=3, wait_exponential_jitter=False)
try:
    fiable.invoke("test")
except CleInvalide as erreur:
    print(type(erreur).__name__, "après", len(tentatives), "tentative(s)")
```

```text
CleInvalide après 1 tentative(s)
```

> Relancer une requête qui **modifie** quelque chose (un paiement, un envoi d'e-mail) peut la faire exécuter deux fois. Ne relancez que des opérations sans effet de bord, ou rendez-les idempotentes (une même clé de requête produit un seul effet).

## Se replier : `with_fallbacks`

Quand les relances ne suffisent pas, on bascule vers une **solution de repli** (*fallback*) : un autre modèle, un autre fournisseur, ou une réponse par défaut. `with_fallbacks([...])` essaie le Runnable principal, puis chaque repli dans l'ordre.

Le double de test suivant simule un fournisseur en panne : sa méthode de génération lève toujours une erreur.

```python
from langchain_core.language_models.fake_chat_models import GenericFakeChatModel
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate

class ModeleEnPanne(GenericFakeChatModel):
    '''Double de test : simule un fournisseur indisponible.'''
    def _generate(self, messages, stop=None, run_manager=None, **kwargs):
        raise ConnectionError("fournisseur principal indisponible")

principal = ModeleEnPanne(messages=iter([]))
secours = GenericFakeChatModel(messages=iter(["Réponse du modèle de secours."]))  # double de test

modele = principal.with_fallbacks([secours])
chaine = ChatPromptTemplate.from_template("{question}") | modele | StrOutputParser()
print(chaine.invoke({"question": "Bonjour"}))
```

```text
Réponse du modèle de secours.
```

En pratique, on combine les deux : quelques relances sur le modèle principal, puis un repli.

```python
from langchain_core.language_models.fake_chat_models import GenericFakeChatModel

class ModeleEnPanne(GenericFakeChatModel):
    '''Double de test : compte les appels et échoue toujours.'''
    appels: int = 0
    def _generate(self, messages, stop=None, run_manager=None, **kwargs):
        self.appels += 1
        raise TimeoutError("délai dépassé")

principal = ModeleEnPanne(messages=iter([]))
secours = GenericFakeChatModel(messages=iter(["Réponse de secours."]))

robuste = principal.with_retry(retry_if_exception_type=(TimeoutError,), stop_after_attempt=2,
                               wait_exponential_jitter=False).with_fallbacks([secours])
print(robuste.invoke("Bonjour").content)
print("appels au principal :", principal.appels)
```

```text
Réponse de secours.
appels au principal : 2
```

## Un repli au niveau de la chaîne

Le repli peut porter sur une **chaîne entière**, pas seulement sur un modèle. Exemple : une extraction structurée qui, en cas d'échec d'analyse, renvoie une fiche par défaut « à traiter par un humain ». Le paramètre `exception_key` transmet l'exception au repli, qui peut la journaliser.

```python
from typing import Literal

from pydantic import BaseModel
from langchain_core.exceptions import OutputParserException
from langchain_core.language_models.fake_chat_models import FakeListChatModel
from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnableLambda

class Ticket(BaseModel):
    categorie: Literal["connexion", "facturation", "autre"]
    urgence: int

extraction = (
    ChatPromptTemplate.from_template("Analysez : {message}")
    | FakeListChatModel(responses=["Désolé, je ne sais pas."])      # double de test : sortie invalide
    | PydanticOutputParser(pydantic_object=Ticket)
)

def fiche_par_defaut(entree: dict) -> Ticket:
    print("repli après :", type(entree["erreur"]).__name__)
    return Ticket(categorie="autre", urgence=2)

robuste = extraction.with_fallbacks([RunnableLambda(fiche_par_defaut)],
                                    exceptions_to_handle=(OutputParserException,), exception_key="erreur")
print(robuste.invoke({"message": "Bonjour ?"}))
```

```text
repli après : OutputParserException
categorie='autre' urgence=2
```

> `exceptions_to_handle` restreint le repli aux erreurs attendues. Un bug de programmation (une `KeyError` dans votre code) ne doit pas être masqué par un repli silencieux.

## Limiter la cadence : `InMemoryRateLimiter`

Pour rester sous la limite de débit d'un fournisseur, les modèles de chat acceptent un paramètre `rate_limiter`. `InMemoryRateLimiter` autorise au plus `requests_per_second` requêtes par seconde (dans un seul processus).

```python
import time

from langchain_core.language_models.fake_chat_models import FakeListChatModel
from langchain_core.rate_limiters import InMemoryRateLimiter

limiteur = InMemoryRateLimiter(requests_per_second=10, check_every_n_seconds=0.01, max_bucket_size=1)
modele = FakeListChatModel(responses=["ok"], rate_limiter=limiteur)   # double de test

debut = time.perf_counter()
for _ in range(4):
    modele.invoke("x")
duree = time.perf_counter() - debut
print("4 appels à 10 requêtes/s au plus :", "au moins 0,3 s" if duree >= 0.3 else "trop rapide !")
```

```text
4 appels à 10 requêtes/s au plus : au moins 0,3 s
```

Ce limiteur ne coordonne pas plusieurs serveurs : à grande échelle, la limitation se fait aussi côté infrastructure (file d'attente, passerelle).

## Paramètres d'un vrai modèle

Côté fournisseur, deux paramètres sont presque toujours disponibles à la création du modèle (bloc **non exécuté**, noms à vérifier dans la documentation du paquet d'intégration) :

```python
# NON EXÉCUTÉ ICI : paquet langchain-openai, clé et réseau nécessaires.
from langchain_openai import ChatOpenAI

modele = ChatOpenAI(model="nom-du-modele", timeout=20, max_retries=2)
```

Le `timeout` évite qu'une requête bloquée retienne un utilisateur indéfiniment ; `max_retries` active les relances intégrées au SDK. N'empilez pas sans réfléchir ces relances et un `with_retry` : les tentatives se multiplient.

## À retenir

- Classez les erreurs : relancer les erreurs passagères (délai, indisponibilité), jamais une clé invalide.
- `with_retry(retry_if_exception_type=..., stop_after_attempt=..., wait_exponential_jitter=...)` relance un Runnable.
- `with_fallbacks([...])` bascule vers un autre modèle ou une autre chaîne ; `exceptions_to_handle` et `exception_key` précisent quoi rattraper.
- `InMemoryRateLimiter` limite la cadence d'un modèle dans un processus.
- Côté fournisseur, réglez `timeout` et `max_retries` sans multiplier les relances en cascade.

## Exercices

### Exercice 1 — Trois tentatives au plus

Écrivez un service qui lève `ConnectionError` aux deux premiers appels puis renvoie « ok ». Enveloppez-le pour qu'il réussisse, puis montrez qu'avec `stop_after_attempt=2` il échoue.

```solution-python
from langchain_core.runnables import RunnableLambda

def fabriquer_service():
    compteur = {"n": 0}
    def service(_):
        compteur["n"] += 1
        if compteur["n"] <= 2:
            raise ConnectionError("réseau coupé")
        return "ok"
    return RunnableLambda(service)

for essais in (3, 2):
    fiable = fabriquer_service().with_retry(retry_if_exception_type=(ConnectionError,),
                                           stop_after_attempt=essais, wait_exponential_jitter=False)
    try:
        print(essais, "->", fiable.invoke("x"))
    except ConnectionError as erreur:
        print(essais, "-> échec :", erreur)
```

```text
3 -> ok
2 -> échec : réseau coupé
```

### Exercice 2 — Une chaîne de replis

Construisez un modèle principal en panne, un premier repli en panne lui aussi, et un second repli qui répond « Service dégradé : réessayez plus tard. ». Vérifiez que la réponse vient du second repli.

```solution-python
from langchain_core.language_models.fake_chat_models import GenericFakeChatModel

class ModeleEnPanne(GenericFakeChatModel):
    def _generate(self, messages, stop=None, run_manager=None, **kwargs):
        raise ConnectionError("indisponible")

principal = ModeleEnPanne(messages=iter([]))
repli_1 = ModeleEnPanne(messages=iter([]))
repli_2 = GenericFakeChatModel(messages=iter(["Service dégradé : réessayez plus tard."]))
print(principal.with_fallbacks([repli_1, repli_2]).invoke("Bonjour").content)
```

```text
Service dégradé : réessayez plus tard.
```

### Exercice 3 — Diagnostiquer

Une application relance toutes les erreurs 5 fois avec `with_retry()` sans paramètre, et le SDK du fournisseur est configuré avec `max_retries=3`. Les utilisateurs se plaignent d'attentes très longues lorsque la clé d'API a expiré. Expliquez et corrigez.

```solution-text
with_retry() sans retry_if_exception_type relance TOUTES les exceptions, y compris l'erreur d'authentification,
qui ne peut pas réussir. Et chaque tentative de with_retry déclenche elle-même jusqu'à 3 relances du SDK :
les tentatives se multiplient (jusqu'à 5 × 4 = 20 requêtes), avec des attentes croissantes.
Correction : restreindre retry_if_exception_type aux erreurs passagères (délai, indisponibilité, limite de débit),
choisir un seul niveau de relance (SDK ou LangChain), ajouter un timeout, et faire remonter immédiatement
l'erreur d'authentification avec une alerte pour l'équipe.
```
"""

# ---------------------------------------------------------------------------
# Module 5 — Tester, observer et déployer
# ---------------------------------------------------------------------------
M5_L1 = r"""
## Voir ce qui se passe dans une chaîne

Une chaîne LCEL enchaîne des étapes imbriquées : quand la réponse est mauvaise, il faut savoir **quel prompt** a été envoyé, **quels documents** ont été retrouvés, **quel outil** a été appelé et **combien** cela a coûté. LangChain émet des **événements** à chaque étape : début et fin d'une chaîne, d'un appel au modèle, d'un outil, d'un retriever, et les erreurs. On les capte avec des **callbacks** (fonctions de rappel).

## Écrire un gestionnaire de callbacks

Un gestionnaire hérite de `BaseCallbackHandler` et redéfinit les méthodes qui l'intéressent : `on_chain_start`, `on_chain_end`, `on_chat_model_start`, `on_llm_end`, `on_tool_start`, `on_tool_end`, `on_retriever_start`, `on_chain_error`, `on_llm_error`…

On le transmet dans la configuration d'exécution : `config={"callbacks": [gestionnaire]}`. Ainsi passé, il est **propagé** à toutes les étapes imbriquées.

```python
from langchain_core.callbacks import BaseCallbackHandler
from langchain_core.language_models.fake_chat_models import GenericFakeChatModel
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate

class Journal(BaseCallbackHandler):
    '''Affiche les appels au modèle et leurs réponses.'''
    def on_chat_model_start(self, serialized, messages, **kwargs):
        print(f"[modèle] {len(messages[0])} messages reçus, dernier : {messages[0][-1].content!r}")
    def on_llm_end(self, response, **kwargs):
        print(f"[modèle] réponse : {response.generations[0][0].text!r}")
    def on_chain_error(self, error, **kwargs):
        print(f"[erreur] {type(error).__name__} : {error}")

prompt = ChatPromptTemplate.from_messages([("system", "Soyez bref."), ("human", "{question}")])
modele = GenericFakeChatModel(messages=iter(["Menu Factures > Exporter."]))  # double de test
chaine = prompt | modele | StrOutputParser()

print(chaine.invoke({"question": "Comment exporter ?"}, config={"callbacks": [Journal()]}))
```

```text
[modèle] 2 messages reçus, dernier : 'Comment exporter ?'
[modèle] réponse : 'Menu Factures > Exporter.'
Menu Factures > Exporter.
```

> Passé au **constructeur** d'un objet (`GenericFakeChatModel(..., callbacks=[...])`), un gestionnaire ne reçoit que les événements de cet objet. Passé dans `config` lors de l'appel, il reçoit ceux de toute la chaîne : c'est en général ce que l'on veut.

## Un traceur local

Chaque événement porte un identifiant d'exécution `run_id` et celui de son parent, `parent_run_id`. Avec eux, on reconstruit l'**arbre d'exécution**, exactement ce qu'affichent les outils de traçage hébergés.

```python
from langchain_core.callbacks import BaseCallbackHandler
from langchain_core.language_models.fake_chat_models import GenericFakeChatModel
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough

class TraceurLocal(BaseCallbackHandler):
    '''Reconstruit l'arbre d'exécution grâce à run_id et parent_run_id.'''
    def __init__(self):
        self.niveaux, self.lignes = {}, []
    def _debut(self, nom, run_id, parent_run_id):
        niveau = self.niveaux.get(parent_run_id, -1) + 1
        self.niveaux[run_id] = niveau
        self.lignes.append("  " * niveau + nom)
    def on_chain_start(self, serialized, inputs, *, run_id, parent_run_id=None, **kwargs):
        self._debut(kwargs.get("name") or "chaîne", run_id, parent_run_id)
    def on_chat_model_start(self, serialized, messages, *, run_id, parent_run_id=None, **kwargs):
        self._debut(f"modèle ({len(messages[0])} messages)", run_id, parent_run_id)

prompt = ChatPromptTemplate.from_messages([("system", "Soyez bref."), ("human", "{question}")])
chaine = (
    RunnablePassthrough.assign(question=lambda d: d["question"].strip())
    | prompt
    | GenericFakeChatModel(messages=iter(["D'accord."]))   # double de test
    | StrOutputParser()
)
traceur = TraceurLocal()
chaine.invoke({"question": "  Bonjour  "}, config={"callbacks": [traceur], "run_name": "assistant"})
print("\n".join(traceur.lignes))
```

```text
assistant
  RunnableAssign<question>
    RunnableParallel<question>
      RunnableLambda
  ChatPromptTemplate
  modèle (2 messages)
  StrOutputParser
```

On reconnaît la structure : la chaîne nommée `assistant`, l'étape `assign` (qui contient un parallèle et une fonction), le prompt, le modèle et l'analyseur. En ajoutant l'heure de début et de fin, ce traceur mesurerait aussi la durée de chaque étape. `langchain-core` fournit d'ailleurs `ConsoleCallbackHandler` (module `langchain_core.tracers`), qui affiche une trace détaillée avec les durées.

## Compter les jetons

`get_usage_metadata_callback` est un gestionnaire de contexte qui additionne l'`usage_metadata` de tous les appels au modèle effectués dans le bloc `with`, regroupés par nom de modèle. Avec un double de test, on fixe soi-même ces chiffres, ce qui permet de **tester** un calcul de coût.

```python
from langchain_core.callbacks import get_usage_metadata_callback
from langchain_core.language_models.fake_chat_models import GenericFakeChatModel
from langchain_core.messages import AIMessage

def preparer(texte, entree, sortie):
    return AIMessage(texte, usage_metadata={"input_tokens": entree, "output_tokens": sortie,
                                            "total_tokens": entree + sortie},
                     response_metadata={"model_name": "modele-factice"})

modele = GenericFakeChatModel(messages=iter([preparer("Oui.", 120, 4), preparer("Non.", 95, 3)]))
with get_usage_metadata_callback() as compteur:
    modele.invoke("Question 1")
    modele.invoke("Question 2")
usage = compteur.usage_metadata["modele-factice"]
print(sorted(compteur.usage_metadata), usage["input_tokens"], usage["output_tokens"], usage["total_tokens"])
```

```text
['modele-factice'] 215 7 222
```

Multipliez ces totaux par le tarif en vigueur de votre fournisseur (il évolue : ne le codez pas en dur sans date) pour estimer le coût d'une requête.

## Les événements diffusés : `astream_events`

`astream_events` diffuse tous les événements d'une exécution sous forme de dictionnaires (`event`, `name`, `data`…). C'est pratique pour afficher dans une interface à la fois la réponse qui s'écrit **et** les étapes intermédiaires (« recherche dans la documentation… »).

```python
import asyncio

from langchain_core.language_models.fake_chat_models import GenericFakeChatModel
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate

chaine = (ChatPromptTemplate.from_template("{question}")
          | GenericFakeChatModel(messages=iter(["Export disponible en CSV"]))   # double de test
          | StrOutputParser())

async def main():
    async for evenement in chaine.astream_events({"question": "Formats ?"}, version="v2"):
        if evenement["event"] in ("on_chat_model_start", "on_chat_model_end"):
            print(evenement["event"], evenement["name"])
        elif evenement["event"] == "on_chat_model_stream":
            print("  morceau :", repr(evenement["data"]["chunk"].content))

asyncio.run(main())
```

```text
on_chat_model_start GenericFakeChatModel
  morceau : 'Export'
  morceau : ' '
  morceau : 'disponible'
  morceau : ' '
  morceau : 'en'
  morceau : ' '
  morceau : 'CSV'
on_chat_model_end GenericFakeChatModel
```

## Tester une application LLM

Une application LLM se teste comme toute autre application, à condition de **séparer** ce qui est déterministe de ce qui ne l'est pas :

| Quoi tester | Comment |
|---|---|
| gabarits de prompts | vérifier les messages produits pour des variables données |
| analyseurs, schémas Pydantic | sorties valides et invalides |
| outils | appel direct avec `invoke`, cas d'erreur |
| logique de chaîne (routage, seuil, sources) | modèles factices aux réponses préparées |
| prompt réellement reçu par le modèle | `ParrotFakeChatModel` ou un callback |
| qualité des réponses d'un vrai modèle | **évaluation** sur un jeu de questions (formation RAG), pas un test unitaire |

Les tests unitaires doivent être **rapides, gratuits et reproductibles** : jamais d'appel réseau à un vrai fournisseur. C'est précisément le rôle des doubles de test.

```python
import io
import unittest

from langchain_core.language_models.fake_chat_models import FakeListChatModel, ParrotFakeChatModel
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnableLambda

PROMPT = ChatPromptTemplate.from_messages([
    ("system", "Vous êtes l'assistant de {produit}."),
    ("human", "{question}"),
])

def creer_chaine(modele):
    '''La chaîne reçoit son modèle en paramètre : on peut lui passer un double de test.'''
    def router(d):
        if not d["question"].strip():
            return RunnableLambda(lambda _: "Votre question est vide.")
        return PROMPT | modele | StrOutputParser()
    return RunnableLambda(router)

class TestsChaine(unittest.TestCase):
    def test_prompt_contient_le_produit(self):
        messages = PROMPT.invoke({"produit": "Facturo", "question": "Bonjour"}).to_messages()
        self.assertEqual(messages[0].content, "Vous êtes l'assistant de Facturo.")

    def test_reponse_du_modele(self):
        chaine = creer_chaine(FakeListChatModel(responses=["Menu Factures."]))
        self.assertEqual(chaine.invoke({"produit": "Facturo", "question": "Export ?"}), "Menu Factures.")

    def test_question_recue_par_le_modele(self):
        chaine = creer_chaine(ParrotFakeChatModel())
        self.assertEqual(chaine.invoke({"produit": "Facturo", "question": "Export ?"}), "Export ?")

    def test_question_vide_sans_appel_au_modele(self):
        modele = FakeListChatModel(responses=["ne doit pas servir"])
        reponse = creer_chaine(modele).invoke({"produit": "Facturo", "question": "   "})
        self.assertEqual(reponse, "Votre question est vide.")
        self.assertEqual(modele.i, 0)        # l'indice de réponse n'a pas bougé : aucun appel

suite = unittest.defaultTestLoader.loadTestsFromTestCase(TestsChaine)
resultat = unittest.TextTestRunner(stream=io.StringIO(), verbosity=0).run(suite)
print(f"{resultat.testsRun} tests, {len(resultat.failures)} échec(s), {len(resultat.errors)} erreur(s)")
```

```text
4 tests, 0 échec(s), 0 erreur(s)
```

Le résumé est affiché sans la durée d'exécution, pour que la sortie soit identique à chaque lancement. Dans un projet, on écrit plutôt ces tests dans un fichier `tests/test_chaine.py` et on les lance avec **pytest**, qui découvre automatiquement les fonctions `test_…` :

```python
from langchain_core.language_models.fake_chat_models import FakeListChatModel
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate

def test_chaine_renvoie_la_reponse_du_modele():
    chaine = ChatPromptTemplate.from_template("{q}") | FakeListChatModel(responses=["ok"]) | StrOutputParser()
    assert chaine.invoke({"q": "Bonjour"}) == "ok"
```

```bash
pytest -q tests/        # lance tous les tests du dossier
```

## À retenir

- Les **callbacks** captent les événements (début, fin, erreurs) de chaque étape ; passés dans `config`, ils sont propagés à toute la chaîne.
- `run_id` et `parent_run_id` permettent de reconstruire l'arbre d'exécution : c'est le principe du traçage.
- `get_usage_metadata_callback` additionne les jetons consommés ; `astream_events` diffuse tous les événements.
- Testez séparément prompts, analyseurs, outils et logique de chaîne, avec des **doubles de test** : rapides, gratuits, reproductibles.
- La qualité d'un vrai modèle se mesure par une **évaluation** sur un jeu de questions, pas par des tests unitaires.

## Exercices

### Exercice 1 — Compter les appels

Écrivez un gestionnaire `CompteurAppels` qui compte les appels au modèle (`on_chat_model_start`) et les fins de chaîne (`on_chain_end`). Utilisez-le sur une chaîne `prompt | modèle | StrOutputParser()` appelée deux fois avec `batch`.

```solution-python
from langchain_core.callbacks import BaseCallbackHandler
from langchain_core.language_models.fake_chat_models import FakeListChatModel
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate

class CompteurAppels(BaseCallbackHandler):
    def __init__(self):
        self.modele = 0
        self.chaines = 0
    def on_chat_model_start(self, serialized, messages, **kwargs):
        self.modele += 1
    def on_chain_end(self, outputs, **kwargs):
        self.chaines += 1

compteur = CompteurAppels()
chaine = ChatPromptTemplate.from_template("{q}") | FakeListChatModel(responses=["ok"]) | StrOutputParser()
chaine.batch([{"q": "a"}, {"q": "b"}], config={"callbacks": [compteur]})
print("appels au modèle :", compteur.modele, "| fins de chaîne ou d'étape :", compteur.chaines)
```

```text
appels au modèle : 2 | fins de chaîne ou d'étape : 6
```

Chaque exécution déclenche trois `on_chain_end` : la séquence elle-même, le prompt et l'analyseur. Le modèle a ses propres événements (`on_llm_end`), d'où 6 fins pour 2 exécutions.

### Exercice 2 — Tester un outil

Écrivez deux tests `unittest` pour l'outil `prix_ttc(prix_ht, taux=0.2)` : un calcul normal et le refus d'un prix négatif (l'outil lève `ValueError`). Affichez le résumé sans durée.

```solution-python
import io
import unittest

from langchain_core.tools import tool

@tool
def prix_ttc(prix_ht: float, taux: float = 0.2) -> float:
    '''Calcule un prix TTC à partir du prix HT.'''
    if prix_ht < 0:
        raise ValueError("prix négatif")
    return round(prix_ht * (1 + taux), 2)

class TestsPrix(unittest.TestCase):
    def test_calcul(self):
        self.assertEqual(prix_ttc.invoke({"prix_ht": 50}), 60.0)
    def test_prix_negatif(self):
        with self.assertRaises(ValueError):
            prix_ttc.invoke({"prix_ht": -1})

resultat = unittest.TextTestRunner(stream=io.StringIO(), verbosity=0).run(
    unittest.defaultTestLoader.loadTestsFromTestCase(TestsPrix))
print(f"{resultat.testsRun} tests, {len(resultat.failures)} échec(s), {len(resultat.errors)} erreur(s)")
```

```text
2 tests, 0 échec(s), 0 erreur(s)
```

### Exercice 3 — Test unitaire ou évaluation ?

Classez : (a) « le prompt contient bien les trois passages retrouvés » ; (b) « les réponses du modèle sont fidèles aux documents dans 95 % des cas » ; (c) « une question vide ne déclenche aucun appel au modèle ».

```solution-text
(a) Test unitaire : on vérifie le prompt construit, avec un perroquet ou un callback, sans vrai modèle.
(b) Évaluation : cela dépend du vrai modèle, se mesure sur un jeu de questions annoté (souvent avec relecture
    humaine ou un modèle juge), et le résultat est une statistique, pas un succès ou un échec certain.
(c) Test unitaire : logique déterministe, vérifiable avec un double de test dont on contrôle les appels.
```
"""

M5_L2 = r"""
## Du script à un service

Jusqu'ici, vos chaînes tournaient dans un script. Pour qu'une interface web ou une autre application les utilise, on les expose derrière une **API HTTP** : une route reçoit une requête JSON, appelle la chaîne et renvoie le résultat. Les points à soigner sont toujours les mêmes :

1. **valider** l'entrée (taille, champs obligatoires) avant tout appel payant ;
2. appeler la chaîne en **asynchrone** (`ainvoke`, `astream`) pour ne pas bloquer le serveur ;
3. **diffuser** la réponse pour les longues générations ;
4. transformer les erreurs en **réponses HTTP propres** (pas de trace Python renvoyée au client) ;
5. lire la **configuration** (clés, nom du modèle) dans l'environnement ;
6. **observer** : journaux, traces, jetons consommés.

## Une API testée avec Starlette

**FastAPI** est le choix le plus répandu pour exposer une chaîne en Python ; il n'est pas installé dans ce bac à sable. Nous utilisons donc **Starlette**, le micro-cadriciel web asynchrone sur lequel FastAPI est construit, avec son client de test intégré (`TestClient`), qui appelle l'application **sans réseau**. La chaîne utilise un modèle factice ; en production, seule la fonction `creer_modele` changerait.

```python
import os

from pydantic import BaseModel, Field, ValidationError
from starlette.applications import Starlette
from starlette.requests import Request
from starlette.responses import JSONResponse, StreamingResponse
from starlette.routing import Route
from starlette.testclient import TestClient
from langchain_core.language_models.fake_chat_models import GenericFakeChatModel
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate

class Question(BaseModel):
    question: str = Field(min_length=1, max_length=500)

def creer_modele():
    '''En production : un vrai modèle configuré par variables d'environnement.'''
    nom = os.environ.get("MODELE_NOM", "factice")
    return GenericFakeChatModel(messages=iter([f"Réponse préparée n° {i} ({nom})" for i in range(1, 100)]))

prompt = ChatPromptTemplate.from_messages([("system", "Vous êtes l'assistant de Facturo."), ("human", "{question}")])
chaine = prompt | creer_modele() | StrOutputParser()

async def lire_question(request: Request) -> Question:
    return Question.model_validate(await request.json())

async def poser(request: Request):
    try:
        q = await lire_question(request)
    except ValidationError:
        return JSONResponse({"erreur": "La question doit contenir entre 1 et 500 caractères."}, status_code=422)
    try:
        reponse = await chaine.ainvoke({"question": q.question})
    except Exception:
        return JSONResponse({"erreur": "Service momentanément indisponible."}, status_code=503)
    return JSONResponse({"reponse": reponse})

async def poser_en_flux(request: Request):
    q = await lire_question(request)
    async def morceaux():
        async for morceau in chaine.astream({"question": q.question}):
            yield morceau
    return StreamingResponse(morceaux(), media_type="text/plain; charset=utf-8")

async def sante(request: Request):
    return JSONResponse({"statut": "ok"})

application = Starlette(routes=[
    Route("/questions", poser, methods=["POST"]),
    Route("/questions/flux", poser_en_flux, methods=["POST"]),
    Route("/sante", sante, methods=["GET"]),
])

with TestClient(application) as client:
    print(client.get("/sante").json())
    r = client.post("/questions", json={"question": "Comment exporter ?"})
    print(r.status_code, r.json())
    r = client.post("/questions", json={"question": ""})
    print(r.status_code, r.json())
    with client.stream("POST", "/questions/flux", json={"question": "Et en PDF ?"}) as r:
        print(r.status_code, "".join(r.iter_text()))
```

```text
{'statut': 'ok'}
200 {'reponse': 'Réponse préparée n° 1 (factice)'}
422 {'erreur': 'La question doit contenir entre 1 et 500 caractères.'}
200 Réponse préparée n° 2 (factice)
```

La question vide est refusée **avant** tout appel au modèle : la validation protège à la fois votre budget et votre service. La route de santé (`/sante`) permet à l'hébergeur de vérifier que le service répond.

## La même API avec FastAPI

Avec FastAPI, la validation par Pydantic est intégrée : il suffit d'annoter le paramètre. Bloc **non exécuté** (FastAPI non installé ici) ; la structure est la même :

```python
# NON EXÉCUTÉ ICI : nécessite fastapi et uvicorn.
from fastapi import FastAPI, HTTPException
from fastapi.responses import StreamingResponse
from pydantic import BaseModel, Field

app = FastAPI()

class Question(BaseModel):
    question: str = Field(min_length=1, max_length=500)

@app.post("/questions")
async def poser(q: Question):                       # requête invalide -> 422 automatiquement
    try:
        return {"reponse": await chaine.ainvoke({"question": q.question})}
    except Exception:
        raise HTTPException(status_code=503, detail="Service momentanément indisponible.")

@app.post("/questions/flux")
async def poser_en_flux(q: Question):
    return StreamingResponse(chaine.astream({"question": q.question}), media_type="text/plain")
```

```bash
uvicorn api:app --host 0.0.0.0 --port 8000     # lance le serveur (fichier api.py, objet app)
```

> Vous trouverez dans d'anciens tutoriels **LangServe**, une bibliothèque qui exposait automatiquement une chaîne. Une API écrite avec FastAPI ou Starlette, comme ci-dessus, reste la solution la plus simple à comprendre et à maîtriser.

## La configuration par l'environnement

Le code ne doit contenir ni clé ni réglage propre à un environnement (développement, test, production). Tout passe par des **variables d'environnement**, définies sur le poste (fichier `.env` **non commité**) ou dans l'interface de l'hébergeur :

```bash
# .env (jamais dans Git : ajoutez-le au .gitignore)
OPENAI_API_KEY="..."            # clé du fournisseur, lue par le paquet d'intégration
MODELE_NOM="nom-du-modele"      # nom du modèle, changeable sans redéployer le code
MODELE_TIMEOUT="20"
LANGSMITH_TRACING="true"         # traçage hébergé LangSmith (facultatif)
LANGSMITH_API_KEY="..."
LANGSMITH_PROJECT="facturo-assistant"
```

Une petite fonction lit et **valide** cette configuration au démarrage : mieux vaut un service qui refuse de démarrer qu'un service qui échoue à la première requête.

```python
import os

def lire_configuration(env=os.environ):
    erreurs = [nom for nom in ("MODELE_NOM",) if not env.get(nom)]
    if erreurs:
        raise RuntimeError(f"Variables manquantes : {', '.join(erreurs)}")
    return {"modele": env["MODELE_NOM"], "timeout": float(env.get("MODELE_TIMEOUT", "20"))}

print(lire_configuration({"MODELE_NOM": "modele-test"}))
try:
    lire_configuration({})
except RuntimeError as erreur:
    print(erreur)
```

```text
{'modele': 'modele-test', 'timeout': 20.0}
Variables manquantes : MODELE_NOM
```

## Maîtriser les coûts

Chaque appel à un vrai modèle est facturé selon le nombre de jetons en entrée et en sortie. Les leviers principaux :

| Levier | Mise en œuvre |
|---|---|
| mesurer | `usage_metadata`, `get_usage_metadata_callback`, journaux par requête |
| envoyer moins | troncature de l'historique, moins de passages RAG, prompts concis |
| ne pas appeler pour rien | validation, seuil de pertinence, réponses toutes faites aux questions fréquentes |
| choisir le bon modèle | un petit modèle pour classer, un grand pour rédiger |
| limiter | taille maximale des questions, `max_tokens`, quotas par utilisateur |
| mettre en cache | réponses identiques à des requêtes identiques |

LangChain fournit un **cache** de réponses : avec `InMemoryCache`, un second appel **identique** est servi sans solliciter le modèle. Le double de test le montre : sa deuxième réponse préparée n'est consommée que par une requête différente.

```python
from langchain_core.caches import InMemoryCache
from langchain_core.language_models.fake_chat_models import GenericFakeChatModel

modele = GenericFakeChatModel(messages=iter(["réponse A", "réponse B"]), cache=InMemoryCache())
print(modele.invoke("Horaires du support ?").content)
print(modele.invoke("Horaires du support ?").content)   # servi par le cache
print(modele.invoke("Formats d'export ?").content)      # nouvel appel au modèle
```

```text
réponse A
réponse A
réponse B
```

Un cache exact ne sert que pour des requêtes **strictement identiques** (même prompt, mêmes paramètres). Ne mettez jamais en cache des réponses qui dépendent de données personnelles ou de droits d'accès sans inclure l'utilisateur dans la clé.

## Observer en production

Un service LLM s'observe sur trois plans :

- **les journaux** : pour chaque requête, un identifiant, la durée, le modèle, les jetons, le statut, sans écrire en clair les données sensibles des utilisateurs ;
- **les traces** : l'arbre des étapes (prompt, documents, outils, modèle), comme le traceur local de la leçon précédente. Le service hébergé **LangSmith** les collecte automatiquement quand les variables `LANGSMITH_TRACING` et `LANGSMITH_API_KEY` sont définies ; d'autres outils, dont certains open source, existent aussi ;
- **les indicateurs** : taux d'erreur, latence, coût par jour, taux de refus, retours des utilisateurs (pouce levé ou baissé).

> Envoyer des traces à un service tiers, c'est lui transmettre les prompts et les réponses, donc potentiellement des données personnelles. Vérifiez que c'est conforme à votre politique de confidentialité et au RGPD, ou masquez ces données avant l'envoi.

## Héberger

Une API Python s'héberge comme n'importe quel service web : une plateforme qui exécute `uvicorn` (ou un conteneur Docker), des variables d'environnement définies dans son interface, une route de santé, et des journaux consultables. Quelques règles :

- plusieurs instances du service ne partagent pas la mémoire : `InMemorySaver`, `InMemoryCache` et `InMemoryVectorStore` sont à remplacer par des stockages partagés (base de données, cache dédié, base vectorielle) ;
- l'index vectoriel se **construit hors ligne** (script d'ingestion), pas au démarrage de chaque instance ;
- fixez les versions des paquets (fichier de dépendances verrouillé) : l'API de LangChain évoluant vite, une mise à jour non maîtrisée peut casser le service.

## À retenir

- Exposer une chaîne : valider l'entrée, appeler en asynchrone, diffuser, convertir les erreurs en réponses HTTP propres.
- `TestClient` (Starlette, FastAPI) teste l'API sans réseau ; une route de santé aide l'hébergeur.
- Clés et réglages passent par des **variables d'environnement**, validées au démarrage ; le fichier `.env` n'est jamais commité.
- Les coûts se maîtrisent en mesurant (`usage_metadata`), en envoyant moins, en évitant les appels inutiles et en mettant en cache.
- Observer : journaux, traces (LangSmith ou autre) et indicateurs ; remplacer les stockages en mémoire par des stockages partagés en production.

## Exercices

### Exercice 1 — Une route de classement

Ajoutez à une application Starlette une route `POST /classer` qui reçoit `{"message": ...}`, valide qu'il contient entre 1 et 1 000 caractères, et renvoie `{"categorie": ...}` produite par une chaîne dont le modèle est un `FakeListChatModel` répondant « facturation ». Testez un message valide et un message vide.

```solution-python
from pydantic import BaseModel, Field, ValidationError
from starlette.applications import Starlette
from starlette.responses import JSONResponse
from starlette.routing import Route
from starlette.testclient import TestClient
from langchain_core.language_models.fake_chat_models import FakeListChatModel
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate

class Message(BaseModel):
    message: str = Field(min_length=1, max_length=1000)

chaine = (ChatPromptTemplate.from_template("Catégorie de : {message}")
          | FakeListChatModel(responses=["facturation"]) | StrOutputParser())

async def classer(request):
    try:
        m = Message.model_validate(await request.json())
    except ValidationError:
        return JSONResponse({"erreur": "message invalide"}, status_code=422)
    return JSONResponse({"categorie": await chaine.ainvoke({"message": m.message})})

with TestClient(Starlette(routes=[Route("/classer", classer, methods=["POST"])])) as client:
    for corps in ({"message": "Double prélèvement"}, {"message": ""}):
        r = client.post("/classer", json=corps)
        print(r.status_code, r.json())
```

```text
200 {'categorie': 'facturation'}
422 {'erreur': 'message invalide'}
```

### Exercice 2 — Un coût par requête

Écrivez une fonction `cout(usage, prix_entree, prix_sortie)` qui calcule le coût d'un appel à partir de son `usage_metadata` et de prix **par million de jetons** passés en paramètres (fictifs ici). Testez avec 1 200 jetons en entrée, 300 en sortie et des prix de 2 et 8.

```solution-python
def cout(usage, prix_entree, prix_sortie):
    '''Prix exprimés par million de jetons ; à mettre à jour selon le tarif en vigueur du fournisseur.'''
    return usage["input_tokens"] / 1_000_000 * prix_entree + usage["output_tokens"] / 1_000_000 * prix_sortie

usage = {"input_tokens": 1200, "output_tokens": 300, "total_tokens": 1500}
print(f"{cout(usage, prix_entree=2, prix_sortie=8):.4f}")
```

```text
0.0048
```

### Exercice 3 — Revue de déploiement

Un collègue déploie l'assistant sur trois instances, avec `InMemorySaver` pour les conversations, l'index reconstruit au démarrage, la clé d'API dans le code et `LANGSMITH_TRACING=true` sans autre réflexion. Listez les problèmes.

```solution-text
- InMemorySaver : chaque instance a sa propre mémoire ; selon l'instance qui reçoit la requête, la conversation
  est retrouvée ou non, et tout est perdu au redémarrage. Il faut un checkpointer partagé (base de données).
- Index reconstruit au démarrage : démarrages lents, coûts de plongement répétés, risques d'incohérence entre
  instances. Construire l'index hors ligne dans une base vectorielle partagée.
- Clé dans le code : fuite dans Git. La révoquer, la placer dans les variables d'environnement de l'hébergeur.
- Traçage hébergé activé sans réflexion : les prompts et réponses (données personnelles) partent chez un tiers.
  Vérifier la conformité (RGPD, contrat), masquer les données sensibles ou échantillonner.
```
"""

M5_L3 = r"""
## Le cahier des charges

Pixelune veut un **assistant documentaire** pour les utilisateurs de Facturo. Il doit :

1. répondre aux questions d'usage à partir de la **documentation**, en citant la section utilisée (**RAG**) ;
2. donner le statut d'une facture à partir de son numéro, grâce à un **outil** ;
3. se souvenir de la conversation de chaque utilisateur (**historique** par `thread_id`), sans mélanger les utilisateurs ;
4. refuser poliment les questions hors sujet, **sans inventer** ;
5. être couvert par des **tests automatisés**.

## L'architecture

| Brique | Rôle | Leçon |
|---|---|---|
| `MarkdownHeaderTextSplitter` + `InMemoryVectorStore` | index de la documentation, une section par passage | 3.2 |
| outil `rechercher_documentation` | recherche avec seuil de pertinence ; renvoie `AUCUN_DOCUMENT` sinon | 3.3, 4.1 |
| outil `statut_facture` | consulte les factures | 4.1 |
| nœud `agent` | tronque l'historique puis appelle le modèle doté des outils | 4.1, 4.2 |
| `ToolNode` + `tools_condition` | exécute les outils demandés puis revient à l'agent | 4.1 |
| `InMemorySaver` | conserve l'historique de chaque `thread_id` | 4.2 |
| `unittest` | vérifie chaque exigence du cahier des charges | 5.1 |

La recherche documentaire est exposée comme un **outil** : c'est le modèle qui décide s'il doit chercher dans la documentation ou consulter une facture. C'est l'architecture d'un « RAG agentique ».

## Le modèle : un double de test à règles

Sans réseau, il nous faut un modèle qui **sache utiliser des outils**. Nous écrivons `ModeleRegles`, un double de test qui hérite de `BaseChatModel` et applique des règles fixes :

- si le dernier message est un résultat d'outil, il rédige la réponse à partir de ce résultat (en citant la source, ou en refusant si l'outil a renvoyé `AUCUN_DOCUMENT`) ;
- si l'utilisateur demande « rappelez-moi » sa facture, il cherche un numéro dans **l'historique** reçu ;
- si la question contient un numéro de facture, il demande l'outil `statut_facture` ;
- sinon, il demande l'outil `rechercher_documentation`.

Ce n'est **pas** un LLM : il applique des règles. Mais il respecte l'interface d'un modèle de chat doté d'outils (`bind_tools`, `tool_calls`), ce qui permet d'exécuter et de tester toute l'application. En production, on passerait un vrai modèle à `creer_assistant` **sans toucher au reste**.

## Le programme complet

Le programme est d'un seul tenant pour pouvoir être exécuté tel quel. Les numéros en commentaire correspondent aux sections de la leçon : (1) index, (2) outils, (3) modèle, (4) graphe, (5) démonstration, (6) tests.

```python
import io
import re
import unittest

from sklearn.feature_extraction.text import HashingVectorizer
from langchain_core.documents import Document
from langchain_core.embeddings import Embeddings
from langchain_core.language_models.chat_models import BaseChatModel
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage, ToolMessage, trim_messages
from langchain_core.outputs import ChatGeneration, ChatResult
from langchain_core.tools import tool
from langchain_core.utils.function_calling import convert_to_openai_tool
from langchain_core.vectorstores import InMemoryVectorStore
from langchain_text_splitters import MarkdownHeaderTextSplitter
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph import START, MessagesState, StateGraph
from langgraph.prebuilt import ToolNode, tools_condition

# (1) Documentation et index ------------------------------------------------------------------
DOCUMENTATION = '''# Guide Facturo
## Exporter des factures
Ouvrez le menu Factures, choisissez une période puis cliquez sur Exporter. Les formats CSV et PDF sont disponibles.
## Télécharger une facture
Chaque facture se télécharge en PDF depuis sa fiche, avec le bouton Télécharger.
## Mot de passe oublié
Sur la page de connexion, cliquez sur Mot de passe oublié : un lien valable 30 minutes vous est envoyé par e-mail.
## Résilier l'abonnement
La résiliation se fait dans Paramètres > Abonnement. Elle prend effet à la fin du mois en cours.
## Horaires du support
Le support répond du lundi au vendredi, de 9 h à 18 h, par chat et par e-mail.
'''

class PlongementsLexicaux(Embeddings):
    '''Double de test : n-grammes de caractères hachés (lexical, déterministe).'''
    def __init__(self):
        self.v = HashingVectorizer(analyzer="char_wb", ngram_range=(3, 4), n_features=2048,
                                   alternate_sign=False, strip_accents="unicode")
    def embed_documents(self, textes):
        return self.v.transform(textes).toarray().tolist()
    def embed_query(self, texte):
        return self.embed_documents([texte])[0]

def construire_index(markdown):
    sections = MarkdownHeaderTextSplitter([("#", "guide"), ("##", "section")]).split_text(markdown)
    docs = [Document(s.page_content, metadata={"source": s.metadata["section"]}) for s in sections]
    base = InMemoryVectorStore(PlongementsLexicaux())
    # Le titre de section est ajouté au texte indexé : il aide la recherche.
    base.add_texts([f"{d.metadata['source']}. {d.page_content}" for d in docs],
                   metadatas=[{**d.metadata, "texte": d.page_content} for d in docs],
                   ids=[d.metadata["source"] for d in docs])
    return base

BASE = construire_index(DOCUMENTATION)
SEUIL = 0.25          # réglé pour ce double de plongement ; à régler sur des questions annotées

# (2) Outils ----------------------------------------------------------------------------------
FACTURES = {"F-118": "payée le 3 novembre", "F-119": "en attente de paiement"}

@tool
def rechercher_documentation(question: str) -> str:
    '''Cherche dans la documentation de Facturo les passages utiles pour répondre à une question d'usage.'''
    resultats = BASE.similarity_search_with_score(question, k=2)
    passages = [f"[{d.metadata['source']}] {d.metadata['texte']}" for d, score in resultats if score >= SEUIL]
    return "\n".join(passages) if passages else "AUCUN_DOCUMENT"

@tool
def statut_facture(numero: str) -> str:
    '''Renvoie le statut d'une facture Facturo à partir de son numéro (format F-123).'''
    statut = FACTURES.get(numero.strip().upper())
    return f"Facture {numero} : {statut}." if statut else f"Facture {numero} introuvable."

OUTILS = [rechercher_documentation, statut_facture]

# (3) Double de test à règles : imite un modèle doté d'outils. Ce n'est PAS un LLM. -------------
class ModeleRegles(BaseChatModel):
    @property
    def _llm_type(self):
        return "modele-regles"

    def bind_tools(self, tools, *, tool_choice=None, **kwargs):
        return self.bind(tools=[convert_to_openai_tool(t) for t in tools], **kwargs)

    def _generate(self, messages, stop=None, run_manager=None, **kwargs):
        dernier = messages[-1]
        if isinstance(dernier, ToolMessage):
            reponse = AIMessage(self._rediger(dernier))
        elif "rappelez-moi" in dernier.content.lower():
            numeros = [n for m in messages[:-1] if isinstance(m, HumanMessage)
                       for n in re.findall(r"F-\d+", m.content)]
            reponse = AIMessage(f"Vous m'avez parlé de la facture {numeros[-1]}." if numeros
                                else "Vous ne m'avez cité aucune facture.")
        else:
            numero = re.search(r"F-\d+", dernier.content)
            nom, args = (("statut_facture", {"numero": numero.group(0)}) if numero
                         else ("rechercher_documentation", {"question": dernier.content}))
            reponse = AIMessage("", tool_calls=[{"name": nom, "args": args, "id": f"appel_{len(messages)}"}])
        return ChatResult(generations=[ChatGeneration(message=reponse)])

    @staticmethod
    def _rediger(resultat):
        if resultat.name == "statut_facture":
            return resultat.content
        if resultat.content == "AUCUN_DOCUMENT":
            return "Je ne trouve pas cette information dans la documentation de Facturo."
        source, texte = resultat.content.splitlines()[0][1:].split("] ", 1)
        return f"{texte} [{source}]"

# (4) Graphe : agent + outils + mémoire -----------------------------------------------------------
CONSIGNE = SystemMessage("Vous êtes l'assistant de Facturo. Utilisez les outils, citez vos sources, "
                         "et dites-le si la documentation ne contient pas la réponse.")

def creer_assistant(modele=None):
    modele_outils = (modele or ModeleRegles()).bind_tools(OUTILS)

    def agent(etat: MessagesState):
        recents = trim_messages(etat["messages"], max_tokens=12, token_counter=len,
                                strategy="last", start_on="human")
        return {"messages": [modele_outils.invoke([CONSIGNE] + recents)]}

    graphe = StateGraph(MessagesState)
    graphe.add_node("agent", agent)
    graphe.add_node("tools", ToolNode(OUTILS))
    graphe.add_edge(START, "agent")
    graphe.add_conditional_edges("agent", tools_condition)
    graphe.add_edge("tools", "agent")
    return graphe.compile(checkpointer=InMemorySaver())

def demander(assistant, thread_id, question):
    etat = assistant.invoke({"messages": [HumanMessage(question)]}, {"configurable": {"thread_id": thread_id}})
    return etat["messages"][-1].content

# (5) Démonstration -----------------------------------------------------------------------------
assistant = creer_assistant()
for question in ["Comment exporter mes factures ?", "La facture F-118 est-elle payée ?",
                 "Comment résilier mon abonnement ?", "Rappelez-moi le numéro de ma facture.",
                 "Quelle est la capitale du Pérou ?"]:
    print(f"> {question}\n  {demander(assistant, 'nadia-1', question)}")
etat = assistant.get_state({"configurable": {"thread_id": "nadia-1"}})
print(len(etat.values["messages"]), "messages enregistrés pour nadia-1")
print("karim-7 :", demander(assistant, "karim-7", "Rappelez-moi le numéro de ma facture."))

# (6) Tests -----------------------------------------------------------------------------------
class TestsAssistant(unittest.TestCase):
    def setUp(self):
        self.assistant = creer_assistant()

    def test_recherche_trouve_la_bonne_section(self):
        self.assertTrue(rechercher_documentation.invoke({"question": "mot de passe oublié"})
                        .startswith("[Mot de passe oublié]"))

    def test_recherche_hors_sujet(self):
        self.assertEqual(rechercher_documentation.invoke({"question": "météo de demain"}), "AUCUN_DOCUMENT")

    def test_outil_facture_inconnue(self):
        self.assertEqual(statut_facture.invoke({"numero": "F-999"}), "Facture F-999 introuvable.")

    def test_reponse_cite_sa_source(self):
        reponse = demander(self.assistant, "t1", "Quels sont les horaires du support ?")
        self.assertTrue(reponse.endswith("[Horaires du support]"))

    def test_refus_sans_invention(self):
        reponse = demander(self.assistant, "t1", "Qui a gagné le match hier ?")
        self.assertIn("ne trouve pas", reponse)

    def test_historique_par_conversation(self):
        demander(self.assistant, "a", "La facture F-119 est-elle payée ?")
        self.assertIn("F-119", demander(self.assistant, "a", "Rappelez-moi le numéro de ma facture."))
        self.assertIn("aucune facture", demander(self.assistant, "b", "Rappelez-moi le numéro de ma facture."))

    def test_outil_appele_puis_reponse(self):
        demander(self.assistant, "c", "La facture F-118 est-elle payée ?")
        messages = self.assistant.get_state({"configurable": {"thread_id": "c"}}).values["messages"]
        self.assertEqual([m.type for m in messages], ["human", "ai", "tool", "ai"])
        self.assertEqual(messages[1].tool_calls[0]["name"], "statut_facture")

resultat = unittest.TextTestRunner(stream=io.StringIO(), verbosity=0).run(
    unittest.defaultTestLoader.loadTestsFromTestCase(TestsAssistant))
print(f"\nTests : {resultat.testsRun} exécutés, {len(resultat.failures)} échec(s), {len(resultat.errors)} erreur(s)")
```

```text
> Comment exporter mes factures ?
  Ouvrez le menu Factures, choisissez une période puis cliquez sur Exporter. Les formats CSV et PDF sont disponibles. [Exporter des factures]
> La facture F-118 est-elle payée ?
  Facture F-118 : payée le 3 novembre.
> Comment résilier mon abonnement ?
  La résiliation se fait dans Paramètres > Abonnement. Elle prend effet à la fin du mois en cours. [Résilier l'abonnement]
> Rappelez-moi le numéro de ma facture.
  Vous m'avez parlé de la facture F-118.
> Quelle est la capitale du Pérou ?
  Je ne trouve pas cette information dans la documentation de Facturo.
18 messages enregistrés pour nadia-1
karim-7 : Vous ne m'avez cité aucune facture.

Tests : 7 exécutés, 0 échec(s), 0 erreur(s)
```

## Lecture des résultats

**(1) Index.** `MarkdownHeaderTextSplitter` produit une section par titre `##`. Le texte indexé commence par le titre de la section, ce qui améliore la recherche ; le texte d'origine est gardé dans les métadonnées (`texte`) pour la réponse, et le titre sert de **source citée**. Les identifiants sont les titres : stables, ils permettent de remplacer une section modifiée.

**(2) Outils.** `rechercher_documentation` applique le **seuil** de la leçon 3.3 et renvoie un marqueur explicite, `AUCUN_DOCUMENT`, plutôt qu'une chaîne vide : le modèle sait ainsi qu'il doit refuser. `statut_facture` gère la facture inconnue sans lever d'exception.

**(4) Graphe.** Le nœud `agent` **tronque** l'historique à 12 messages avant chaque appel, en commençant par un message humain pour ne jamais séparer un appel d'outil de son résultat. Le checkpointer, lui, conserve tout : la conversation `nadia-1` compte 18 messages (5 questions, 4 appels d'outils avec leurs résultats, 5 réponses), alors que le modèle n'en reçoit qu'une partie.

**(5) Démonstration.** Les cinq questions couvrent les exigences : réponse citée, outil de facture, mémoire (« Rappelez-moi… » retrouve F-118 dans l'historique), refus hors sujet. Les réponses sont extraites mot pour mot de la documentation : un vrai modèle reformulerait. La conversation `karim-7` ne voit pas celle de Nadia.

**(6) Tests.** Sept tests vérifient chaque exigence, y compris la séquence `human → ai (appel d'outil) → tool → ai`. Sans réseau ni coût, ils peuvent tourner à chaque modification du code.

## Passer en production

| Pour le mini-projet | En production |
|---|---|
| `ModeleRegles` | un vrai modèle par son paquet d'intégration, clé en variable d'environnement, `timeout`, `with_retry`, `with_fallbacks` |
| `PlongementsLexicaux` | un vrai modèle de plongement ; seuil réglé sur un jeu de questions annoté |
| `InMemoryVectorStore` | une base vectorielle persistante, alimentée par un script d'ingestion |
| `InMemorySaver` | un checkpointer adossé à une base de données, `thread_id` lié à l'utilisateur authentifié |
| la fonction `demander` | une route `POST /questions` (leçon 5.2) avec validation et diffusion |
| tests unitaires | les mêmes, plus une **évaluation** de la qualité sur des questions réelles (formation RAG) |

## Pour aller plus loin

1. Ajoutez un outil `telecharger_facture(numero)` qui renvoie un lien, et la règle correspondante dans `ModeleRegles` ; écrivez son test.
2. Exposez `demander` derrière une API Starlette, avec un `thread_id` dérivé de l'utilisateur, et testez-la avec `TestClient`.

## À retenir

- Un assistant complet combine RAG (exposé comme outil), outils métier, boucle d'agent LangGraph et historique par `thread_id`.
- Le modèle est **injecté** : un double de test pour développer et tester, un vrai modèle en production, sans changer le reste.
- Des marqueurs explicites (`AUCUN_DOCUMENT`) et un seuil de pertinence permettent de refuser sans inventer.
- La troncature limite ce que reçoit le modèle ; le checkpointer conserve toute la conversation.
- Les tests automatisés vérifient chaque exigence ; la qualité d'un vrai modèle se mesure en plus par une évaluation.
"""

QUIZ_M3 = [
    ("single", "Quelle est la principale limite de JsonOutputParser ?", None,
     ["Il ne sait pas lire le JSON entouré de balises Markdown", "Il ne vérifie ni les clés attendues ni les types des valeurs",
      "Il ne fonctionne qu'avec les modèles OpenAI", "Il renvoie toujours une chaîne"], [1],
     "JsonOutputParser vérifie seulement que le texte est du JSON valide (il tolère même les balises Markdown) ; un champ manquant ou un mauvais type passe sans erreur. Pour valider le contenu, on utilise un schéma Pydantic."),
    ("multiple", "Que fournit PydanticOutputParser ?", None,
     ["Des instructions de format à insérer dans le prompt", "Une validation complète de la sortie selon le schéma",
      "Une OutputParserException quand la sortie ne respecte pas le schéma", "Une correction automatique des valeurs hors limites"], [0, 1, 2],
     "get_format_instructions() fournit les instructions et le schéma ; l'analyse valide chaque champ et lève une OutputParserException en cas d'écart. Il ne corrige rien : c'est à l'application de relancer ou de se replier."),
    ("single", "Sur quel mécanisme repose l'implémentation de base de with_structured_output dans langchain-core ?", None,
     ["Une expression régulière sur la réponse", "L'appel d'outil : le schéma est déclaré comme un outil que le modèle doit appeler",
      "Un second modèle qui corrige le premier", "La température fixée à 0"], [1],
     "L'implémentation de base appelle bind_tools avec le schéma, demande au modèle d'appeler cet outil, puis convertit les arguments en objet Pydantic. Certains paquets d'intégration proposent aussi d'autres méthodes, comme un schéma JSON natif."),
    ("single", "Que renvoie with_structured_output(Schema, include_raw=True) quand la sortie est invalide ?", None,
     ["Il lève une OutputParserException", "Un dictionnaire avec raw, parsed (None) et parsing_error",
      "Une chaîne vide", "L'objet Schema avec des valeurs par défaut"], [1],
     "Avec include_raw=True, l'erreur n'est pas levée : on obtient le message brut, parsed à None et l'exception dans parsing_error, ce qui permet de journaliser et de décider quoi faire."),
    ("true_false", "split_documents conserve les métadonnées des documents d'origine dans chaque morceau.", None,
     ["Vrai", "Faux"], [0],
     "split_documents recopie les métadonnées (source, droits…) dans chaque morceau, et add_start_index=True y ajoute la position du morceau dans le texte d'origine."),
    ("single", "Pourquoi DeterministicFakeEmbedding ne convient-il pas pour montrer une recherche pertinente ?", None,
     ["Il est trop lent", "Il produit des vecteurs différents à chaque appel pour un même texte",
      "Ses vecteurs sont reproductibles mais sans lien avec le sens du texte", "Il nécessite une clé d'API"], [2],
     "Le vecteur est tiré au hasard à partir d'une empreinte du texte : même texte, même vecteur, mais deux textes proches donnent des vecteurs sans rapport. Il sert aux tests de mécanique, pas aux démonstrations de pertinence."),
    ("multiple", "Que permet InMemoryVectorStore ?", None,
     ["Ajouter des documents avec des identifiants explicites", "Rechercher les passages les plus proches avec leur score",
      "Filtrer les documents avec une fonction sur les métadonnées", "Partager l'index entre plusieurs serveurs"], [0, 1, 2],
     "On peut ajouter des documents avec ids, chercher avec similarity_search_with_score et filtrer avec filter. Tout reste en mémoire dans un seul processus : en production, on le remplace par une base persistante."),
    ("single", "Dans {\"contexte\": retriever | formater, \"question\": RunnablePassthrough()} | prompt, que reçoit retriever ?", None,
     ["Le prompt formaté", "La question d'origine, comme RunnablePassthrough",
      "Les documents déjà formatés", "Rien : il est appelé sans argument"], [1],
     "Les deux branches du parallèle reçoivent la même entrée, la question. Le retriever renvoie des documents, que formater transforme en texte ; RunnablePassthrough fait suivre la question telle quelle."),
    ("single", "Pourquoi router vers une réponse de refus quand aucun passage ne dépasse le seuil ?", None,
     ["Pour accélérer le retriever", "Pour éviter un appel payant au modèle et le risque qu'il invente une réponse",
      "Parce que le prompt ne peut pas être vide", "Pour augmenter le nombre de sources"], [1],
     "Sans passage pertinent, le modèle n'a rien sur quoi s'appuyer : il risque d'inventer, et l'appel coûte pour rien. Le routage renvoie un refus poli sans appeler le modèle."),
    ("multiple", "Où doit-on appliquer le filtrage des droits d'accès dans un RAG ?", None,
     ["Dans la recherche, avant que les passages n'atteignent le modèle", "Dans le prompt, en demandant au modèle d'ignorer les documents interdits",
      "À partir de l'identité de l'utilisateur vérifiée côté serveur", "À partir du nom que l'utilisateur indique dans sa question"], [0, 2],
     "Le filtre doit être appliqué dans la recherche et calculé à partir de l'identité authentifiée. Une consigne dans le prompt ne garantit rien, et l'identité déclarée dans le texte peut être fausse."),
]

QUIZ_M4 = [
    ("single", "D'où @tool tire-t-il la description de l'outil envoyée au modèle ?", None,
     ["Du nom du fichier", "De la docstring de la fonction", "Du type de retour", "D'un commentaire au-dessus de la fonction"], [1],
     "Le nom vient du nom de la fonction, le schéma des arguments des annotations de type, et la description de la docstring. Cette description est ce que lit le modèle pour décider d'utiliser l'outil."),
    ("multiple", "Que contient chaque élément de AIMessage.tool_calls ?", None,
     ["Le nom de l'outil (name)", "Les arguments sous forme de dictionnaire (args)",
      "Un identifiant (id) qui relie la demande à son résultat", "Le résultat de l'outil déjà exécuté"], [0, 1, 2],
     "Un appel d'outil contient name, args et id. L'outil n'est pas exécuté par le modèle : c'est l'application qui l'exécute et renvoie un ToolMessage portant le même tool_call_id."),
    ("single", "Que renvoie outil.invoke(appel) quand appel est un élément complet de tool_calls ?", None,
     ["La valeur brute de la fonction", "Un AIMessage", "Un ToolMessage avec le bon tool_call_id", "Un dictionnaire args"], [2],
     "Avec l'appel complet (name, args, id), l'outil renvoie directement un ToolMessage relié à la demande, prêt à être ajouté à la conversation. Avec un simple dictionnaire d'arguments, il renvoie la valeur brute."),
    ("multiple", "Quels garde-fous une boucle d'exécution d'outils doit-elle comporter ?", None,
     ["Une liste blanche des outils autorisés", "Un nombre maximal de tours",
      "L'exécution de tout outil dont le nom est proposé par le modèle", "Des erreurs renvoyées au modèle plutôt qu'un plantage"], [0, 1, 3],
     "On n'exécute que des outils connus, on borne le nombre de tours (un modèle peut boucler) et on renvoie les erreurs au modèle (ToolException, handle_tool_error). Exécuter n'importe quel nom proposé serait dangereux."),
    ("true_false", "Un modèle de chat conserve lui-même l'historique de la conversation entre deux appels.", None,
     ["Vrai", "Faux"], [1],
     "Le modèle est sans état. La « mémoire » est l'historique que l'application stocke et renvoie à chaque appel, éventuellement via un checkpointer LangGraph."),
    ("single", "Que fait trim_messages(historique, max_tokens=4, token_counter=len, strategy=\"last\", include_system=True, start_on=\"human\") ?", None,
     ["Il garde les 4 premiers messages", "Il garde le message système et la fin de la conversation dans un budget de 4 messages, en commençant par un message humain",
      "Il résume la conversation en 4 phrases", "Il supprime les messages humains"], [1],
     "token_counter=len compte les messages ; strategy=\"last\" garde la fin ; include_system conserve le message système ; start_on=\"human\" retire une éventuelle réponse orpheline en tête."),
    ("single", "Dans LangGraph, à quoi sert le thread_id passé dans la configuration ?", None,
     ["À choisir le modèle", "À identifier la conversation dont le checkpointer doit charger et sauvegarder l'état",
      "À limiter le nombre de fils d'exécution", "À chiffrer les messages"], [1],
     "Le checkpointer enregistre l'état du graphe sous un thread_id. Au tour suivant, on envoie seulement le nouveau message : l'historique de ce thread est rechargé."),
    ("single", "Quelle erreur ne faut-il PAS relancer avec with_retry ?", None,
     ["Un délai dépassé", "Une indisponibilité passagère du fournisseur", "Une clé d'API invalide", "Une coupure réseau momentanée"], [2],
     "Une clé invalide échouera à chaque tentative : relancer ne fait que retarder l'erreur et multiplier les requêtes. On restreint retry_if_exception_type aux erreurs passagères."),
    ("multiple", "Que permet with_fallbacks ?", None,
     ["Basculer vers un autre modèle quand le principal échoue", "Remplacer une chaîne entière par une solution de repli",
      "Transmettre l'exception au repli avec exception_key", "Rendre une opération idempotente"], [0, 1, 2],
     "with_fallbacks s'applique à n'importe quel Runnable, modèle ou chaîne ; exceptions_to_handle restreint les erreurs rattrapées et exception_key transmet l'exception au repli. L'idempotence est une propriété de l'opération elle-même."),
    ("single", "Pourquoi éviter d'empiler max_retries=3 dans le SDK et with_retry(stop_after_attempt=5) ?", None,
     ["Les deux paramètres s'annulent", "Les tentatives se multiplient et allongent fortement l'attente en cas de panne",
      "with_retry désactive le timeout", "Le SDK refuse ce réglage"], [1],
     "Chaque tentative de with_retry déclenche elle-même jusqu'à 3 relances du SDK : jusqu'à 5 × 4 = 20 requêtes. On choisit un seul niveau de relance, bien paramétré."),
]

QUIZ_M5 = [
    ("single", "Comment faire recevoir à un gestionnaire de callbacks les événements de toutes les étapes d'une chaîne ?", None,
     ["Le passer au constructeur du modèle", "Le passer dans config={\"callbacks\": [...]} lors de l'appel",
      "L'enregistrer dans une variable globale", "L'ajouter au prompt système"], [1],
     "Passé dans la configuration d'exécution, le gestionnaire est propagé à toutes les étapes imbriquées. Passé au constructeur d'un objet, il ne reçoit que les événements de cet objet."),
    ("single", "Quels identifiants permettent de reconstruire l'arbre d'exécution d'une chaîne ?", None,
     ["thread_id et session_id", "run_id et parent_run_id", "tool_call_id et id", "run_name et tags"], [1],
     "Chaque événement porte l'identifiant de son exécution (run_id) et celui de son parent (parent_run_id) : on en déduit la profondeur de chaque étape, comme le font les outils de traçage."),
    ("multiple", "Quels éléments se testent bien avec des tests unitaires et des doubles de test ?", None,
     ["Le contenu des messages produits par un gabarit", "Le routage d'une chaîne selon l'entrée",
      "La fidélité des réponses d'un vrai modèle sur 200 questions", "La validation d'une sortie par un schéma Pydantic"], [0, 1, 3],
     "Gabarits, routage et analyseurs sont déterministes : on les teste avec des doubles. La fidélité d'un vrai modèle se mesure par une évaluation sur un jeu de questions, avec un résultat statistique."),
    ("single", "Que fait get_usage_metadata_callback() ?", None,
     ["Il limite le nombre de jetons", "Il additionne l'usage_metadata des appels au modèle effectués dans le bloc with, par nom de modèle",
      "Il calcule le prix en euros", "Il envoie les traces à LangSmith"], [1],
     "Ce gestionnaire de contexte cumule les jetons d'entrée et de sortie de chaque appel. Le prix s'en déduit avec le tarif en vigueur du fournisseur, qui n'est pas connu de LangChain."),
    ("true_false", "Les tests unitaires d'une application LLM devraient appeler le vrai fournisseur pour être réalistes.", None,
     ["Vrai", "Faux"], [1],
     "Les tests unitaires doivent être rapides, gratuits et reproductibles : on utilise des doubles de test. Les appels réels relèvent de l'évaluation ou de tests d'intégration lancés à part."),
    ("multiple", "Qu'est-ce qu'une route qui expose une chaîne doit faire ?", None,
     ["Valider l'entrée avant tout appel au modèle", "Appeler la chaîne avec ainvoke ou astream dans un serveur asynchrone",
      "Renvoyer la trace Python complète en cas d'erreur", "Transformer les erreurs en réponses HTTP propres"], [0, 1, 3],
     "On valide d'abord (budget et sécurité), on appelle en asynchrone pour ne pas bloquer le serveur, et on renvoie des erreurs propres. Une trace Python exposerait des détails internes au client."),
    ("single", "Où placer la clé d'API du fournisseur pour un service déployé ?", None,
     ["Dans le code source, en constante", "Dans un fichier .env commité", "Dans les variables d'environnement définies chez l'hébergeur",
      "Dans le message système du prompt"], [2],
     "La clé est fournie par une variable d'environnement définie chez l'hébergeur (ou dans un .env local non commité) ; le paquet d'intégration la lit. Dans le code ou dans Git, elle fuit."),
    ("single", "Que fait un cache InMemoryCache attaché à un modèle ?", None,
     ["Il garde l'historique des conversations", "Il sert sans appel au modèle une requête strictement identique à une requête déjà traitée",
      "Il trouve des questions de sens proche", "Il réduit le nombre de jetons de chaque prompt"], [1],
     "C'est un cache exact : même prompt et mêmes paramètres, même réponse, sans appel. Il ne reconnaît pas des questions reformulées, et il ne faut pas y mettre de réponses dépendant des droits d'un utilisateur sans l'inclure dans la clé."),
    ("multiple", "Pourquoi InMemorySaver et InMemoryVectorStore doivent-ils être remplacés quand le service tourne sur plusieurs instances ?", None,
     ["Chaque instance aurait sa propre mémoire, non partagée", "Tout serait perdu au redémarrage",
      "Ils sont dépréciés dans la version utilisée", "Ils ne fonctionnent pas en asynchrone"], [0, 1],
     "Ces stockages vivent dans la mémoire d'un processus : non partagés entre instances et perdus au redémarrage. Ils ne sont pas dépréciés pour autant ; ils restent parfaits pour apprendre et tester."),
    ("single", "Dans le mini-projet, pourquoi l'outil de recherche renvoie-t-il AUCUN_DOCUMENT plutôt qu'une chaîne vide ?", None,
     ["Pour économiser des jetons", "Pour signaler explicitement au modèle qu'il doit refuser au lieu d'inventer",
      "Parce qu'un outil ne peut pas renvoyer une chaîne vide", "Pour déclencher une relance automatique"], [1],
     "Un marqueur explicite indique sans ambiguïté que la documentation ne contient pas la réponse ; le modèle (ici le double à règles) produit alors un refus poli, et les tests peuvent vérifier ce comportement."),
]
