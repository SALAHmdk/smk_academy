"""Contenu de la formation « Réseaux informatiques » (SMK Academy).

Source de vérité du contenu pédagogique. `scripts/build_seed.py --content reseaux`
le transforme en migration SQL idempotente (ou en JSON avec --json).

Tous les calculs d'adressage (masques, sous-réseaux, plages, broadcast, nombre d'hôtes) sont
vérifiés avec le module Python `ipaddress` : chaque bloc ```python suivi d'un bloc ```text a été
exécuté et sa sortie recopiée telle quelle (scripts/check_code_blocks.py). Les exemples de sockets
n'utilisent que l'adresse de bouclage 127.0.0.1.

Aucune commande n'a été lancée vers Internet : les sorties de ping, traceroute, dig, ip ou ss sont
des EXEMPLES ILLUSTRATIFS, signalés comme tels dans le texte, qui n'utilisent que des adresses de
documentation (192.0.2.0/24, 198.51.100.0/24, 203.0.113.0/24, 2001:db8::/32) et le domaine example.com.

Markdown : blocs ```python pour le code vérifié, ```bash pour les commandes, ```text pour les sorties,
```solution-python / ```solution-text pour les corrections (affichées repliées).
"""

import importlib.util as _ilu
from pathlib import Path as _Path

_spec = _ilu.spec_from_file_location("reseaux_m3_m5", _Path(__file__).with_name("reseaux_m3_m5.py"))
_m35 = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_m35)

COURSE = {
    "slug": "reseaux",
    "title": "Réseaux informatiques",
    "subtitle": "Comprendre comment les machines communiquent.",
    "description": (
        "Découvrez comment un message quitte votre ordinateur, traverse commutateurs et routeurs, puis "
        "arrive au bon programme sur une autre machine. Vous apprendrez les modèles OSI et TCP/IP, "
        "l'adressage IPv4 et IPv6, le découpage en sous-réseaux, ARP, le routage, DHCP, DNS, TCP et UDP, "
        "HTTPS et le Wi-Fi. La formation se termine par les outils et la méthode de diagnostic, les bases "
        "de la sécurité réseau et un mini-projet : le plan d'adressage d'une petite entreprise et la "
        "résolution d'une panne."
    ),
    "category": "Cybersécurité",
    "category_slug": "cybersecurite",
    "topic": "Réseaux",
    "cover_label": "Net",
    "level": "debutant",
    "duration_minutes": 540,
    "objectives": [
        "Comprendre les modèles OSI et TCP/IP",
        "Configurer adressage et routage",
        "Diagnostiquer une connexion",
    ],
    "prerequisites": [
        "Aucun prérequis",
    ],
    "status": "published",
    "is_premium": False,
    "position": 48,
}

# ---------------------------------------------------------------------------
# Module 1 — Les fondations : modèles, Ethernet et IPv4
# ---------------------------------------------------------------------------
M1_L1 = r"""
## Qu'est-ce qu'un réseau ?

Un **réseau informatique** est un ensemble d'équipements reliés entre eux pour échanger des données. Chaque équipement qui envoie ou reçoit des données pour son propre compte (ordinateur, téléphone, imprimante, serveur) est appelé un **hôte** (en anglais *host*). D'autres équipements servent seulement à acheminer les données :

| Équipement | Rôle |
|---|---|
| **Commutateur** (*switch*) | relie les hôtes d'un même réseau local et transmet chaque trame au bon port |
| **Routeur** (*router*) | relie des réseaux différents et choisit le chemin des paquets |
| **Point d'accès Wi-Fi** (*access point*) | relie les appareils sans fil au réseau filaire |
| **Box Internet** | à la maison, réunit en un seul boîtier un routeur, un commutateur, un point d'accès et d'autres services |

On distingue souvent le **LAN** (*Local Area Network*, réseau local : une maison, un étage de bureaux) et le **WAN** (*Wide Area Network*, réseau étendu qui relie des sites éloignés). **Internet** est un « réseau de réseaux » : des milliers de réseaux indépendants interconnectés par des routeurs.

## Des règles communes : les protocoles

Pour se comprendre, deux machines doivent suivre les mêmes règles : format des messages, ordre des échanges, réaction aux erreurs. Ces règles s'appellent des **protocoles**. Vous en connaissez déjà sans le savoir : HTTP (pages web), DNS (noms de domaine), Wi-Fi, Ethernet…

Aucun protocole ne fait tout. Chacun règle **un seul problème** et s'appuie sur les autres : c'est le principe des **couches**. Une couche rend un service à la couche du dessus et utilise le service de la couche du dessous, sans se soucier de leurs détails internes.

## Le modèle OSI : 7 couches

Le **modèle OSI** (*Open Systems Interconnection*), publié par l'ISO, découpe la communication en sept couches. C'est surtout un **modèle de référence** : il sert à nommer les problèmes (« c'est une panne de couche 2 ») plus qu'à décrire des logiciels réels.

| N° | Couche | Rôle | Exemples |
|---|---|---|---|
| 7 | Application | services offerts aux programmes | HTTP, DNS, SMTP |
| 6 | Présentation | format, encodage, chiffrement des données | encodage de texte, TLS (en partie) |
| 5 | Session | ouverture et suivi d'un dialogue | reprise d'une session |
| 4 | Transport | communication de programme à programme | TCP, UDP |
| 3 | Réseau | adressage logique et routage entre réseaux | IP, ICMP |
| 2 | Liaison de données | transmission sur un même réseau local | Ethernet, Wi-Fi, adresses MAC |
| 1 | Physique | signaux sur le support | câble cuivre, fibre, ondes radio |

> Moyen mnémotechnique (de la couche 1 à la 7) : « **P**our **L**e **R**éseau, **T**out **S**e **P**asse **A**utomatiquement ».

## Le modèle TCP/IP : 4 couches

Internet ne suit pas exactement OSI : il repose sur la **pile TCP/IP**, plus simple. On la présente souvent en quatre couches :

| Couche TCP/IP | Correspond à OSI | Exemples |
|---|---|---|
| Application | 5, 6 et 7 | HTTP, DNS, DHCP, SSH |
| Transport | 4 | TCP, UDP |
| Internet | 3 | IPv4, IPv6, ICMP |
| Accès réseau | 1 et 2 | Ethernet, Wi-Fi |

Dans la pratique, les professionnels mélangent les deux vocabulaires : on parle de « pile TCP/IP » mais de « couche 2 » et « couche 3 » au sens d'OSI. Certains manuels présentent aussi TCP/IP en cinq couches, en séparant physique et liaison ; le principe est le même.

## L'encapsulation

Quand un programme envoie un message, chaque couche **ajoute son propre en-tête** (une petite étiquette d'informations) devant les données reçues de la couche supérieure, puis passe le tout à la couche inférieure. C'est l'**encapsulation**. À l'arrivée, chaque couche retire son en-tête et transmet le reste vers le haut : c'est la **désencapsulation**.

Chaque niveau porte un nom pour son unité de données (*PDU*, *Protocol Data Unit*) :

| Couche | Nom de l'unité | Informations ajoutées (exemples) |
|---|---|---|
| Application | données, message | la requête HTTP elle-même |
| Transport | **segment** (TCP) ou **datagramme** (UDP) | ports source et destination |
| Réseau | **paquet** | adresses IP source et destination |
| Liaison | **trame** | adresses MAC source et destination |
| Physique | bits | signaux électriques, lumineux ou radio |

Le programme Python suivant simule ce principe avec des dictionnaires imbriqués : chaque couche enveloppe la précédente. Les adresses sont des exemples (192.0.2.0/24 et 203.0.113.0/24 sont réservées à la documentation).

```python
message = "GET / HTTP/1.1"

segment = {"port_src": 50000, "port_dst": 80, "contenu": message}
paquet = {"ip_src": "192.0.2.20", "ip_dst": "203.0.113.10", "contenu": segment}
trame = {"mac_src": "02:00:00:00:00:14", "mac_dst": "02:00:00:00:00:01", "contenu": paquet}

def desencapsuler(pdu, noms):
    for nom in noms:
        entete = {cle: valeur for cle, valeur in pdu.items() if cle != "contenu"}
        print(f"{nom:<10} en-tête : {entete}")
        pdu = pdu["contenu"]
    print(f"{'Données':<10} reçues  : {pdu!r}")

desencapsuler(trame, ["Trame", "Paquet", "Segment"])
```

```text
Trame      en-tête : {'mac_src': '02:00:00:00:00:14', 'mac_dst': '02:00:00:00:00:01'}
Paquet     en-tête : {'ip_src': '192.0.2.20', 'ip_dst': '203.0.113.10'}
Segment    en-tête : {'port_src': 50000, 'port_dst': 80}
Données    reçues  : 'GET / HTTP/1.1'
```

Remarquez l'ordre : la trame est l'enveloppe la plus extérieure, le message applicatif est au centre.

## Pourquoi des couches ?

- **Indépendance** : on peut remplacer le Wi-Fi par un câble Ethernet sans changer HTTP ni TCP.
- **Spécialisation** : chaque protocole reste simple et se concentre sur une tâche.
- **Diagnostic** : on teste couche par couche, du câble jusqu'à l'application (module 5).

> Piège fréquent : un routeur ne lit pas les couches 4 à 7 pour faire son travail. Il examine l'en-tête IP (couche 3) et ignore le contenu. Un commutateur classique, lui, ne regarde que la trame (couche 2).

## À retenir

- Un **protocole** est un ensemble de règles ; chaque protocole règle un problème précis.
- **OSI** : 7 couches de référence (physique, liaison, réseau, transport, session, présentation, application).
- **TCP/IP** : 4 couches (accès réseau, Internet, transport, application), celles d'Internet.
- **Encapsulation** : chaque couche ajoute son en-tête ; données → segment → paquet → trame → bits.
- Couche 2 = adresses MAC (trames), couche 3 = adresses IP (paquets), couche 4 = ports (segments).

## Exercices

### Exercice 1 — Classer les protocoles

À quelle couche OSI appartient chacun de ces éléments : TCP, adresse IP, câble à fibre optique, HTTP, adresse MAC, UDP, DNS ?

```solution-text
- TCP : couche 4 (transport).
- Adresse IP : couche 3 (réseau).
- Câble à fibre optique : couche 1 (physique).
- HTTP : couche 7 (application).
- Adresse MAC : couche 2 (liaison de données).
- UDP : couche 4 (transport).
- DNS : couche 7 (application) ; il utilise UDP ou TCP en couche 4.
```

### Exercice 2 — Remettre dans l'ordre

Un navigateur envoie une requête. Remettez dans l'ordre d'encapsulation : paquet, bits, données, trame, segment. Puis donnez l'ordre de traitement chez le serveur qui reçoit.

```solution-text
Émission (de haut en bas) : données → segment → paquet → trame → bits.
Réception (de bas en haut) : bits → trame → paquet → segment → données.
Chaque couche du serveur retire l'en-tête ajouté par la couche équivalente de l'émetteur.
```

### Exercice 3 — Quel équipement ?

Une entreprise veut relier les 20 ordinateurs d'un étage entre eux, puis relier cet étage au réseau du siège situé dans une autre ville. Quels équipements faut-il, et à quelle couche travaillent-ils ?

```solution-text
- Un commutateur (switch), couche 2, pour relier les 20 ordinateurs du même réseau local.
- Un routeur, couche 3, pour relier ce réseau local à un autre réseau (le siège),
  généralement à travers un lien WAN ou Internet.
```
"""

M1_L2 = r"""
## Ethernet, la technologie des réseaux locaux

**Ethernet** est la famille de technologies utilisée par presque tous les réseaux locaux filaires. Elle couvre deux couches :

- la **couche physique** : câbles en cuivre à paires torsadées (prise RJ45) ou fibre optique, débits courants de 100 Mbit/s, 1 Gbit/s ou 10 Gbit/s ;
- la **couche liaison** : le format des **trames** et l'adressage par **adresses MAC**.

Le Wi-Fi (module 4) reprend le même système d'adresses MAC : pour les couches supérieures, un réseau Wi-Fi ressemble beaucoup à un réseau Ethernet.

## L'adresse MAC

Chaque interface réseau (carte Ethernet, puce Wi-Fi) possède une **adresse MAC** (*Media Access Control*) de **48 bits**, soit 6 octets, écrits en hexadécimal : `00:00:5e:00:53:01` (Linux) ou `00-00-5E-00-53-01` (Windows).

- Les **3 premiers octets** forment l'**OUI** (*Organizationally Unique Identifier*) : un identifiant attribué par l'IEEE à un fabricant.
- Les **3 derniers octets** sont choisis par le fabricant pour chaque interface.

Deux bits du **premier octet** ont un sens particulier :

| Bit (du premier octet) | Valeur 0 | Valeur 1 |
|---|---|---|
| bit de poids faible (I/G) | adresse **unicast** : une seule interface | adresse **multicast** : un groupe |
| bit suivant (U/L) | adresse **universelle**, attribuée par le fabricant | adresse **locale**, choisie par logiciel |

L'adresse `ff:ff:ff:ff:ff:ff` est l'adresse de **diffusion** (*broadcast*) : la trame est destinée à toutes les machines du réseau local.

> Une adresse MAC n'est pas un identifiant fiable : elle peut être modifiée par logiciel. Les téléphones et ordinateurs récents utilisent d'ailleurs souvent une adresse MAC aléatoire (bit U/L à 1) pour chaque réseau Wi-Fi, afin de limiter le pistage.

Le programme suivant analyse quelques adresses. `00:00:5e:00:53:01` appartient à une plage réservée à la documentation ; `01:00:5e:00:00:fb` est une adresse multicast (utilisée par la découverte de services mDNS).

```python
def analyser_mac(mac):
    octets = [int(x, 16) for x in mac.split(":")]
    if all(o == 0xFF for o in octets):
        return "broadcast"
    genre = "multicast" if octets[0] & 0b01 else "unicast"
    portee = "locale" if octets[0] & 0b10 else "universelle"
    oui = mac[:8].upper()
    return f"{genre}, {portee}, OUI {oui}"

for adresse in ["00:00:5e:00:53:01", "02:1a:2b:3c:4d:5e",
                "01:00:5e:00:00:fb", "ff:ff:ff:ff:ff:ff"]:
    print(f"{adresse} -> {analyser_mac(adresse)}")
```

```text
00:00:5e:00:53:01 -> unicast, universelle, OUI 00:00:5E
02:1a:2b:3c:4d:5e -> unicast, locale, OUI 02:1A:2B
01:00:5e:00:00:fb -> multicast, universelle, OUI 01:00:5E
ff:ff:ff:ff:ff:ff -> broadcast
```

L'opérateur `&` (ET bit à bit) isole un bit : `0x02 & 0b10` vaut 2 (bit présent), `0x00 & 0b10` vaut 0.

## La trame Ethernet

Une trame Ethernet (format le plus courant, dit « Ethernet II ») contient, dans l'ordre :

| Champ | Taille | Rôle |
|---|---|---|
| MAC destination | 6 octets | à qui est destinée la trame |
| MAC source | 6 octets | qui l'a envoyée |
| EtherType | 2 octets | ce que contient la trame : `0x0800` IPv4, `0x86DD` IPv6, `0x0806` ARP |
| Données | 46 à 1 500 octets | le paquet de la couche 3 |
| FCS | 4 octets | somme de contrôle (CRC) pour détecter les erreurs de transmission |

La taille maximale des données (1 500 octets) s'appelle la **MTU** (*Maximum Transmission Unit*). Un préambule précède la trame sur le câble pour synchroniser les interfaces. Si le FCS ne correspond pas, la trame reçue est simplement jetée : Ethernet détecte les erreurs mais ne renvoie rien, c'est aux couches supérieures (TCP) de réclamer les données manquantes.

## Le commutateur et sa table MAC

Un **commutateur** possède plusieurs ports. Il **apprend** automatiquement où se trouve chaque machine en lisant l'adresse MAC **source** des trames qu'il reçoit, et l'enregistre dans sa **table MAC** (« la machine X est derrière le port 3 »). Ensuite, pour chaque trame :

- si la MAC **destination** est connue, il l'envoie uniquement sur le bon port ;
- si elle est inconnue, ou s'il s'agit d'un broadcast, il l'envoie sur **tous les autres ports** : c'est l'**inondation** (*flooding*).

Simulons un commutateur à 4 ports :

```python
table_mac = {}

def recevoir(port, src, dst, nb_ports=4):
    table_mac[src] = port  # apprentissage
    if dst in table_mac:
        sorties = [table_mac[dst]]
        action = "transmise"
    else:
        sorties = [p for p in range(1, nb_ports + 1) if p != port]
        action = "inondée"
    print(f"{src[-2:]} -> {dst[-2:]} reçue sur le port {port} : {action} vers {sorties}")

recevoir(1, "02:00:00:00:00:aa", "02:00:00:00:00:bb")
recevoir(2, "02:00:00:00:00:bb", "02:00:00:00:00:aa")
recevoir(1, "02:00:00:00:00:aa", "02:00:00:00:00:bb")
recevoir(3, "02:00:00:00:00:cc", "ff:ff:ff:ff:ff:ff")
print(table_mac)
```

```text
aa -> bb reçue sur le port 1 : inondée vers [2, 3, 4]
bb -> aa reçue sur le port 2 : transmise vers [1]
aa -> bb reçue sur le port 1 : transmise vers [2]
cc -> ff reçue sur le port 3 : inondée vers [1, 2, 4]
{'02:00:00:00:00:aa': 1, '02:00:00:00:00:bb': 2, '02:00:00:00:00:cc': 3}
```

La première trame est inondée car le commutateur ne connaît pas encore `bb`. Dès que `bb` répond, il apprend son port : les échanges suivants ne vont plus que là où il faut. Le broadcast, lui, est toujours inondé.

Un **concentrateur** (*hub*), ancien équipement de couche 1, recopiait au contraire chaque signal sur tous ses ports : toutes les machines recevaient tout, et les collisions étaient fréquentes. Les commutateurs modernes fonctionnent en **full-duplex** (émission et réception simultanées sur chaque port), sans collisions.

## Domaine de diffusion et VLAN

L'ensemble des machines qui reçoivent un même broadcast forme un **domaine de diffusion**. Tous les ports d'un commutateur simple sont dans le même domaine. Plus il est grand, plus les broadcasts consomment de ressources, et plus une machine compromise « voit » de voisins.

Les **VLAN** (*Virtual LAN*, norme IEEE 802.1Q) découpent un commutateur en plusieurs réseaux locaux virtuels isolés : le port 1 dans le VLAN 10 (comptabilité), le port 2 dans le VLAN 20 (invités)… Une trame ne passe jamais d'un VLAN à l'autre sans traverser un routeur. Sur un lien qui transporte plusieurs VLAN (*trunk*), chaque trame porte une **étiquette** de 4 octets contenant le numéro de VLAN (12 bits). Vous reverrez les VLAN pour la segmentation (module 5).

## À retenir

- **Ethernet** = câbles et trames des réseaux locaux ; la MTU habituelle est de 1 500 octets.
- Une **adresse MAC** fait 48 bits ; les 3 premiers octets forment l'OUI du fabricant.
- `ff:ff:ff:ff:ff:ff` est le **broadcast** ; le bit de poids faible du premier octet indique le multicast.
- Le **commutateur** apprend les MAC sources, transmet vers le bon port et inonde les destinations inconnues.
- Les **VLAN** découpent un réseau local en domaines de diffusion isolés.

## Exercices

### Exercice 1 — Lire une adresse MAC

Pour `0a:00:27:00:00:05` : l'adresse est-elle unicast ou multicast ? Universelle ou locale ? Justifiez avec le premier octet en binaire.

```solution-text
Premier octet : 0x0a = 0000 1010 en binaire.
- Bit de poids faible (I/G) = 0 : adresse unicast.
- Bit suivant (U/L) = 1 : adresse administrée localement (choisie par logiciel,
  par exemple par un logiciel de virtualisation), et non attribuée par un fabricant.
```

### Exercice 2 — Le commutateur

Un commutateur vient de démarrer (table vide). A (port 1) envoie une trame à C (port 3), puis C répond à A, puis B (port 2) envoie une trame à A. Indiquez pour chaque trame les ports de sortie, puis le contenu final de la table.

```solution-python
table = {}
def recevoir(port, src, dst):
    table[src] = port
    sorties = [table[dst]] if dst in table else [p for p in (1, 2, 3, 4) if p != port]
    print(f"{src} -> {dst} : ports {sorties}")

recevoir(1, "A", "C")
recevoir(3, "C", "A")
recevoir(2, "B", "A")
print(table)
```

```text
A -> C : ports [2, 3, 4]
C -> A : ports [1]
B -> A : ports [1]
{'A': 1, 'C': 3, 'B': 2}
```

### Exercice 3 — Taille d'une trame

Une trame Ethernet II transporte un paquet IP de 1 500 octets. Quelle est la taille de la trame (sans le préambule) ?

```solution-text
6 (MAC destination) + 6 (MAC source) + 2 (EtherType) + 1 500 (données) + 4 (FCS) = 1 518 octets.
Sans étiquette VLAN ; avec une étiquette 802.1Q, on ajoute 4 octets, soit 1 522 octets.
```
"""

M1_L3 = r"""
## L'adresse IPv4

Les adresses MAC ne suffisent pas pour traverser Internet : elles ne disent rien de l'emplacement d'une machine. La couche 3 utilise donc une **adresse IP**, attribuée selon le réseau où se trouve la machine, comme une adresse postale.

Une **adresse IPv4** fait **32 bits**. On l'écrit en **notation décimale pointée** : quatre nombres de 0 à 255 (un par octet) séparés par des points, par exemple `192.168.1.20`.

```python
adresse = "192.168.1.20"
octets = [int(x) for x in adresse.split(".")]
binaire = ".".join(f"{o:08b}" for o in octets)
print(binaire)
print("Nombre total d'adresses IPv4 :", 2 ** 32)
```

```text
11000000.10101000.00000001.00010100
Nombre total d'adresses IPv4 : 4294967296
```

## Partie réseau et partie hôte

Une adresse IPv4 se compose de deux parties :

- la **partie réseau** (les bits de gauche), identique pour toutes les machines du même réseau ;
- la **partie hôte** (les bits de droite), propre à chaque machine.

Le **masque de sous-réseau** indique où passe la frontière : ses bits valent 1 pour la partie réseau et 0 pour la partie hôte. `255.255.255.0` s'écrit `11111111.11111111.11111111.00000000` : les 24 premiers bits désignent le réseau.

La **notation CIDR** (*Classless Inter-Domain Routing*) écrit simplement le nombre de bits à 1 après une barre oblique : `192.168.1.20/24`. Le nombre après la barre est la **longueur du préfixe**.

| CIDR | Masque | Adresses dans le réseau |
|---|---|---|
| /8 | 255.0.0.0 | 16 777 216 |
| /16 | 255.255.0.0 | 65 536 |
| /24 | 255.255.255.0 | 256 |
| /26 | 255.255.255.192 | 64 |
| /30 | 255.255.255.252 | 4 |

> Avant CIDR, les adresses étaient rangées en **classes** (A, B, C) aux masques fixes (/8, /16, /24). Ce système est abandonné depuis les années 1990, mais l'expression « classe C » pour un /24 se rencontre encore.

## Calculer l'adresse du réseau

L'adresse du réseau s'obtient par un **ET logique** bit à bit entre l'adresse et le masque : les bits d'hôte sont mis à 0.

```python
def vers_entier(texte):
    a, b, c, d = (int(x) for x in texte.split("."))
    return (a << 24) | (b << 16) | (c << 8) | d

def vers_texte(n):
    return ".".join(str((n >> decalage) & 255) for decalage in (24, 16, 8, 0))

ip = vers_entier("172.16.45.200")
masque = vers_entier("255.255.240.0")  # /20
reseau = ip & masque
broadcast = reseau | (~masque & 0xFFFFFFFF)
print("Réseau    :", vers_texte(reseau))
print("Broadcast :", vers_texte(broadcast))
```

```text
Réseau    : 172.16.32.0
Broadcast : 172.16.47.255
```

Le masque /20 laisse 12 bits pour les hôtes : le réseau va de `172.16.32.0` à `172.16.47.255`.

## Les adresses particulières d'un réseau

Dans chaque réseau IPv4 (sauf /31 et /32), deux adresses sont réservées :

- l'**adresse du réseau** (tous les bits d'hôte à 0) : elle désigne le réseau lui-même ;
- l'**adresse de diffusion** ou *broadcast* (tous les bits d'hôte à 1) : un paquet envoyé à cette adresse est reçu par toutes les machines du réseau.

Avec `h` bits d'hôte, il y a donc **2^h − 2** adresses utilisables pour des machines. Pour un /24 : 2^8 − 2 = 254.

> Exceptions : un **/31** (2 adresses) est utilisable sur une liaison point à point entre deux routeurs, sans adresse réseau ni broadcast ; un **/32** désigne une seule machine.

## Vérifier avec le module ipaddress

Faire ces calculs à la main est un excellent exercice, mais en pratique on les vérifie avec un outil. Python fournit le module standard **ipaddress**, utilisé dans toute cette formation :

```python
import ipaddress

interface = ipaddress.ip_interface("172.16.45.200/20")
reseau = interface.network
hotes = list(reseau.hosts())

print("Réseau       :", reseau)
print("Masque       :", reseau.netmask)
print("Masque inverse :", reseau.hostmask)
print("Broadcast    :", reseau.broadcast_address)
print("Adresses     :", reseau.num_addresses)
print("Hôtes        :", len(hotes))
print("Première     :", hotes[0])
print("Dernière     :", hotes[-1])
```

```text
Réseau       : 172.16.32.0/20
Masque       : 255.255.240.0
Masque inverse : 0.0.15.255
Broadcast    : 172.16.47.255
Adresses     : 4096
Hôtes        : 4094
Première     : 172.16.32.1
Dernière     : 172.16.47.254
```

- `ip_interface` décrit une adresse **avec** son préfixe (la configuration d'une machine) ;
- `ip_network` décrit un **réseau** ; il refuse une adresse dont les bits d'hôte ne sont pas nuls, sauf avec `strict=False` :

```python
import ipaddress

try:
    ipaddress.ip_network("192.168.1.20/24")
except ValueError as erreur:
    print("Erreur :", erreur)
print(ipaddress.ip_network("192.168.1.20/24", strict=False))
print(ipaddress.ip_address("192.168.1.20") in ipaddress.ip_network("192.168.1.0/24"))
```

```text
Erreur : 192.168.1.20/24 has host bits set
192.168.1.0/24
True
```

L'opérateur `in` répond à une question essentielle : « cette adresse fait-elle partie de ce réseau ? ». Vous verrez au module 3 que chaque machine se pose exactement cette question avant d'envoyer un paquet.

## Deux machines sont-elles dans le même réseau ?

Deux machines communiquent directement (sans routeur) seulement si elles sont dans le **même réseau** : même adresse réseau avec le même masque.

```python
import ipaddress

a = ipaddress.ip_interface("10.0.5.10/23")
b = ipaddress.ip_interface("10.0.4.200/23")
c = ipaddress.ip_interface("10.0.6.1/23")
print(a.network, b.network, c.network)
print("a et b :", a.network == b.network)
print("a et c :", a.network == c.network)
```

```text
10.0.4.0/23 10.0.4.0/23 10.0.6.0/23
a et b : True
a et c : False
```

`10.0.5.10` et `10.0.4.200` semblent différents à première vue, mais avec un /23 ils partagent le réseau `10.0.4.0/23` (de 10.0.4.0 à 10.0.5.255).

## À retenir

- Une adresse IPv4 fait **32 bits**, écrits en quatre octets décimaux.
- Le **masque** (ou préfixe CIDR `/n`) sépare la partie réseau de la partie hôte.
- Adresse réseau = adresse ET masque ; broadcast = tous les bits d'hôte à 1.
- Nombre d'hôtes utilisables : **2^(32 − n) − 2** (sauf /31 et /32).
- `ipaddress.ip_interface`, `ip_network`, `.hosts()`, `.broadcast_address` et `in` vérifient tous ces calculs.

## Exercices

### Exercice 1 — Calcul complet

Pour `192.168.50.77/27`, calculez à la main : masque décimal, adresse réseau, broadcast, première et dernière adresse utilisables, nombre d'hôtes. Vérifiez ensuite avec `ipaddress`.

```solution-python
import ipaddress

# À la main : /27 -> 5 bits d'hôte -> blocs de 32 adresses (0, 32, 64, 96...).
# 77 est dans le bloc 64-95 : réseau .64, broadcast .95, hôtes .65 à .94 (30 hôtes).
reseau = ipaddress.ip_interface("192.168.50.77/27").network
hotes = list(reseau.hosts())
print(reseau.netmask, reseau, reseau.broadcast_address)
print(hotes[0], hotes[-1], len(hotes))
```

```text
255.255.255.224 192.168.50.64/27 192.168.50.95
192.168.50.65 192.168.50.94 30
```

### Exercice 2 — Combien de bits ?

Quel préfixe faut-il, au minimum, pour qu'un réseau accueille 500 machines ? Et pour 60 machines ?

```solution-python
import math

for besoin in (500, 60):
    bits_hote = math.ceil(math.log2(besoin + 2))  # +2 : réseau et broadcast
    print(f"{besoin} hôtes -> /{32 - bits_hote} ({2 ** bits_hote - 2} hôtes possibles)")
```

```text
500 hôtes -> /23 (510 hôtes possibles)
60 hôtes -> /26 (62 hôtes possibles)
```

### Exercice 3 — Même réseau ?

Un PC est configuré en `192.168.1.130/25`, l'imprimante en `192.168.1.100/25`. Peuvent-ils communiquer sans routeur ?

```solution-text
Non. Avec un /25, le réseau 192.168.1.0/24 est coupé en deux : 192.168.1.0/25 (de .0 à .127)
et 192.168.1.128/25 (de .128 à .255). Le PC est dans le second, l'imprimante dans le premier :
ils sont dans deux réseaux différents et il faut un routeur entre eux.
Vérification : ipaddress.ip_interface("192.168.1.130/25").network donne 192.168.1.128/25,
et ipaddress.ip_interface("192.168.1.100/25").network donne 192.168.1.0/25.
```
"""

# ---------------------------------------------------------------------------
# Module 2 — Maîtriser l'adressage IP
# ---------------------------------------------------------------------------
M2_L1 = r"""
## Pourquoi découper en sous-réseaux ?

Une entreprise reçoit (ou choisit) un bloc d'adresses, par exemple `192.168.10.0/24`. Elle pourrait mettre toutes ses machines dans ce seul réseau, mais il est préférable de le **découper en sous-réseaux** (*subnetting*) :

- **sécurité** : séparer les postes du personnel, les serveurs, les invités, les caméras ; un routeur ou un pare-feu contrôle alors le passage de l'un à l'autre ;
- **performance** : chaque sous-réseau est un domaine de diffusion plus petit ;
- **organisation** : on reconnaît le rôle d'une machine à son adresse.

## Le principe : emprunter des bits d'hôte

Découper, c'est **allonger le préfixe** : on prend des bits de la partie hôte pour numéroter des sous-réseaux. Chaque bit emprunté **double** le nombre de sous-réseaux et **divise par deux** leur taille.

| Préfixe | Bits empruntés au /24 | Sous-réseaux | Adresses par sous-réseau | Hôtes utilisables |
|---|---|---|---|---|
| /25 | 1 | 2 | 128 | 126 |
| /26 | 2 | 4 | 64 | 62 |
| /27 | 3 | 8 | 32 | 30 |
| /28 | 4 | 16 | 16 | 14 |
| /29 | 5 | 32 | 8 | 6 |
| /30 | 6 | 64 | 4 | 2 |

Une astuce de calcul : la **taille du bloc** vaut 256 moins la valeur du dernier octet non nul du masque. Pour /26, le masque est `255.255.255.192` : 256 − 192 = 64. Les sous-réseaux commencent donc à .0, .64, .128 et .192.

## Découper un /24 en quatre /26

```python
import ipaddress

bloc = ipaddress.ip_network("192.168.10.0/24")
for sous_reseau in bloc.subnets(new_prefix=26):
    hotes = list(sous_reseau.hosts())
    print(f"{str(sous_reseau):<18} hôtes {hotes[0]} - {hotes[-1]}  broadcast {sous_reseau.broadcast_address}")
```

```text
192.168.10.0/26    hôtes 192.168.10.1 - 192.168.10.62  broadcast 192.168.10.63
192.168.10.64/26   hôtes 192.168.10.65 - 192.168.10.126  broadcast 192.168.10.127
192.168.10.128/26  hôtes 192.168.10.129 - 192.168.10.190  broadcast 192.168.10.191
192.168.10.192/26  hôtes 192.168.10.193 - 192.168.10.254  broadcast 192.168.10.255
```

La méthode `subnets(new_prefix=26)` produit les sous-réseaux dans l'ordre. On peut aussi écrire `subnets(prefixlen_diff=2)` : « emprunter 2 bits ».

> Les anciens équipements interdisaient parfois d'utiliser le premier et le dernier sous-réseau (« subnet zero »). Ce n'est plus le cas aujourd'hui : les quatre /26 sont utilisables.

## Retrouver le sous-réseau d'une adresse

Question classique : à quel sous-réseau appartient `192.168.10.150/26` ? Le bloc vaut 64 ; les multiples de 64 sont 0, 64, 128, 192. 150 est entre 128 et 191 : le sous-réseau est `192.168.10.128/26`, son broadcast `192.168.10.191`.

```python
import ipaddress

for texte in ["192.168.10.150/26", "192.168.10.63/26", "10.1.77.9/21"]:
    reseau = ipaddress.ip_interface(texte).network
    print(f"{texte:<18} -> {reseau} (broadcast {reseau.broadcast_address})")
```

```text
192.168.10.150/26  -> 192.168.10.128/26 (broadcast 192.168.10.191)
192.168.10.63/26   -> 192.168.10.0/26 (broadcast 192.168.10.63)
10.1.77.9/21       -> 10.1.72.0/21 (broadcast 10.1.79.255)
```

Pour `/21`, la coupure tombe dans le troisième octet : le masque est `255.255.248.0`, blocs de 256 − 248 = 8 dans le troisième octet (0, 8, …, 72, 80). 77 est entre 72 et 79 : réseau `10.1.72.0/21`.

## Des tailles différentes : le VLSM

Les besoins réels sont rarement égaux. Le **VLSM** (*Variable Length Subnet Mask*) donne à chaque sous-réseau la taille qui lui convient. La méthode :

1. Pour chaque besoin, choisir le plus petit préfixe dont le nombre d'hôtes (2^h − 2) suffit.
2. Trier les besoins **du plus grand au plus petit**.
3. Attribuer les blocs dans cet ordre, à la suite les uns des autres : un bloc doit toujours commencer sur un multiple de sa taille, ce que l'ordre décroissant garantit.

Exemple : dans `192.168.20.0/24`, il faut 100 postes (personnel), 50 postes (production), 20 postes (Wi-Fi invités) et une liaison entre deux routeurs (2 adresses).

```python
import ipaddress
import math

def prefixe_pour(nb_hotes):
    bits = math.ceil(math.log2(nb_hotes + 2))
    return 32 - bits

def plan_vlsm(bloc, besoins):
    libre = ipaddress.ip_network(bloc).network_address
    plan = []
    for nom, nb in sorted(besoins.items(), key=lambda item: item[1], reverse=True):
        reseau = ipaddress.ip_network(f"{libre}/{prefixe_pour(nb)}")
        plan.append((nom, nb, reseau))
        libre = reseau.broadcast_address + 1
    return plan

besoins = {"Wi-Fi invités": 20, "Personnel": 100, "Liaison routeurs": 2, "Production": 50}
for nom, nb, reseau in plan_vlsm("192.168.20.0/24", besoins):
    print(f"{nom:<17} {nb:>3} -> {str(reseau):<18} ({reseau.num_addresses - 2} hôtes)")
```

```text
Personnel         100 -> 192.168.20.0/25    (126 hôtes)
Production         50 -> 192.168.20.128/26  (62 hôtes)
Wi-Fi invités      20 -> 192.168.20.192/27  (30 hôtes)
Liaison routeurs    2 -> 192.168.20.224/30  (2 hôtes)
```

Il reste de la place : de `192.168.20.228` à `192.168.20.255`. Laisser une réserve est une bonne pratique, pour accueillir un nouveau service sans tout renuméroter.

## Vérifier qu'un plan est correct

Un plan d'adressage ne doit contenir **aucun chevauchement** et chaque sous-réseau doit être **inclus** dans le bloc de départ. `ipaddress` sait le vérifier :

```python
import ipaddress
from itertools import combinations

bloc = ipaddress.ip_network("192.168.20.0/24")
plan = [ipaddress.ip_network(t) for t in
        ["192.168.20.0/25", "192.168.20.128/26", "192.168.20.192/27", "192.168.20.224/30"]]

print("Tous inclus :", all(r.subnet_of(bloc) for r in plan))
print("Chevauchement :", any(a.overlaps(b) for a, b in combinations(plan, 2)))
erreur = ipaddress.ip_network("192.168.20.96/27")
print("Le /27 .96 chevauche le /25 .0 :", erreur.overlaps(plan[0]))
```

```text
Tous inclus : True
Chevauchement : False
Le /27 .96 chevauche le /25 .0 : True
```

## L'opération inverse : agréger

Un routeur peut annoncer plusieurs réseaux contigus sous un seul préfixe plus court : c'est l'**agrégation** (ou résumé de routes, *supernetting*). Quatre /24 consécutifs alignés forment un /22 :

```python
import ipaddress

reseaux = [ipaddress.ip_network(f"10.8.{i}.0/24") for i in range(4)]
print(list(ipaddress.collapse_addresses(reseaux)))
print(ipaddress.ip_network("10.8.2.0/24").supernet(new_prefix=22))
```

```text
[IPv4Network('10.8.0.0/22')]
10.8.0.0/22
```

## À retenir

- Découper = **allonger le préfixe** ; chaque bit emprunté double le nombre de sous-réseaux.
- Taille du bloc = 256 − valeur du dernier octet non nul du masque.
- **VLSM** : un préfixe adapté à chaque besoin ; attribuez du plus grand au plus petit.
- Un plan correct : blocs inclus dans l'espace de départ, **sans chevauchement**, avec une réserve.
- `subnets()`, `subnet_of()`, `overlaps()` et `collapse_addresses()` vérifient tout cela.

## Exercices

### Exercice 1 — Huit sous-réseaux

Découpez `172.16.0.0/16` en 8 sous-réseaux égaux. Quel est le préfixe ? Donnez le troisième sous-réseau avec sa première et sa dernière adresse utilisable.

```solution-python
import ipaddress

# 8 sous-réseaux = 2^3 -> on emprunte 3 bits : /16 + 3 = /19 (blocs de 32 dans le 3e octet).
sous_reseaux = list(ipaddress.ip_network("172.16.0.0/16").subnets(prefixlen_diff=3))
troisieme = sous_reseaux[2]
hotes = list(troisieme.hosts())
print(len(sous_reseaux), troisieme, hotes[0], hotes[-1])
```

```text
8 172.16.64.0/19 172.16.64.1 172.16.95.254
```

### Exercice 2 — Plan VLSM

Dans `10.10.0.0/24`, prévoyez : 60 postes (bureaux), 25 postes (atelier), 10 caméras, 2 liaisons point à point entre routeurs (2 adresses chacune, en /30). Donnez le plan dans l'ordre d'attribution.

```solution-python
import ipaddress

# Du plus grand au plus petit : 60 -> /26, 25 -> /27, 10 -> /28, liaisons -> /30.
libre = ipaddress.ip_address("10.10.0.0")
for nom, prefixe in [("Bureaux", 26), ("Atelier", 27), ("Caméras", 28), ("Liaison 1", 30), ("Liaison 2", 30)]:
    reseau = ipaddress.ip_network(f"{libre}/{prefixe}")
    print(f"{nom:<10} {reseau}")
    libre = reseau.broadcast_address + 1
```

```text
Bureaux    10.10.0.0/26
Atelier    10.10.0.64/27
Caméras    10.10.0.96/28
Liaison 1  10.10.0.112/30
Liaison 2  10.10.0.116/30
```

### Exercice 3 — Trouver l'erreur

Un collègue propose : personnel `192.168.5.0/25`, serveurs `192.168.5.64/27`, invités `192.168.5.128/26`. Où est le problème ?

```solution-text
Le sous-réseau des serveurs 192.168.5.64/27 (de .64 à .95) est inclus dans celui du personnel
192.168.5.0/25 (de .0 à .127) : les deux plages se chevauchent, et une même adresse
appartiendrait à deux réseaux. ipaddress.ip_network("192.168.5.64/27").overlaps(
ipaddress.ip_network("192.168.5.0/25")) renvoie True.
Correction possible : serveurs en 192.168.5.192/27, après les invités (.128 à .191).
```
"""

M2_L2 = r"""
## Le problème : trop peu d'adresses IPv4

IPv4 offre 2^32, soit environ 4,3 milliards d'adresses, et une partie est réservée à des usages spéciaux. C'est beaucoup moins que le nombre d'appareils connectés. Deux solutions ont été adoptées : **IPv6** (leçon suivante) et, en attendant, les **adresses privées** combinées à la **traduction d'adresses (NAT)**.

## Les adresses privées

La RFC 1918 réserve trois plages **privées**, que chacun peut utiliser librement dans son réseau interne. Elles ne sont **pas routées sur Internet** : des milliers d'entreprises utilisent `192.168.1.0/24` en même temps sans conflit, car ces adresses ne sortent jamais telles quelles.

| Plage privée | Préfixe | Nombre d'adresses |
|---|---|---|
| 10.0.0.0 – 10.255.255.255 | 10.0.0.0/8 | 16 777 216 |
| 172.16.0.0 – 172.31.255.255 | 172.16.0.0/12 | 1 048 576 |
| 192.168.0.0 – 192.168.255.255 | 192.168.0.0/16 | 65 536 |

```python
import ipaddress

for texte in ["10.0.0.0/8", "172.16.0.0/12", "192.168.0.0/16"]:
    r = ipaddress.ip_network(texte)
    print(f"{texte:<15} {r[0]} - {r[-1]}  ({r.num_addresses:,} adresses)".replace(",", " "))
```

```text
10.0.0.0/8      10.0.0.0 - 10.255.255.255  (16 777 216 adresses)
172.16.0.0/12   172.16.0.0 - 172.31.255.255  (1 048 576 adresses)
192.168.0.0/16  192.168.0.0 - 192.168.255.255  (65 536 adresses)
```

> Piège classique : `172.32.0.1` n'est **pas** une adresse privée. La plage s'arrête à `172.31.255.255`.

## Les autres adresses spéciales

| Plage | Usage |
|---|---|
| 127.0.0.0/8 | **bouclage** (*loopback*) : la machine elle-même, `127.0.0.1` |
| 169.254.0.0/16 | **lien local** : adresse que se donne une machine qui n'a pas obtenu de configuration (DHCP absent) |
| 100.64.0.0/10 | espace partagé des opérateurs (NAT à grande échelle, dit CGNAT) |
| 0.0.0.0/8 | « cette machine » ; `0.0.0.0` signifie aussi « toutes les interfaces » pour un serveur |
| 224.0.0.0/4 | **multicast** (diffusion à un groupe) |
| 255.255.255.255 | broadcast limité au réseau local |
| 192.0.2.0/24, 198.51.100.0/24, 203.0.113.0/24 | **documentation** : à utiliser dans les exemples, comme dans ce cours |

Le module `ipaddress` connaît ces plages grâce au registre des adresses spéciales de l'IANA :

```python
import ipaddress

for texte in ["10.20.30.40", "172.32.0.1", "127.0.0.1", "169.254.12.7",
              "100.64.0.1", "224.0.0.251", "203.0.113.5"]:
    a = ipaddress.ip_address(texte)
    print(f"{texte:<13} privée={a.is_private!s:<5} globale={a.is_global!s:<5} "
          f"bouclage={a.is_loopback!s:<5} lien_local={a.is_link_local!s:<5} multicast={a.is_multicast}")
```

```text
10.20.30.40   privée=True  globale=False bouclage=False lien_local=False multicast=False
172.32.0.1    privée=False globale=True  bouclage=False lien_local=False multicast=False
127.0.0.1     privée=True  globale=False bouclage=True  lien_local=False multicast=False
169.254.12.7  privée=True  globale=False bouclage=False lien_local=True  multicast=False
100.64.0.1    privée=False globale=False bouclage=False lien_local=False multicast=False
224.0.0.251   privée=False globale=True  bouclage=False lien_local=False multicast=True
203.0.113.5   privée=True  globale=False bouclage=False lien_local=False multicast=False
```

Lisez ce résultat avec attention :

- `is_private` est plus large que la RFC 1918 : Python l'applique à toutes les plages que l'IANA déclare non routables sur Internet, y compris le bouclage, le lien local et les plages de documentation (d'où `True` pour `203.0.113.5`).
- `172.32.0.1` n'est pas privée : c'est une adresse publique ordinaire. Elle apparaît ici avec `globale=True`.
- `100.64.0.1` n'est ni privée ni globale : c'est l'espace propre aux opérateurs.

## La traduction d'adresses (NAT)

Une machine en `192.168.1.20` ne peut pas recevoir de réponse d'Internet avec cette adresse privée. Le routeur (votre box, le pare-feu de l'entreprise) applique donc la **NAT** (*Network Address Translation*) : il remplace l'adresse source privée par **son adresse publique** à la sortie, et fait l'inverse au retour.

Comme plusieurs machines internes partagent la même adresse publique, le routeur modifie aussi le **port source** pour distinguer les connexions. Cette variante s'appelle **PAT** (*Port Address Translation*), NAPT ou « masquerade » sous Linux. C'est elle qu'utilisent toutes les box. Le routeur tient une **table de traduction** :

```python
IP_PUBLIQUE = "203.0.113.7"   # adresse de documentation
table_nat = {}
prochain_port = 40000

def sortie(ip_src, port_src, destination):
    global prochain_port
    cle = (ip_src, port_src)
    if cle not in table_nat:
        table_nat[cle] = prochain_port
        prochain_port += 1
    print(f"Sortie : {ip_src}:{port_src} -> {destination}  devient  {IP_PUBLIQUE}:{table_nat[cle]} -> {destination}")

def retour(port_public, origine):
    for (ip, port), p in table_nat.items():
        if p == port_public:
            print(f"Retour : {origine} -> {IP_PUBLIQUE}:{port_public}  devient  {origine} -> {ip}:{port}")
            return
    print(f"Retour : {origine} -> {IP_PUBLIQUE}:{port_public}  rejeté (aucune entrée)")

sortie("192.168.1.20", 51000, "198.51.100.80:443")
sortie("192.168.1.31", 51000, "198.51.100.80:443")
retour(40001, "198.51.100.80:443")
retour(40009, "198.51.100.99:443")
```

```text
Sortie : 192.168.1.20:51000 -> 198.51.100.80:443  devient  203.0.113.7:40000 -> 198.51.100.80:443
Sortie : 192.168.1.31:51000 -> 198.51.100.80:443  devient  203.0.113.7:40001 -> 198.51.100.80:443
Retour : 198.51.100.80:443 -> 203.0.113.7:40001  devient  198.51.100.80:443 -> 192.168.1.31:51000
Retour : 198.51.100.99:443 -> 203.0.113.7:40009  rejeté (aucune entrée)
```

Les deux postes utilisent le même port source 51000 : sans changement de port, le routeur ne saurait pas à qui renvoyer la réponse. Le dernier paquet, qui ne correspond à aucune connexion ouverte depuis l'intérieur, est rejeté.

## Ouvrir un service : la redirection de port

Par défaut, une connexion qui arrive de l'extérieur ne correspond à aucune entrée de la table : le routeur ne sait pas à quelle machine interne l'envoyer. Pour publier un serveur interne (par exemple un serveur web en `192.168.1.50`), on configure une **redirection de port** (*port forwarding*, ou NAT de destination) : « tout ce qui arrive sur le port 443 de l'adresse publique part vers `192.168.1.50:443` ».

> La NAT n'est **pas** un pare-feu. Elle bloque de fait les connexions entrantes non sollicitées, mais ce n'est qu'un effet secondaire : une redirection mal pensée expose directement une machine. Le filtrage se fait avec un vrai pare-feu (module 5).

## Les limites de la NAT

- Elle casse le principe « chaque machine joignable par son adresse » : héberger un service ou établir une communication directe entre deux machines derrière des NAT demande des techniques supplémentaires.
- Certains opérateurs appliquent une NAT supplémentaire chez eux (CGNAT, plage 100.64.0.0/10) : l'abonné n'a alors même pas d'adresse publique à lui, et la redirection de port sur sa box ne suffit plus.
- La table de traduction a une taille limitée et des délais d'expiration.

C'est l'une des raisons du déploiement d'IPv6, qui rend la NAT inutile pour économiser des adresses.

## À retenir

- Plages privées (RFC 1918) : **10.0.0.0/8**, **172.16.0.0/12**, **192.168.0.0/16** ; non routées sur Internet.
- 127.0.0.0/8 = bouclage ; 169.254.0.0/16 = lien local (souvent signe d'un DHCP injoignable).
- 192.0.2.0/24, 198.51.100.0/24 et 203.0.113.0/24 sont réservées à la documentation.
- La **NAT/PAT** remplace l'adresse et le port source privés par l'adresse publique du routeur.
- Une **redirection de port** publie un service interne ; la NAT ne remplace pas un pare-feu.

## Exercices

### Exercice 1 — Privée ou publique ?

Classez : `172.15.4.1`, `172.20.4.1`, `192.168.255.254`, `10.255.0.1`, `192.169.0.1`. Vérifiez avec la RFC 1918 (et non `is_private`, plus large).

```solution-python
import ipaddress

rfc1918 = [ipaddress.ip_network(t) for t in ("10.0.0.0/8", "172.16.0.0/12", "192.168.0.0/16")]
for texte in ["172.15.4.1", "172.20.4.1", "192.168.255.254", "10.255.0.1", "192.169.0.1"]:
    adresse = ipaddress.ip_address(texte)
    privee = any(adresse in reseau for reseau in rfc1918)
    print(texte, "privée" if privee else "publique")
```

```text
172.15.4.1 publique
172.20.4.1 privée
192.168.255.254 privée
10.255.0.1 privée
192.169.0.1 publique
```

### Exercice 2 — Diagnostic express

Un PC affiche l'adresse `169.254.83.12/16` et n'accède à rien. Que s'est-il probablement passé ?

```solution-text
L'adresse appartient à 169.254.0.0/16 (lien local). Le PC est configuré pour obtenir son
adresse automatiquement (DHCP), mais aucun serveur DHCP n'a répondu : il s'est attribué
lui-même une adresse de lien local, qui ne permet de joindre que les voisins dans le même cas.
Pistes : câble ou Wi-Fi déconnecté, mauvais VLAN, serveur DHCP arrêté ou plage épuisée.
```

### Exercice 3 — Table de traduction

Deux postes internes `192.168.0.10:50500` et `192.168.0.11:50500` se connectent au même serveur `198.51.100.20:443`. Le routeur a l'adresse publique `203.0.113.50` et attribue les ports à partir de 61000. Écrivez les deux entrées de la table et dites ce que voit le serveur.

```solution-text
Table de traduction :
- 192.168.0.10:50500 <-> 203.0.113.50:61000
- 192.168.0.11:50500 <-> 203.0.113.50:61001
Le serveur voit deux connexions provenant de la même adresse 203.0.113.50, avec deux
ports sources différents (61000 et 61001). Il ignore tout des adresses privées.
```
"""

M2_L3 = r"""
## Pourquoi IPv6 ?

**IPv6** est la nouvelle version du protocole IP, conçue pour remplacer IPv4. Sa principale différence : des adresses de **128 bits** au lieu de 32, ce qui donne 2^128 adresses, un nombre si grand qu'on n'a plus besoin d'économiser.

```python
print(f"IPv4 : 2**32  = {2 ** 32:,}".replace(",", " "))
print(f"IPv6 : 2**128 = {2 ** 128:.3e}")
print(f"Adresses dans un seul /64 : 2**64 = {2 ** 64:,}".replace(",", " "))
```

```text
IPv4 : 2**32  = 4 294 967 296
IPv6 : 2**128 = 3.403e+38
Adresses dans un seul /64 : 2**64 = 18 446 744 073 709 551 616
```

IPv4 et IPv6 ne sont pas compatibles directement : un paquet IPv6 ne peut pas être lu par une machine qui ne parle qu'IPv4. Aujourd'hui, la plupart des réseaux fonctionnent en **double pile** (*dual stack*) : chaque machine a une adresse IPv4 **et** une ou plusieurs adresses IPv6, et utilise l'une ou l'autre selon ce que permet la destination.

## L'écriture des adresses IPv6

Une adresse IPv6 s'écrit en **8 groupes de 4 chiffres hexadécimaux** (16 bits chacun), séparés par `:` :

`2001:0db8:0000:0000:0000:ff00:0042:8329`

Deux règles permettent de l'abréger :

1. Dans chaque groupe, on supprime les **zéros de tête** : `0db8` → `db8`, `0042` → `42`, `0000` → `0`.
2. Une **seule** suite de groupes nuls consécutifs peut être remplacée par `::`.

On obtient `2001:db8::ff00:42:8329`. On ne peut utiliser `::` qu'une fois, sinon on ne saurait pas combien de zéros chaque `::` représente. L'usage recommandé est d'écrire en minuscules et de compresser la plus longue suite de zéros.

```python
import ipaddress

for texte in ["2001:0db8:0000:0000:0000:ff00:0042:8329", "2001:DB8:0:0:1:0:0:1", "::1"]:
    a = ipaddress.ip_address(texte)
    print(f"{texte:<41} compressée : {a.compressed:<22} complète : {a.exploded}")
```

```text
2001:0db8:0000:0000:0000:ff00:0042:8329   compressée : 2001:db8::ff00:42:8329 complète : 2001:0db8:0000:0000:0000:ff00:0042:8329
2001:DB8:0:0:1:0:0:1                      compressée : 2001:db8::1:0:0:1      complète : 2001:0db8:0000:0000:0001:0000:0000:0001
::1                                       compressée : ::1                    complète : 0000:0000:0000:0000:0000:0000:0000:0001
```

Dans `2001:db8:0:0:1:0:0:1`, il y a deux suites de deux zéros : Python compresse la première (à égalité de longueur, on choisit la première).

> Dans une URL, une adresse IPv6 s'écrit entre crochets pour ne pas confondre ses `:` avec le port : `https://[2001:db8::10]:8443/`.

## Préfixes et sous-réseaux

IPv6 utilise la même notation CIDR. La règle d'usage est simple : **un réseau local = un /64**. Les 64 premiers bits identifient le réseau, les 64 derniers l'interface. Un opérateur attribue souvent à un client un bloc plus large (un /56 ou un /48, selon les opérateurs), que celui-ci découpe en /64.

```python
import ipaddress

site = ipaddress.ip_network("2001:db8:abcd::/48")
lans = site.subnets(new_prefix=64)
print("Nombre de /64 dans le /48 :", 2 ** (64 - 48))
for _ in range(3):
    print(next(lans))
print("Le 2001:db8:abcd:12::/64 est dans le site :",
      ipaddress.ip_network("2001:db8:abcd:12::/64").subnet_of(site))
```

```text
Nombre de /64 dans le /48 : 65536
2001:db8:abcd::/64
2001:db8:abcd:1::/64
2001:db8:abcd:2::/64
Le 2001:db8:abcd:12::/64 est dans le site : True
```

Plus besoin de VLSM ni de calculs serrés : chaque segment reçoit un /64, et il en reste énormément.

## Les types d'adresses IPv6

| Préfixe | Type | Rôle |
|---|---|---|
| `::1/128` | bouclage | la machine elle-même (équivalent de 127.0.0.1) |
| `fe80::/10` | **lien local** | présente sur **chaque** interface IPv6, valable uniquement sur le lien |
| `fc00::/7` (en pratique `fd00::/8`) | **ULA**, unique locale | usage interne, proche de l'esprit des adresses privées |
| `2000::/3` | **globale unicast** | adresses publiques routées sur Internet |
| `ff00::/8` | **multicast** | groupes de machines |
| `2001:db8::/32` | documentation | exemples, comme dans ce cours |

Il n'y a **pas de broadcast** en IPv6 : il est remplacé par le multicast (par exemple `ff02::1`, « tous les nœuds du lien »).

```python
import ipaddress

for texte in ["::1", "fe80::1c2b:3aff:fe4d:5e6f", "fd12:3456:789a::10", "ff02::1", "2001:db8::10"]:
    a = ipaddress.ip_address(texte)
    print(f"{texte:<27} bouclage={a.is_loopback!s:<5} lien_local={a.is_link_local!s:<5} "
          f"multicast={a.is_multicast!s:<5} privée={a.is_private}")
```

```text
::1                         bouclage=True  lien_local=False multicast=False privée=True
fe80::1c2b:3aff:fe4d:5e6f   bouclage=False lien_local=True  multicast=False privée=True
fd12:3456:789a::10          bouclage=False lien_local=False multicast=False privée=True
ff02::1                     bouclage=False lien_local=False multicast=True  privée=False
2001:db8::10                bouclage=False lien_local=False multicast=False privée=True
```

Une interface IPv6 a donc **plusieurs adresses** en même temps : au moins une adresse de lien local, souvent une ou plusieurs adresses globales. C'est normal.

## Comment une machine obtient son adresse IPv6

- **SLAAC** (*Stateless Address Autoconfiguration*) : le routeur annonce régulièrement le préfixe du réseau (par exemple `2001:db8:abcd:12::/64`) dans des messages **RA** (*Router Advertisement*) ; chaque machine construit elle-même la partie interface de son adresse. Les systèmes récents utilisent des identifiants aléatoires ou temporaires pour protéger la vie privée.
- **DHCPv6** : un serveur attribue les adresses, comme en IPv4.
- **Configuration manuelle** : pour les serveurs et routeurs.

La passerelle par défaut est apprise grâce aux mêmes annonces RA ; elle est généralement désignée par son adresse de lien local.

## NDP remplace ARP

En IPv4, ARP (module 3) trouve l'adresse MAC qui correspond à une adresse IP. En IPv6, ce rôle est tenu par **NDP** (*Neighbor Discovery Protocol*), qui s'appuie sur des messages **ICMPv6** : *Neighbor Solicitation* (« qui a cette adresse ? ») et *Neighbor Advertisement* (« c'est moi »). NDP gère aussi la découverte des routeurs (RA) et la détection d'adresses en double.

> Conséquence pratique : en IPv6, bloquer tout ICMPv6 sur un pare-feu casse le réseau. Il faut au minimum laisser passer les messages NDP et ceux qui signalent qu'un paquet est trop gros.

## À retenir

- Une adresse IPv6 fait **128 bits**, 8 groupes hexadécimaux ; zéros de tête supprimés et un seul `::`.
- Un réseau local IPv6 est un **/64** ; un site reçoit un bloc plus large à découper.
- Types principaux : `::1` bouclage, `fe80::/10` lien local, `fd00::/8` ULA, `2000::/3` global, `ff00::/8` multicast.
- Pas de broadcast en IPv6 ; **NDP** (ICMPv6) remplace ARP.
- Adresses obtenues par **SLAAC**, DHCPv6 ou configuration manuelle ; la double pile est la norme.

## Exercices

### Exercice 1 — Compresser

Écrivez sous forme compressée : `2001:0db8:0000:0042:0000:0000:0000:0001` et `fe80:0000:0000:0000:0a00:27ff:fe00:0005`. Vérifiez avec `ipaddress`.

```solution-python
import ipaddress

# 1) zéros de tête : 2001:db8:0:42:0:0:0:1 ; la plus longue suite de zéros (3 groupes) devient ::
# 2) fe80:0:0:0:a00:27ff:fe00:5 ; les 3 groupes nuls deviennent ::
for texte in ["2001:0db8:0000:0042:0000:0000:0000:0001", "fe80:0000:0000:0000:0a00:27ff:fe00:0005"]:
    print(ipaddress.ip_address(texte).compressed)
```

```text
2001:db8:0:42::1
fe80::a00:27ff:fe00:5
```

### Exercice 2 — Développer

Écrivez en entier (8 groupes de 4 chiffres) l'adresse `2001:db8::8:800:200c:417a`.

```solution-text
Il y a 6 groupes écrits (2001, db8, 8, 800, 200c, 417a) : le :: remplace donc 8 - 6 = 2 groupes nuls.
2001:0db8:0000:0000:0008:0800:200c:417a
Vérification : ipaddress.ip_address("2001:db8::8:800:200c:417a").exploded
```

### Exercice 3 — Plan IPv6

Une entreprise a reçu `2001:db8:cafe::/48`. Elle veut un /64 par service, numéroté comme ses VLAN : 10 (personnel), 20 (serveurs), 30 (invités). Proposez les préfixes.

```solution-python
import ipaddress

site = ipaddress.ip_network("2001:db8:cafe::/48")
for vlan, nom in [(10, "personnel"), (20, "serveurs"), (30, "invités")]:
    # Le 4e groupe numérote le /64 ; on y recopie les chiffres du VLAN. Lus en hexadécimal,
    # « 10 » vaut 16, mais seule compte la lisibilité pour les administrateurs.
    lan = ipaddress.ip_network(f"2001:db8:cafe:{vlan}::/64")
    print(vlan, nom, lan, lan.subnet_of(site))
```

```text
10 personnel 2001:db8:cafe:10::/64 True
20 serveurs 2001:db8:cafe:20::/64 True
30 invités 2001:db8:cafe:30::/64 True
```
"""

# ---------------------------------------------------------------------------
# Quiz : (kind, prompt, code, [options], [indices des bonnes réponses], explication)
# ---------------------------------------------------------------------------
QUIZ_M1 = [
    ("single", "À quelle couche du modèle OSI travaille un routeur pour acheminer les paquets ?", None,
     ["Couche 1 (physique)", "Couche 2 (liaison)", "Couche 3 (réseau)", "Couche 7 (application)"], [2],
     "Le routeur relie des réseaux différents en lisant l'adresse IP de destination, information de la couche 3 (réseau)."),
    ("single", "Combien de couches compte le modèle TCP/IP tel que présenté dans ce cours ?", None,
     ["4", "5", "7", "3"], [0],
     "Accès réseau, Internet, transport et application : quatre couches. Le modèle OSI, lui, en compte sept."),
    ("single", "Comment appelle-t-on l'unité de données de la couche 2 ?", None,
     ["Le segment", "Le paquet", "Le datagramme", "La trame"], [3],
     "La couche liaison (Ethernet, Wi-Fi) manipule des trames, avec adresses MAC source et destination. Le paquet est l'unité de la couche 3, le segment celle de TCP."),
    ("multiple", "Quelles affirmations sur l'encapsulation sont exactes ?", None,
     ["Chaque couche ajoute son en-tête aux données de la couche supérieure",
      "Le paquet IP est transporté dans les données de la trame",
      "La trame est transportée à l'intérieur du segment TCP",
      "À la réception, chaque couche retire l'en-tête qui la concerne"], [0, 1, 3],
     "L'encapsulation va du haut vers le bas : segment dans le paquet, paquet dans la trame. C'est donc l'inverse de la 3e proposition. La réception fait le chemin inverse."),
    ("single", "Que fait un commutateur lorsqu'il reçoit une trame dont la MAC de destination est absente de sa table ?", None,
     ["Il la jette", "Il l'envoie sur tous les ports sauf celui d'arrivée", "Il la renvoie à l'expéditeur", "Il demande l'adresse au routeur"], [1],
     "Destination inconnue : le commutateur inonde (flooding) la trame sur tous les autres ports. Quand la machine répondra, il apprendra son port grâce à la MAC source."),
    ("true_false", "L'adresse ff:ff:ff:ff:ff:ff est l'adresse de diffusion Ethernet : la trame est reçue par toutes les machines du réseau local.", None,
     ["Vrai", "Faux"], [0],
     "Tous les bits à 1 désignent le broadcast. La trame est inondée par les commutateurs dans tout le domaine de diffusion (le VLAN)."),
    ("single", "Quelle est l'adresse réseau de 192.168.50.77/27 ?", None,
     ["192.168.50.0", "192.168.50.64", "192.168.50.77", "192.168.50.96"], [1],
     "Un /27 forme des blocs de 32 adresses : 0, 32, 64, 96… 77 est dans le bloc 64–95, donc le réseau est 192.168.50.64 (ipaddress le confirme)."),
    ("single", "Combien d'hôtes utilisables contient un réseau /26 ?", None,
     ["64", "126", "30", "62"], [3],
     "Un /26 laisse 6 bits d'hôte : 2^6 = 64 adresses, moins l'adresse réseau et le broadcast, soit 62 hôtes."),
    ("single", "Quel masque décimal correspond à /20 ?", None,
     ["255.255.255.0", "255.255.248.0", "255.255.240.0", "255.240.0.0"], [2],
     "20 bits à 1 : deux octets pleins (16 bits) puis 4 bits à 1 dans le 3e octet, 11110000 = 240. Le masque est 255.255.240.0."),
    ("single", "Les adresses 10.0.4.200/23 et 10.0.5.10/23 sont-elles dans le même réseau ?", None,
     ["Non, le troisième octet diffère", "Oui, toutes deux dans 10.0.4.0/23",
      "Oui, toutes deux dans 10.0.0.0/8 seulement", "Impossible à dire sans la passerelle"], [1],
     "Un /23 couvre deux valeurs consécutives du 3e octet, ici 4 et 5 : le réseau 10.0.4.0/23 va de 10.0.4.0 à 10.0.5.255. Les deux adresses y sont."),
]

QUIZ_M2 = [
    ("single", "On découpe 192.168.10.0/24 en sous-réseaux /26. Combien en obtient-on ?", None,
     ["8", "64", "2", "4"], [3],
     "On passe de /24 à /26 : 2 bits empruntés, donc 2^2 = 4 sous-réseaux de 64 adresses (.0, .64, .128, .192)."),
    ("single", "À quel sous-réseau appartient 192.168.10.150/26 ?", None,
     ["192.168.10.0/26", "192.168.10.64/26", "192.168.10.128/26", "192.168.10.192/26"], [2],
     "Blocs de 64 : 128 ≤ 150 ≤ 191. Le sous-réseau est 192.168.10.128/26, de broadcast 192.168.10.191."),
    ("single", "Quel est le plus petit préfixe IPv4 permettant d'accueillir 50 machines ?", None,
     ["/27", "/26", "/25", "/28"], [1],
     "Un /27 n'offre que 30 hôtes ; un /26 en offre 62 (2^6 − 2), ce qui suffit. Un /25 conviendrait aussi mais gaspillerait des adresses."),
    ("multiple", "Quelles adresses sont privées au sens de la RFC 1918 ?", None,
     ["172.20.4.1", "172.32.0.1", "10.255.0.1", "192.168.0.254"], [0, 2, 3],
     "Les plages privées sont 10.0.0.0/8, 172.16.0.0/12 (de 172.16 à 172.31) et 192.168.0.0/16. 172.32.0.1 est hors de la plage 172.16.0.0/12 : c'est une adresse publique."),
    ("single", "Un PC a pour adresse 169.254.83.12. Quelle est la cause la plus probable ?", None,
     ["Il n'a reçu aucune réponse d'un serveur DHCP", "Il est directement connecté à Internet",
      "Il utilise IPv6", "Il est configuré en adresse de bouclage"], [0],
     "169.254.0.0/16 est la plage de lien local : le système se l'attribue lui-même quand la configuration automatique (DHCP) a échoué."),
    ("single", "Pourquoi la PAT modifie-t-elle aussi le port source des connexions sortantes ?", None,
     ["Pour chiffrer la connexion", "Pour distinguer les connexions de plusieurs machines qui partagent la même adresse publique",
      "Parce que les ports privés sont interdits sur Internet", "Pour accélérer le routage"], [1],
     "Toutes les machines internes sortent avec la même adresse publique. Le port public différent permet au routeur de retrouver, au retour, la bonne machine interne."),
    ("true_false", "La NAT remplace un pare-feu : une fois activée, aucun filtrage supplémentaire n'est utile.", None,
     ["Vrai", "Faux"], [1],
     "La NAT bloque par effet de bord les connexions entrantes non sollicitées, mais ne filtre rien volontairement. Une redirection de port expose une machine : il faut un vrai pare-feu."),
    ("single", "Quelle est la forme compressée de 2001:0db8:0000:0000:0000:0000:0000:0001 ?", None,
     ["2001:db8::1", "2001:db8:0:1", "2001::db8::1", "2001:db8:::1"], [0],
     "On supprime les zéros de tête (0db8 → db8) et on remplace la suite de groupes nuls par un seul ::. Deux :: sont interdits car ambigus."),
    ("single", "Quelle taille de préfixe utilise-t-on normalement pour un réseau local IPv6 ?", None,
     ["/24", "/48", "/64", "/128"], [2],
     "Un réseau local IPv6 est un /64 : 64 bits pour le réseau, 64 bits pour l'identifiant d'interface (nécessaire à SLAAC). Le /48 est un bloc de site à découper."),
    ("multiple", "Quelles affirmations sur IPv6 sont exactes ?", None,
     ["Il n'existe pas d'adresse de broadcast", "NDP (ICMPv6) remplace ARP",
      "Chaque interface n'a qu'une seule adresse IPv6", "Les adresses fe80::/10 sont valables seulement sur le lien local"], [0, 1, 3],
     "IPv6 remplace le broadcast par le multicast et ARP par NDP. Une interface possède au moins une adresse de lien local (fe80::/10) et souvent une ou plusieurs adresses globales : elle a donc plusieurs adresses."),
]

MODULES = [
    {
        "position": 1,
        "title": "Les fondations : modèles, Ethernet et IPv4",
        "description": "Modèles OSI et TCP/IP, encapsulation, Ethernet et adresses MAC, adressage IPv4 et masques.",
        "status": "published",
        "lessons": [
            ("modeles-osi-tcp-ip", "Les modèles OSI et TCP/IP",
             "Réseaux, protocoles, couches et encapsulation.", M1_L1, 30),
            ("ethernet-adresses-mac", "Ethernet et adresses MAC",
             "Trames, adresses MAC, commutateurs, domaines de diffusion et VLAN.", M1_L2, 35),
            ("adressage-ipv4", "L'adressage IPv4",
             "Adresses, masques, notation CIDR, réseau, broadcast et nombre d'hôtes.", M1_L3, 40),
        ],
        "quiz": ("Quiz — Les fondations", QUIZ_M1),
    },
    {
        "position": 2,
        "title": "Maîtriser l'adressage IP",
        "description": "Sous-réseaux et VLSM, adresses privées et NAT, premiers pas en IPv6.",
        "status": "published",
        "lessons": [
            ("sous-reseaux-vlsm", "Découper en sous-réseaux",
             "Subnetting, taille des blocs, VLSM, chevauchements et agrégation.", M2_L1, 40),
            ("adresses-privees-nat", "Adresses privées et NAT",
             "RFC 1918, adresses spéciales, NAT/PAT et redirection de port.", M2_L2, 30),
            ("ipv6-bases", "Les bases d'IPv6",
             "Écriture des adresses, préfixes /64, types d'adresses, SLAAC et NDP.", M2_L3, 35),
        ],
        "quiz": ("Quiz — Maîtriser l'adressage IP", QUIZ_M2),
    },
    {
        "position": 3,
        "title": "Acheminer les paquets",
        "description": "ARP, routage et passerelle par défaut, configuration automatique avec DHCP et résolution de noms avec DNS.",
        "status": "published",
        "lessons": [
            ("arp", "ARP : de l'adresse IP à l'adresse MAC",
             "Requête et réponse ARP, cache, décision local ou distant.", _m35.M3_L1, 35),
            ("routage-passerelle", "Routage et passerelle par défaut",
             "Table de routage, préfixe le plus long, route par défaut, TTL.", _m35.M3_L2, 40),
            ("dhcp-dns", "DHCP et DNS",
             "Obtenir une configuration automatiquement et traduire les noms en adresses.", _m35.M3_L3, 40),
        ],
        "quiz": ("Quiz — Acheminer les paquets", _m35.QUIZ_M3),
    },
    {
        "position": 4,
        "title": "Transport et applications",
        "description": "TCP, UDP et ports, HTTP et HTTPS avec TLS, réseaux Wi-Fi.",
        "status": "published",
        "lessons": [
            ("tcp-udp-ports", "TCP, UDP et les ports",
             "Connexion TCP, datagrammes UDP, ports et sockets en Python.", _m35.M4_L1, 40),
            ("http-https-tls", "HTTP, HTTPS et TLS",
             "Requêtes et réponses HTTP, chiffrement et certificats.", _m35.M4_L2, 35),
            ("wifi", "Les réseaux Wi-Fi",
             "Normes, bandes et canaux, SSID, sécurité WPA2 et WPA3.", _m35.M4_L3, 25),
        ],
        "quiz": ("Quiz — Transport et applications", _m35.QUIZ_M4),
    },
    {
        "position": 5,
        "title": "Diagnostiquer et sécuriser",
        "description": "Outils et méthode de dépannage, sécurité réseau de base, mini-projet de synthèse.",
        "status": "published",
        "lessons": [
            ("outils-diagnostic", "Outils et méthode de diagnostic",
             "ping, traceroute, ip, ss, nslookup, dig et dépannage couche par couche.", _m35.M5_L1, 40),
            ("securite-reseau", "Sécurité réseau de base",
             "Pare-feu, segmentation, VPN et bonnes pratiques.", _m35.M5_L2, 35),
            ("mini-projet-pme", "Mini-projet : réseau d'une petite entreprise",
             "Plan d'adressage complet puis diagnostic d'une panne.", _m35.M5_L3, 40),
        ],
        "quiz": ("Quiz — Diagnostiquer et sécuriser", _m35.QUIZ_M5),
    },
]
