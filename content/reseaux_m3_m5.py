"""Modules 3 à 5 de « Réseaux informatiques » (importé par content/reseaux.py).

Les sorties de commandes réseau (ip, ping, traceroute, dig, nslookup, ss…) sont des exemples
illustratifs, jamais des mesures : elles utilisent des adresses privées de réseau local ou des
adresses de documentation (192.0.2.0/24, 198.51.100.0/24, 203.0.113.0/24, 2001:db8::/32) et le
domaine example.com. Les blocs ```python suivis d'un ```text ont été exécutés.
"""

# ---------------------------------------------------------------------------
# Module 3 — Acheminer les paquets
# ---------------------------------------------------------------------------
M3_L1 = r"""
## Le problème : deux adresses pour une seule machine

Pour envoyer un paquet à `192.168.1.30`, votre ordinateur connaît l'adresse IP de destination. Mais sur le réseau local, le paquet voyage dans une **trame Ethernet** (ou Wi-Fi), qui exige une **adresse MAC** de destination. Comment trouver la MAC qui correspond à une IP ?

C'est le rôle d'**ARP** (*Address Resolution Protocol*). Il fait le lien entre la couche 3 (IP) et la couche 2 (MAC), uniquement **à l'intérieur d'un réseau local** et uniquement en IPv4 (IPv6 utilise NDP, vu au module 2).

## Requête et réponse ARP

L'échange se déroule en deux temps :

1. **Requête ARP**, envoyée en **broadcast** (`ff:ff:ff:ff:ff:ff`) à tout le réseau local : « Qui a l'adresse 192.168.1.30 ? Répondez à 192.168.1.20. »
2. **Réponse ARP**, envoyée en **unicast** par la seule machine concernée : « 192.168.1.30, c'est moi, ma MAC est 02:00:00:00:00:1e. »

Voici comment un outil de capture comme `tcpdump` peut présenter cet échange. Il s'agit d'un **exemple illustratif** (adresses MAC fictives), pas d'une capture réelle :

```text
ARP, Request who-has 192.168.1.30 tell 192.168.1.20, length 28
ARP, Reply 192.168.1.30 is-at 02:00:00:00:00:1e, length 28
```

Toutes les machines du réseau reçoivent la requête, mais seule la machine `192.168.1.30` répond. Au passage, elle note la correspondance de l'émetteur (`192.168.1.20` → sa MAC), puisqu'il est probable qu'elle doive lui répondre.

## Le cache ARP

Pour ne pas refaire une requête à chaque paquet, chaque machine garde les correspondances récentes dans un **cache ARP** (on dit aussi table des voisins). Les entrées expirent au bout de quelques minutes si elles ne servent plus, ce qui permet de suivre les changements (une carte réseau remplacée, une adresse réattribuée).

Sous Linux, la commande `ip neigh` affiche ce cache ; sous Windows, `arp -a`. Exemple illustratif :

```bash
ip neigh
```

```text
192.168.1.1 dev eth0 lladdr 02:00:00:00:00:01 REACHABLE
192.168.1.30 dev eth0 lladdr 02:00:00:00:00:1e STALE
192.168.1.45 dev eth0 FAILED
```

- `REACHABLE` : correspondance confirmée récemment ;
- `STALE` : correspondance connue mais ancienne, elle sera revérifiée à la prochaine utilisation ;
- `FAILED` : personne n'a répondu à la requête ARP (machine éteinte, mauvaise adresse, problème de câble ou de VLAN).

## Local ou distant : la décision de l'émetteur

Avant d'envoyer un paquet, une machine se pose **toujours** la même question : « la destination est-elle dans **mon** réseau ? » Elle compare l'adresse de destination à son propre réseau (son adresse et son masque, module 1).

- **Destination locale** : elle fait une requête ARP pour la destination elle-même et lui envoie la trame directement.
- **Destination distante** : elle envoie la trame à sa **passerelle par défaut** (le routeur), donc elle fait une requête ARP pour l'adresse IP **de la passerelle**. L'adresse IP de destination du paquet, elle, reste celle du serveur lointain.

```python
import ipaddress

ma_config = ipaddress.ip_interface("192.168.1.20/24")
passerelle = ipaddress.ip_address("192.168.1.1")

def prochain_saut(destination):
    dst = ipaddress.ip_address(destination)
    if dst == ma_config.network.broadcast_address:
        return f"{destination:<14} broadcast -> trame de diffusion, pas d'ARP"
    if dst in ma_config.network:
        return f"{destination:<14} locale   -> ARP pour {dst}"
    return f"{destination:<14} distante -> ARP pour la passerelle {passerelle}"

for d in ["192.168.1.30", "192.168.2.30", "203.0.113.10", "192.168.1.255"]:
    print(prochain_saut(d))
```

```text
192.168.1.30   locale   -> ARP pour 192.168.1.30
192.168.2.30   distante -> ARP pour la passerelle 192.168.1.1
203.0.113.10   distante -> ARP pour la passerelle 192.168.1.1
192.168.1.255  broadcast -> trame de diffusion, pas d'ARP
```

Remarquez `192.168.2.30` : elle ressemble à une adresse voisine, mais avec un /24 elle appartient à un autre réseau. Le paquet part donc vers la passerelle. Quant à `192.168.1.255`, c'est le broadcast du réseau : il part directement dans une trame de diffusion (`ff:ff:ff:ff:ff:ff`), sans requête ARP.

> C'est ici que se cachent beaucoup de pannes : un **masque erroné** fait croire à la machine qu'une destination est locale (elle fait des requêtes ARP sans réponse) ou distante (elle passe inutilement par le routeur).

## Ce qui change et ce qui ne change pas

Quand un paquet passe par un routeur :

| En-tête | Pendant tout le trajet |
|---|---|
| IP source et IP destination | **inchangées** (sauf NAT) |
| MAC source et MAC destination | **réécrites à chaque saut** : chaque routeur crée une nouvelle trame pour le lien suivant |

Les adresses IP décrivent le voyage de bout en bout ; les adresses MAC décrivent seulement l'étape en cours, sur un lien local.

## ARP gratuit et conflits d'adresses

Une machine qui obtient une adresse envoie souvent un **ARP gratuit** (*gratuitous ARP*) : une annonce de sa propre correspondance, sans que personne ne l'ait demandée. Cela sert à mettre à jour les caches des voisins et à détecter un **conflit** : si une autre machine répond qu'elle possède déjà cette adresse, le système signale qu'une adresse IP est en double sur le réseau.

## Un point faible : l'usurpation ARP

ARP ne prévoit **aucune authentification** : une machine accepte une réponse sans vérifier qu'elle est légitime. Un attaquant présent sur le réseau local peut donc envoyer de fausses réponses (« la passerelle 192.168.1.1, c'est ma MAC ») et se placer au milieu des échanges : c'est l'**usurpation ARP** (*ARP spoofing*), qui permet une attaque de l'homme du milieu.

Protections courantes :

- **segmenter** le réseau (VLAN) pour réduire le nombre de voisins ;
- activer sur les commutateurs professionnels l'inspection ARP (*Dynamic ARP Inspection*), qui compare les réponses aux baux DHCP connus ;
- **chiffrer** les échanges (HTTPS, SSH, VPN) : un intermédiaire voit passer des données illisibles et ne peut pas les modifier sans être détecté.

## À retenir

- **ARP** traduit une adresse IPv4 en adresse MAC, à l'intérieur d'un réseau local.
- Requête en **broadcast**, réponse en **unicast** ; les résultats sont gardés dans le **cache ARP** (`ip neigh`, `arp -a`).
- Destination hors de mon réseau : je fais une requête ARP pour la **passerelle**, pas pour la destination.
- Les adresses IP restent les mêmes de bout en bout ; les adresses MAC changent à chaque saut.
- ARP n'est pas authentifié : segmentation, inspection ARP et chiffrement limitent l'usurpation.

## Exercices

### Exercice 1 — Quelle requête ARP ?

Un PC est configuré en `10.0.8.25/22` avec la passerelle `10.0.8.1`. Pour chaque destination, indiquez l'adresse IP pour laquelle il fera une requête ARP : `10.0.9.200`, `10.0.12.5`, `10.0.11.255`, `198.51.100.7`.

```solution-python
import ipaddress

pc = ipaddress.ip_interface("10.0.8.25/22")  # réseau 10.0.8.0/22 : de 10.0.8.0 à 10.0.11.255
for d in ["10.0.9.200", "10.0.12.5", "10.0.11.255", "198.51.100.7"]:
    dst = ipaddress.ip_address(d)
    if dst == pc.network.broadcast_address:
        print(d, "-> broadcast du réseau, pas de requête ARP")
    elif dst in pc.network:
        print(d, "-> ARP pour", d)
    else:
        print(d, "-> ARP pour la passerelle 10.0.8.1")
```

```text
10.0.9.200 -> ARP pour 10.0.9.200
10.0.12.5 -> ARP pour la passerelle 10.0.8.1
10.0.11.255 -> broadcast du réseau, pas de requête ARP
198.51.100.7 -> ARP pour la passerelle 10.0.8.1
```

### Exercice 2 — Lire les en-têtes

Le PC `192.168.1.20` (MAC `…:14`) envoie un paquet au serveur `203.0.113.10`, via sa passerelle `192.168.1.1` (MAC `…:01`). Donnez les adresses IP et MAC source et destination de la trame qui quitte le PC.

```solution-text
- IP source : 192.168.1.20 ; IP destination : 203.0.113.10 (le serveur, destination finale).
- MAC source : …:14 (le PC) ; MAC destination : …:01 (la passerelle, prochain saut).
Le routeur créera ensuite une nouvelle trame, avec ses propres adresses MAC, pour le lien suivant.
```

### Exercice 3 — Interpréter le cache

Dans `ip neigh`, l'entrée de la passerelle apparaît en `FAILED` et l'utilisateur n'a plus accès à Internet. Que vérifiez-vous en priorité ?

```solution-text
La passerelle ne répond pas aux requêtes ARP : le problème se situe en couche 1 ou 2, ou dans
l'adressage local. À vérifier : le câble ou la connexion Wi-Fi, le VLAN du port, l'adresse de
passerelle configurée (est-elle bien dans le même réseau que le PC ?), le masque du PC, et
l'état du routeur lui-même. Inutile de chercher du côté du DNS tant que la passerelle est injoignable.
```
"""

M3_L2 = r"""
## Le rôle du routeur

Un **routeur** relie plusieurs réseaux. Il possède une interface (et une adresse IP) dans chacun d'eux. Lorsqu'il reçoit un paquet, il :

1. lit l'**adresse IP de destination** ;
2. cherche dans sa **table de routage** la meilleure route vers cette destination ;
3. décrémente le **TTL** du paquet (voir plus bas) ;
4. le transmet, dans une nouvelle trame, au **prochain saut** (*next hop*) : un autre routeur ou la machine de destination.

Chaque routeur ne connaît que l'étape suivante, pas le chemin complet. Le paquet avance ainsi de proche en proche.

## La table de routage

Chaque ligne de la table associe un **préfixe de destination** à une **action** : l'interface de sortie et, si la destination n'est pas directement connectée, l'adresse du prochain saut.

| Destination | Prochain saut | Interface | Origine |
|---|---|---|---|
| 192.168.1.0/24 | — (directement connecté) | eth0 | réseau de l'interface |
| 10.20.0.0/16 | 192.168.1.254 | eth0 | route statique |
| 0.0.0.0/0 | 192.168.1.1 | eth0 | route par défaut |

Les machines ordinaires ont aussi une table de routage, souvent très courte. Sous Linux, `ip route` l'affiche ; sous Windows, `route print`. Exemple illustratif pour un PC :

```bash
ip route
```

```text
default via 192.168.1.1 dev eth0 proto dhcp metric 100
192.168.1.0/24 dev eth0 proto kernel scope link src 192.168.1.20 metric 100
```

- `default via 192.168.1.1` : la **route par défaut**, `0.0.0.0/0`, qui couvre toutes les adresses ; elle désigne la **passerelle par défaut** ;
- la seconde ligne est la route du réseau local, créée automatiquement à partir de l'adresse et du masque de l'interface ;
- `metric` : un coût, utilisé pour départager deux routes vers la même destination (la plus petite métrique gagne).

## La règle du préfixe le plus long

Une destination peut correspondre à plusieurs routes : `0.0.0.0/0` correspond à toutes les adresses ! Le routeur choisit alors la route la **plus précise**, celle dont le préfixe est le **plus long** (*longest prefix match*). La route par défaut, de longueur 0, n'est utilisée qu'en dernier recours.

```python
import ipaddress

table = [
    ("0.0.0.0/0", "via 192.168.1.1 (Internet)"),
    ("10.20.0.0/16", "via 192.168.1.254 (siège)"),
    ("10.20.5.0/24", "via 192.168.1.253 (labo)"),
    ("192.168.1.0/24", "directement connecté"),
]
routes = [(ipaddress.ip_network(p), action) for p, action in table]

def choisir_route(destination):
    dst = ipaddress.ip_address(destination)
    candidates = [(reseau, action) for reseau, action in routes if dst in reseau]
    reseau, action = max(candidates, key=lambda c: c[0].prefixlen)
    return f"{destination:<13} -> {str(reseau):<15} {action}"

for d in ["10.20.5.9", "10.20.77.1", "192.168.1.42", "203.0.113.10"]:
    print(choisir_route(d))
```

```text
10.20.5.9     -> 10.20.5.0/24    via 192.168.1.253 (labo)
10.20.77.1    -> 10.20.0.0/16    via 192.168.1.254 (siège)
192.168.1.42  -> 192.168.1.0/24  directement connecté
203.0.113.10  -> 0.0.0.0/0       via 192.168.1.1 (Internet)
```

`10.20.5.9` correspond à trois routes (/0, /16 et /24) : la /24, plus précise, l'emporte. `10.20.77.1` ne correspond qu'à la /16 et à la route par défaut : la /16 gagne.

## Le TTL : éviter les boucles

Une erreur de configuration peut faire tourner un paquet en rond entre deux routeurs. Pour éviter qu'il circule indéfiniment, l'en-tête IPv4 contient un champ **TTL** (*Time To Live*), un compteur que **chaque routeur diminue de 1**. Quand il atteint 0, le routeur **jette** le paquet et renvoie à l'expéditeur un message **ICMP « Time Exceeded »** (délai dépassé). En IPv6, le même champ s'appelle *Hop Limit*.

```python
def acheminer(ttl_initial, routeurs):
    ttl = ttl_initial
    for routeur in routeurs:
        ttl -= 1
        if ttl == 0:
            return f"jeté par {routeur} (TTL à 0) : ICMP Time Exceeded renvoyé à l'émetteur"
    return f"arrivé avec un TTL de {ttl}"

chemin = ["R1", "R2", "R3", "R4"]
print("TTL 64 :", acheminer(64, chemin))
print("TTL 3  :", acheminer(3, chemin))
boucle = ["R1", "R2"] * 40  # deux routeurs qui se renvoient le paquet
print("Boucle :", acheminer(64, boucle))
```

```text
TTL 64 : arrivé avec un TTL de 60
TTL 3  : jeté par R3 (TTL à 0) : ICMP Time Exceeded renvoyé à l'émetteur
Boucle : jeté par R2 (TTL à 0) : ICMP Time Exceeded renvoyé à l'émetteur
```

L'outil **traceroute** (module 5) exploite exactement ce mécanisme : il envoie des paquets avec un TTL de 1, puis 2, puis 3… et chaque routeur qui jette un paquet se dévoile par son message ICMP.

## Routes statiques et routage dynamique

- Une **route statique** est écrite à la main par l'administrateur. Simple et prévisible, elle convient aux petits réseaux, mais ne s'adapte pas toute seule à une panne. Exemple sous Linux (nécessite les droits d'administration ; non exécuté ici) :

```bash
sudo ip route add 10.20.0.0/16 via 192.168.1.254
```

- Le **routage dynamique** utilise un **protocole de routage** : les routeurs s'échangent les réseaux qu'ils connaissent et recalculent les chemins en cas de panne. Les noms à connaître : **OSPF**, courant à l'intérieur d'une organisation, et **BGP**, utilisé entre les opérateurs et les grands réseaux qui forment Internet.

## Le retour compte autant que l'aller

Un échange réussi exige une route **dans les deux sens**. Si le PC `192.168.1.20` atteint le réseau `10.20.0.0/16` du siège, mais que les routeurs du siège ne savent pas comment revenir vers `192.168.1.0/24`, les réponses se perdent : de l'extérieur, cela ressemble à une machine qui « ne répond pas ».

> Réflexe de dépannage : quand une communication échoue entre deux réseaux, vérifiez la route aller **et** la route retour, ainsi que la passerelle par défaut de chaque extrémité.

## La passerelle par défaut doit être locale

La passerelle par défaut d'une machine doit **appartenir à son propre réseau** : la machine doit pouvoir la joindre directement, par ARP. Une passerelle hors réseau rend la configuration inutilisable.

```python
import ipaddress

configs = [("192.168.1.20/24", "192.168.1.1"),
           ("192.168.1.20/24", "192.168.0.1"),
           ("10.0.8.25/22", "10.0.11.254")]
for adresse, passerelle in configs:
    reseau = ipaddress.ip_interface(adresse).network
    ok = ipaddress.ip_address(passerelle) in reseau
    print(f"{adresse:<16} passerelle {passerelle:<12} -> {'correcte' if ok else 'HORS DU RÉSEAU'}")
```

```text
192.168.1.20/24  passerelle 192.168.1.1  -> correcte
192.168.1.20/24  passerelle 192.168.0.1  -> HORS DU RÉSEAU
10.0.8.25/22     passerelle 10.0.11.254  -> correcte
```

## À retenir

- Un routeur choisit le prochain saut d'après l'**IP de destination** et sa **table de routage**.
- Règle du **préfixe le plus long** : la route la plus précise l'emporte ; `0.0.0.0/0` sert en dernier recours.
- La **passerelle par défaut** est la route par défaut d'une machine ; elle doit être dans son réseau.
- Le **TTL** diminue à chaque routeur ; à 0, le paquet est jeté et un ICMP Time Exceeded est renvoyé.
- Routes **statiques** (manuelles) ou **dynamiques** (OSPF, BGP) ; pensez toujours à la route de retour.

## Exercices

### Exercice 1 — Préfixe le plus long

Avec la table : `0.0.0.0/0 → A`, `172.16.0.0/12 → B`, `172.16.8.0/21 → C`, `172.16.10.0/24 → D`, quelle route est choisie pour `172.16.10.4`, `172.16.12.1`, `172.20.0.1` et `192.0.2.1` ?

```solution-python
import ipaddress

table = {"0.0.0.0/0": "A", "172.16.0.0/12": "B", "172.16.8.0/21": "C", "172.16.10.0/24": "D"}
for d in ["172.16.10.4", "172.16.12.1", "172.20.0.1", "192.0.2.1"]:
    dst = ipaddress.ip_address(d)
    meilleure = max((ipaddress.ip_network(p) for p in table if dst in ipaddress.ip_network(p)),
                    key=lambda r: r.prefixlen)
    print(d, "->", table[str(meilleure)], f"({meilleure})")
```

```text
172.16.10.4 -> D (172.16.10.0/24)
172.16.12.1 -> C (172.16.8.0/21)
172.20.0.1 -> B (172.16.0.0/12)
192.0.2.1 -> A (0.0.0.0/0)
```

### Exercice 2 — Route de retour

Le réseau du siège `10.20.0.0/16` est relié à l'agence `192.168.1.0/24` par le routeur d'agence `192.168.1.254`, dont l'adresse côté siège est `10.20.0.2`. Les PC de l'agence ont une route vers le siège, mais leurs pings restent sans réponse. Quelle route manque probablement, et sur quel équipement ?

```solution-text
Il manque la route de retour : le routeur du siège (ou la passerelle par défaut des serveurs du
siège) doit savoir que 192.168.1.0/24 est joignable via 10.20.0.2, l'adresse du routeur d'agence
côté siège. Sans elle, les réponses partent vers la route par défaut du siège et se perdent.
Route à ajouter sur le routeur du siège : 192.168.1.0/24 via 10.20.0.2.
```

### Exercice 3 — TTL

Un paquet part avec un TTL de 64 et traverse 11 routeurs avant d'atteindre sa destination. Quel TTL lit la destination ? Et si le TTL initial était de 8 ?

```solution-text
- TTL 64 : chacun des 11 routeurs retire 1, la destination lit 64 - 11 = 53.
- TTL 8 : le 8e routeur fait passer le TTL à 0, jette le paquet et renvoie un
  ICMP Time Exceeded à l'émetteur. Le paquet n'arrive jamais.
```
"""

M3_L3 = r"""
## DHCP : la configuration automatique

Pour communiquer, une machine a besoin d'au moins quatre informations : une **adresse IP**, un **masque**, une **passerelle par défaut** et l'adresse d'un ou plusieurs **serveurs DNS**. Les saisir à la main sur chaque poste serait long et source d'erreurs. **DHCP** (*Dynamic Host Configuration Protocol*) les distribue automatiquement.

## Les quatre étapes : DORA

Le client n'a pas encore d'adresse : les premiers messages partent donc en **broadcast**. DHCP utilise **UDP**, port **67** côté serveur et port **68** côté client.

| Étape | Message | Sens | Contenu |
|---|---|---|---|
| **D** | *Discover* | client → tous | « Y a-t-il un serveur DHCP ? » |
| **O** | *Offer* | serveur → client | « Je vous propose 192.168.1.120, pour 24 heures. » |
| **R** | *Request* | client → tous | « J'accepte l'offre de ce serveur-là. » |
| **A** | *Ack* | serveur → client | « C'est confirmé, voici la configuration complète. » |

Le *Request* est diffusé à tous pour que les autres serveurs DHCP éventuels sachent que leur offre n'a pas été retenue.

## Le bail et les options

L'adresse est prêtée pour une durée limitée : le **bail** (*lease*). En général, le client tente de le **renouveler** auprès du même serveur à la moitié de sa durée ; s'il n'y parvient pas, il réessaie plus tard, puis cherche un autre serveur. Un poste qui quitte le réseau libère ainsi son adresse au bout du bail.

Le serveur envoie aussi des **options**, dont les plus courantes sont le masque, la passerelle (option « routeur »), les serveurs DNS, le nom de domaine et la durée du bail.

Sur un serveur DHCP, l'administrateur définit pour chaque réseau une **étendue** (*scope*) : la plage d'adresses à distribuer, les options et d'éventuelles **réservations** (une adresse toujours attribuée à la même MAC, pratique pour une imprimante).

```python
import ipaddress

class ServeurDHCP:
    def __init__(self, debut, fin, reservations):
        premier, dernier = ipaddress.ip_address(debut), ipaddress.ip_address(fin)
        self.libres = [premier + i for i in range(int(dernier) - int(premier) + 1)]
        self.reservations = reservations
        self.baux = {}
        for adresse in reservations.values():
            self.libres.remove(ipaddress.ip_address(adresse))

    def dora(self, mac):
        if mac in self.reservations:
            adresse = ipaddress.ip_address(self.reservations[mac])
        elif mac in self.baux:
            adresse = self.baux[mac]
        elif self.libres:
            adresse = self.libres.pop(0)
        else:
            return f"{mac} : aucune offre (étendue épuisée)"
        self.baux[mac] = adresse
        return f"{mac} : Discover, Offer {adresse}, Request, Ack"

serveur = ServeurDHCP("192.168.1.100", "192.168.1.102", {"02:00:00:00:00:99": "192.168.1.101"})
for mac in ["02:00:00:00:00:0a", "02:00:00:00:00:99", "02:00:00:00:00:0b",
            "02:00:00:00:00:0a", "02:00:00:00:00:0c"]:
    print(serveur.dora(mac))
```

```text
02:00:00:00:00:0a : Discover, Offer 192.168.1.100, Request, Ack
02:00:00:00:00:99 : Discover, Offer 192.168.1.101, Request, Ack
02:00:00:00:00:0b : Discover, Offer 192.168.1.102, Request, Ack
02:00:00:00:00:0a : Discover, Offer 192.168.1.100, Request, Ack
02:00:00:00:00:0c : aucune offre (étendue épuisée)
```

L'imprimante (`…:99`) reçoit toujours sa réservation ; un client déjà connu retrouve son adresse ; quand l'étendue est vide, les nouveaux clients n'obtiennent rien et finissent souvent avec une adresse de lien local en 169.254.x.x (module 2).

## DHCP à travers les routeurs

Les broadcasts ne traversent pas les routeurs. Pour qu'un seul serveur DHCP serve plusieurs réseaux (un par VLAN, par exemple), on active sur le routeur un **relais DHCP** (*DHCP relay*, parfois appelé *IP helper*) : il capte les broadcasts du réseau local et les transmet en unicast au serveur, en indiquant de quel réseau vient la demande.

> Sécurité : n'importe quelle machine peut se faire passer pour un serveur DHCP et distribuer une fausse passerelle ou un faux DNS (*rogue DHCP*). Les commutateurs professionnels proposent le *DHCP snooping*, qui n'autorise les réponses DHCP que sur les ports de confiance.

## DNS : traduire les noms en adresses

Les humains retiennent `www.example.com`, les machines ont besoin d'une adresse IP. Le **DNS** (*Domain Name System*) fait cette traduction. C'est une immense base de données **hiérarchique** et **distribuée** :

- tout en haut, la **racine**, notée `.` ;
- en dessous, les **domaines de premier niveau** (*TLD*) : `com`, `org`, `fr`… ;
- puis les domaines (`example.com`) et leurs sous-domaines (`www.example.com`).

Chaque niveau **délègue** le niveau inférieur à d'autres serveurs. Les serveurs qui détiennent officiellement les informations d'un domaine sont ses **serveurs faisant autorité** (*authoritative*).

## Comment se déroule une résolution

Votre ordinateur ne fait pas tout le travail : il interroge un **résolveur** (celui de la box, de l'entreprise ou d'un fournisseur), indiqué par DHCP. Le résolveur :

1. regarde dans son **cache** ; s'il a la réponse, il la renvoie immédiatement ;
2. sinon, il demande à un serveur racine, qui le renvoie vers les serveurs de `com` ;
3. les serveurs de `com` le renvoient vers les serveurs faisant autorité pour `example.com` ;
4. ceux-ci donnent enfin l'adresse de `www.example.com` ;
5. le résolveur répond au client et **met la réponse en cache** pendant la durée indiquée par son **TTL** (en secondes).

DNS utilise principalement **UDP port 53** ; il passe en **TCP port 53** pour les réponses volumineuses et les transferts de zone. Avant tout cela, le système consulte un fichier local (`/etc/hosts` sous Linux et macOS) qui peut forcer une correspondance.

## Les types d'enregistrements

| Type | Rôle | Exemple (fictif) |
|---|---|---|
| **A** | nom → adresse IPv4 | `www.example.com. A 203.0.113.10` |
| **AAAA** | nom → adresse IPv6 | `www.example.com. AAAA 2001:db8::10` |
| **CNAME** | alias vers un autre nom | `blog.example.com. CNAME www.example.com.` |
| **MX** | serveurs de messagerie du domaine | `example.com. MX 10 mail.example.com.` |
| **NS** | serveurs faisant autorité du domaine | `example.com. NS ns1.example.com.` |
| **TXT** | texte libre (vérifications, politiques e-mail) | `example.com. TXT "v=spf1 -all"` |
| **PTR** | adresse → nom (résolution inverse) | `10.113.0.203.in-addr.arpa. PTR www.example.com.` |

La commande `dig` interroge le DNS. Exemple illustratif (adresse de documentation, pas une vraie réponse) :

```bash
dig +noall +answer www.example.com A
```

```text
www.example.com.	3600	IN	A	203.0.113.10
```

On lit : le nom, le TTL (3 600 secondes, soit une heure de cache), la classe (`IN`, Internet), le type et la valeur.

## La résolution inverse

Pour retrouver un nom à partir d'une adresse, on interroge un enregistrement **PTR** dans un domaine spécial : les octets de l'adresse IPv4 sont **inversés** et suivis de `in-addr.arpa` (en IPv6 : chaque chiffre hexadécimal, inversé, suivi de `ip6.arpa`). Le module `ipaddress` calcule ce nom :

```python
import ipaddress

print(ipaddress.ip_address("203.0.113.10").reverse_pointer)
print(ipaddress.ip_address("2001:db8::10").reverse_pointer)
```

```text
10.113.0.203.in-addr.arpa
0.1.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.8.b.d.0.1.0.0.2.ip6.arpa
```

## Le cache et le TTL

Le cache rend le DNS rapide, mais il explique aussi pourquoi un changement d'adresse ne se voit pas partout immédiatement : les résolveurs gardent l'ancienne réponse jusqu'à l'expiration de son TTL.

```python
cache = {}

def resoudre(nom, instant, zone):
    entree = cache.get(nom)
    if entree and instant < entree["expire"]:
        return f"t={instant:>4}s {nom} -> {entree['ip']} (cache)"
    ip, ttl = zone[nom]
    cache[nom] = {"ip": ip, "expire": instant + ttl}
    return f"t={instant:>4}s {nom} -> {ip} (serveur faisant autorité, TTL {ttl}s)"

zone = {"www.example.com": ("203.0.113.10", 300)}
print(resoudre("www.example.com", 0, zone))
zone["www.example.com"] = ("203.0.113.20", 300)  # l'administrateur change l'adresse
print(resoudre("www.example.com", 120, zone))
print(resoudre("www.example.com", 300, zone))
```

```text
t=   0s www.example.com -> 203.0.113.10 (serveur faisant autorité, TTL 300s)
t= 120s www.example.com -> 203.0.113.10 (cache)
t= 300s www.example.com -> 203.0.113.20 (serveur faisant autorité, TTL 300s)
```

> Avant une migration de serveur, les administrateurs baissent le TTL de l'enregistrement quelques jours à l'avance : le changement se propage ensuite en quelques minutes.

## À retenir

- **DHCP** distribue adresse, masque, passerelle et DNS en 4 messages : **D**iscover, **O**ffer, **R**equest, **A**ck (UDP 67/68).
- L'adresse est prêtée pour un **bail** ; étendues, options et réservations se règlent sur le serveur ; un **relais** traverse les routeurs.
- **DNS** traduit les noms en adresses grâce à une hiérarchie : racine, TLD, domaines, serveurs faisant autorité.
- Le **résolveur** interroge pour vous et garde les réponses en cache selon leur **TTL** ; DNS utilise le port 53 (UDP et TCP).
- Enregistrements principaux : A, AAAA, CNAME, MX, NS, TXT, PTR.

## Exercices

### Exercice 1 — Remettre DORA dans l'ordre

Remettez dans l'ordre et indiquez, pour chaque message, s'il est émis par le client ou par le serveur : Ack, Discover, Request, Offer.

```solution-text
1. Discover (client, en broadcast)
2. Offer (serveur)
3. Request (client, en broadcast pour informer tous les serveurs)
4. Ack (serveur)
```

### Exercice 2 — Quel enregistrement ?

Quel type d'enregistrement DNS utiliser pour : a) indiquer le serveur qui reçoit les e-mails de `example.com` ; b) faire de `shop.example.com` un alias de `www.example.com` ; c) donner l'adresse IPv6 de `www.example.com` ; d) retrouver le nom associé à `198.51.100.25` ?

```solution-text
a) MX ; b) CNAME ; c) AAAA ;
d) PTR, recherché sous le nom 25.100.51.198.in-addr.arpa (octets inversés).
```

### Exercice 3 — Calcul d'une étendue

Le réseau des bureaux est `192.168.30.0/24`, la passerelle est `192.168.30.1`, les serveurs et imprimantes utilisent `.2` à `.49`. Proposez une étendue DHCP et calculez combien de postes elle peut servir.

```solution-python
import ipaddress

reseau = ipaddress.ip_network("192.168.30.0/24")
debut, fin = ipaddress.ip_address("192.168.30.50"), ipaddress.ip_address("192.168.30.254")
print(debut in reseau and fin in reseau, fin != reseau.broadcast_address)
print("Adresses dans l'étendue :", int(fin) - int(debut) + 1)
```

```text
True True
Adresses dans l'étendue : 205
```
"""

# ---------------------------------------------------------------------------
# Module 4 — Transport et applications
# ---------------------------------------------------------------------------
M4_L1 = r"""
## De la machine au programme : la couche transport

L'adresse IP amène un paquet jusqu'à la bonne **machine**. Mais sur cette machine tournent plusieurs programmes qui utilisent le réseau : un navigateur, une messagerie, un serveur web… La **couche transport** livre les données au bon **programme**, grâce aux **ports**.

Un **port** est un nombre de 16 bits (de 0 à 65 535). Un programme serveur « écoute » sur un port connu à l'avance ; le client, lui, utilise un port temporaire choisi par le système.

| Plage | Nom | Usage |
|---|---|---|
| 0 – 1023 | ports bien connus (*well-known*) | services standards ; sous Linux, il faut des droits particuliers pour y écouter |
| 1024 – 49151 | ports enregistrés | applications diverses (bases de données…) |
| 49152 – 65535 | ports dynamiques ou éphémères | côté client, attribués automatiquement |

> Les systèmes ne suivent pas tous exactement ces bornes pour les ports éphémères : Linux, par exemple, utilise par défaut une plage qui commence plus bas. L'idée reste la même.

## Les ports à connaître

| Port | Protocole | Service |
|---|---|---|
| 22 | TCP | SSH (administration à distance chiffrée) |
| 25 | TCP | SMTP (transfert d'e-mails entre serveurs) |
| 53 | UDP et TCP | DNS |
| 67 / 68 | UDP | DHCP (serveur / client) |
| 80 | TCP | HTTP |
| 123 | UDP | NTP (synchronisation de l'heure) |
| 443 | TCP (et UDP pour HTTP/3) | HTTPS |
| 3389 | TCP | RDP (bureau à distance Windows) |
| 5432 / 3306 | TCP | PostgreSQL / MySQL |

Une connexion est identifiée sans ambiguïté par cinq éléments : protocole, IP source, port source, IP destination, port destination. C'est ce qui permet à un serveur web de servir des milliers de clients sur le même port 443.

## TCP : un transport fiable

**TCP** (*Transmission Control Protocol*) offre un **flux d'octets fiable et ordonné** entre deux programmes :

- **orienté connexion** : une connexion est ouverte avant l'échange et fermée à la fin ;
- **fiable** : chaque octet est numéroté (numéro de **séquence**), le destinataire **acquitte** ce qu'il a reçu (ACK) et l'émetteur **retransmet** ce qui n'a pas été acquitté ;
- **ordonné** : les données sont remises au programme dans l'ordre d'envoi, même si les paquets sont arrivés dans le désordre ;
- **contrôle de flux et de congestion** : l'émetteur adapte son débit aux capacités du destinataire et du réseau.

## La poignée de main en trois temps

L'ouverture d'une connexion TCP (*three-way handshake*) :

1. **SYN** : le client demande l'ouverture et annonce son numéro de séquence initial ;
2. **SYN-ACK** : le serveur accepte, acquitte et annonce son propre numéro initial ;
3. **ACK** : le client acquitte ; la connexion est établie (`ESTABLISHED`).

La fermeture utilise des segments **FIN** (fin d'émission), chacun acquitté. Si personne n'écoute sur le port demandé, le système de destination répond par un segment **RST** (*reset*) : côté client, l'erreur affichée est « connexion refusée ».

## UDP : simple et rapide

**UDP** (*User Datagram Protocol*) est minimaliste : il envoie des **datagrammes** indépendants, **sans connexion**, **sans accusé de réception**, sans retransmission ni remise en ordre. Un datagramme peut être perdu ou arriver en double sans que UDP le signale.

Pourquoi l'utiliser ? Parce qu'il est léger et sans délai d'ouverture. Il convient aux échanges courts (DNS, DHCP, NTP), au temps réel où une donnée en retard ne sert plus à rien (voix, visioconférence, jeux), et aux protocoles qui gèrent eux-mêmes la fiabilité, comme **QUIC**, sur lequel repose HTTP/3.

| | TCP | UDP |
|---|---|---|
| Connexion | oui (SYN, SYN-ACK, ACK) | non |
| Fiabilité, ordre | garantis | non garantis |
| Unité | flux d'octets | datagrammes indépendants |
| Exemples | HTTP/1.1 et HTTP/2, SSH, SMTP | DNS, DHCP, NTP, voix sur IP, QUIC |

## Un serveur et un client TCP en Python

Une **socket** est le point d'accès qu'un programme ouvre pour communiquer : une adresse IP, un port et un protocole. Le script suivant lance un petit serveur TCP dans un **thread** (une tâche parallèle) et s'y connecte, le tout sur l'adresse de bouclage `127.0.0.1` : rien ne sort de la machine. Le port `0` demande au système de choisir un port libre.

```python
import socket
import threading

serveur = socket.socket(socket.AF_INET, socket.SOCK_STREAM)  # SOCK_STREAM = TCP
serveur.bind(("127.0.0.1", 0))
serveur.listen(1)
port = serveur.getsockname()[1]

def servir():
    conn, _ = serveur.accept()          # attend la poignée de main du client
    with conn:
        message = conn.recv(1024)
        conn.sendall(message.upper())   # renvoie le message en majuscules
    serveur.close()

fil = threading.Thread(target=servir)
fil.start()

with socket.create_connection(("127.0.0.1", port), timeout=5) as client:
    client.sendall(b"bonjour le serveur")
    print("Réponse :", client.recv(1024).decode())
    ip_locale, port_local = client.getsockname()
    print("Le client utilise", ip_locale, "et un port éphémère :", port_local > 1023)
fil.join()
print("Serveur arrêté")
```

```text
Réponse : BONJOUR LE SERVEUR
Le client utilise 127.0.0.1 et un port éphémère : True
Serveur arrêté
```

- `bind` associe la socket à une adresse et un port, `listen` la met en écoute, `accept` attend un client ;
- `create_connection` effectue la poignée de main TCP ;
- `sendall` et `recv` échangent des octets (`b"..."`), d'où le `.decode()` pour obtenir du texte.

> TCP transporte un **flux** : deux `send` successifs peuvent arriver en un seul `recv`, ou un seul `send` en plusieurs morceaux. Les vrais protocoles définissent donc comment repérer la fin d'un message (un retour à la ligne, une longueur annoncée…).

## Un échange UDP en Python

Avec UDP, pas de connexion : chaque `sendto` envoie un datagramme indépendant, et chaque `recvfrom` en reçoit exactement un, avec l'adresse de l'expéditeur.

```python
import socket
import threading

serveur = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)  # SOCK_DGRAM = UDP
serveur.bind(("127.0.0.1", 0))
adresse_serveur = serveur.getsockname()

def servir(nb):
    for _ in range(nb):
        donnees, expediteur = serveur.recvfrom(1024)
        serveur.sendto(b"recu:" + donnees, expediteur)
    serveur.close()

fil = threading.Thread(target=servir, args=(3,))
fil.start()

client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
client.settimeout(5)
for mot in [b"un", b"deux", b"trois"]:
    client.sendto(mot, adresse_serveur)
    reponse, _ = client.recvfrom(1024)
    print(reponse.decode())
client.close()
fil.join()
```

```text
recu:un
recu:deux
recu:trois
```

Sur l'interface de bouclage, aucun datagramme ne se perd. Sur un vrai réseau, un client UDP doit prévoir un **délai d'attente** (`settimeout`) et décider quoi faire si la réponse n'arrive jamais : c'est ce que font les clients DNS, qui renvoient leur question.

## À retenir

- Les **ports** (0 à 65 535) désignent le programme ; un serveur écoute sur un port connu, le client utilise un port éphémère.
- **TCP** : connexion (SYN, SYN-ACK, ACK), fiabilité, ordre, contrôle de congestion ; RST si le port est fermé.
- **UDP** : datagrammes sans connexion ni garantie, léger ; DNS, DHCP, NTP, temps réel, QUIC.
- Ports clés : 22 SSH, 53 DNS, 80 HTTP, 443 HTTPS, 67/68 DHCP, 3389 RDP.
- En Python, `SOCK_STREAM` = TCP et `SOCK_DGRAM` = UDP ; `bind`, `listen`, `accept`, `sendall`, `recv`, `sendto`, `recvfrom`.

## Exercices

### Exercice 1 — TCP ou UDP ?

Pour chaque usage, quel protocole de transport est le plus adapté et pourquoi : transfert d'un fichier de 2 Go, requête DNS simple, appel vidéo, connexion SSH ?

```solution-text
- Fichier de 2 Go : TCP, chaque octet doit arriver, dans l'ordre.
- Requête DNS : UDP, un seul aller-retour court ; le client renvoie la question en cas de perte.
- Appel vidéo : UDP, une image en retard est inutile ; mieux vaut la perdre que la retransmettre.
- SSH : TCP, une commande tronquée ou désordonnée serait dangereuse.
```

### Exercice 2 — Un serveur qui compte

Modifiez le serveur TCP pour qu'il réponde le **nombre de caractères** du message reçu. Testez avec le message `réseau` (attention : `recv` renvoie des octets, et `é` occupe deux octets en UTF-8).

```solution-python
import socket
import threading

serveur = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
serveur.bind(("127.0.0.1", 0))
serveur.listen(1)
port = serveur.getsockname()[1]

def servir():
    conn, _ = serveur.accept()
    with conn:
        octets = conn.recv(1024)
        texte = octets.decode("utf-8")
        conn.sendall(f"{len(texte)} caractères, {len(octets)} octets".encode("utf-8"))
    serveur.close()

fil = threading.Thread(target=servir)
fil.start()
with socket.create_connection(("127.0.0.1", port), timeout=5) as client:
    client.sendall("réseau".encode("utf-8"))
    print(client.recv(1024).decode("utf-8"))
fil.join()
```

```text
6 caractères, 7 octets
```

### Exercice 3 — Identifier les connexions

Un serveur web `203.0.113.10` reçoit deux connexions sur le port 443 depuis le même client `198.51.100.7`. Comment le serveur les distingue-t-il ?

```solution-text
Par le port source du client : chaque connexion utilise un port éphémère différent
(par exemple 51514 et 51515). Les quintuplets (TCP, 198.51.100.7, 51514, 203.0.113.10, 443)
et (TCP, 198.51.100.7, 51515, 203.0.113.10, 443) sont distincts : ce sont deux connexions.
```
"""

M4_L2 = r"""
## HTTP : le protocole du Web

**HTTP** (*HyperText Transfer Protocol*) est le protocole qu'utilisent navigateurs, applications et API pour échanger des pages et des données. Il fonctionne en **requête / réponse** : le client demande, le serveur répond. Dans ses versions 1.0 et 1.1, c'est un protocole **texte**, lisible par un humain, transporté par TCP (port 80).

Une requête se compose d'une **ligne de requête** (méthode, chemin, version), d'**en-têtes** puis d'une ligne vide et, éventuellement, d'un corps :

```text
GET /catalogue?page=2 HTTP/1.1
Host: www.example.com
Accept: text/html

```

L'en-tête `Host` est obligatoire en HTTP/1.1 : il permet à un même serveur (une seule adresse IP) d'héberger plusieurs sites.

La réponse commence par une **ligne de statut** avec un **code** :

```text
HTTP/1.1 200 OK
Content-Type: text/html; charset=utf-8
Content-Length: 1256

<!DOCTYPE html>...
```

## Méthodes et codes de statut

| Méthode | Usage |
|---|---|
| `GET` | lire une ressource |
| `POST` | envoyer des données (formulaire, création) |
| `PUT` / `PATCH` | remplacer / modifier une ressource |
| `DELETE` | supprimer une ressource |

| Code | Famille | Exemples |
|---|---|---|
| 2xx | succès | `200 OK`, `201 Created`, `204 No Content` |
| 3xx | redirection | `301 Moved Permanently`, `302 Found`, `304 Not Modified` |
| 4xx | erreur du client | `400 Bad Request`, `401 Unauthorized`, `403 Forbidden`, `404 Not Found` |
| 5xx | erreur du serveur | `500 Internal Server Error`, `502 Bad Gateway`, `503 Service Unavailable` |

> Pour le dépannage, la famille du code est précieuse : un **4xx** signifie que le réseau fonctionne et que le serveur a répondu (la demande pose problème) ; un **502** ou **503** désigne souvent un serveur intermédiaire qui n'arrive pas à joindre l'application derrière lui.

## Un mini-serveur HTTP en Python

Le module standard `http.server` permet de créer un serveur HTTP, et `http.client` d'écrire un client. Tout se passe sur `127.0.0.1`.

```python
import http.client
import http.server
import json
import threading

class Gestionnaire(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/sante":
            corps = json.dumps({"statut": "ok"}).encode()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(corps)))
            self.end_headers()
            self.wfile.write(corps)
        else:
            self.send_error(404)

    def log_message(self, *args):
        pass  # pas de journal à l'écran

serveur = http.server.HTTPServer(("127.0.0.1", 0), Gestionnaire)
port = serveur.server_address[1]
threading.Thread(target=serveur.serve_forever, daemon=True).start()

for chemin in ["/sante", "/inconnu"]:
    connexion = http.client.HTTPConnection("127.0.0.1", port, timeout=5)
    connexion.request("GET", chemin)
    reponse = connexion.getresponse()
    corps = reponse.read()
    print(chemin, "->", reponse.status, reponse.reason, reponse.getheader("Content-Type"))
    if reponse.status == 200:
        print("   corps :", json.loads(corps))
    connexion.close()
serveur.shutdown()
serveur.server_close()
```

```text
/sante -> 200 OK application/json
   corps : {'statut': 'ok'}
/inconnu -> 404 Not Found text/html;charset=utf-8
```

## HTTP n'est que du texte sur TCP

Pour s'en convaincre, envoyons une requête « à la main » avec une simple socket TCP, sans aucune bibliothèque HTTP :

```python
import http.server
import socket
import threading

class Gestionnaire(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Length", "7")
        self.end_headers()
        self.wfile.write(b"Bonjour")

    def log_message(self, *args):
        pass

serveur = http.server.HTTPServer(("127.0.0.1", 0), Gestionnaire)
port = serveur.server_address[1]
threading.Thread(target=serveur.serve_forever, daemon=True).start()

with socket.create_connection(("127.0.0.1", port), timeout=5) as s:
    s.sendall(b"GET / HTTP/1.1\r\nHost: localhost\r\nConnection: close\r\n\r\n")
    brut = b""
    while morceau := s.recv(1024):
        brut += morceau
entete, _, corps = brut.partition(b"\r\n\r\n")
print("Ligne de statut :", entete.split(b"\r\n")[0].decode())
print("Corps :", corps.decode())
serveur.shutdown()
serveur.server_close()
```

```text
Ligne de statut : HTTP/1.0 200 OK
Corps : Bonjour
```

Le serveur répond en `HTTP/1.0` : c'est la version par défaut de `http.server`, un serveur de démonstration. Les lignes HTTP se terminent par `\r\n` et une ligne vide sépare les en-têtes du corps.

> Le module `http.server` est fait pour apprendre et tester, pas pour la production.

## Le problème de HTTP : tout circule en clair

Sur le réseau, une requête HTTP est lisible par toute personne placée sur le chemin : le Wi-Fi d'un café, un équipement compromis, un attaquant qui a réussi une usurpation ARP. Mots de passe, cookies de session et contenus peuvent être **lus** et même **modifiés**.

## HTTPS = HTTP + TLS

**HTTPS** est simplement HTTP transporté à l'intérieur d'une connexion **TLS** (*Transport Layer Security*), sur le port **443**. TLS apporte trois garanties :

| Garantie | Signification |
|---|---|
| **Confidentialité** | les données sont chiffrées : un intermédiaire ne voit qu'un flux illisible |
| **Intégrité** | toute modification en route est détectée |
| **Authentification** | le client vérifie, grâce à un **certificat**, qu'il parle bien au serveur du domaine demandé |

## La poignée de main TLS, en principe

Avant d'échanger des données HTTP, client et serveur ouvrent une session TLS. Dans les grandes lignes (TLS 1.3) :

1. Le client annonce les versions et algorithmes qu'il accepte, une contribution à l'échange de clés et le nom du site visé (extension **SNI**).
2. Le serveur choisit les paramètres, envoie sa propre contribution, son **certificat** et une **signature** qui prouve qu'il possède la clé privée correspondante.
3. Chaque côté calcule les mêmes **clés de session** grâce à un échange de type Diffie-Hellman, sans jamais les transmettre.
4. Les données sont ensuite chiffrées avec un algorithme **symétrique**, rapide.

Le certificat contient notamment le ou les **noms de domaine** couverts, une **période de validité** et la signature d'une **autorité de certification** (AC). Le système et le navigateur font confiance à une liste d'autorités racines ; le certificat du site doit être relié à l'une d'elles par une **chaîne** de signatures. Des autorités comme Let's Encrypt délivrent des certificats gratuitement, de manière automatisée.

Le navigateur affiche une alerte si le certificat a expiré, ne correspond pas au nom du site ou n'est pas signé par une autorité reconnue (certificat **auto-signé**, par exemple). Ces alertes ne doivent pas être ignorées : c'est exactement ce que verrait la victime d'une interception.

Python applique ces vérifications par défaut :

```python
import ssl

contexte = ssl.create_default_context()
print("Vérification du certificat :", contexte.verify_mode == ssl.CERT_REQUIRED)
print("Vérification du nom d'hôte :", contexte.check_hostname)
print("Version minimale acceptée  :", contexte.minimum_version.name)
```

```text
Vérification du certificat : True
Vérification du nom d'hôte : True
Version minimale acceptée  : TLSv1_2
```

> Ne désactivez jamais ces vérifications (`verify=False`, `CERT_NONE`) dans un programme réel « pour que ça marche » : vous supprimeriez la protection contre l'interception.

## Ce que HTTPS ne cache pas

- Les **adresses IP** et les ports restent visibles : il faut bien acheminer les paquets.
- Le **nom du site** reste généralement visible, dans la requête DNS et dans le SNI (des extensions récentes cherchent à le masquer, mais ne sont pas encore généralisées).
- Le **volume** et le rythme des échanges.
- HTTPS protège le **transport**, pas le site : un site de hameçonnage peut parfaitement avoir un certificat valide. Le cadenas signifie « connexion chiffrée avec ce domaine », pas « site honnête ».

Pour forcer l'usage de HTTPS, un site peut envoyer l'en-tête **HSTS** (`Strict-Transport-Security`) : le navigateur refusera ensuite de s'y connecter en HTTP simple.

## HTTP/2 et HTTP/3

**HTTP/2** garde le sens de HTTP (méthodes, codes, en-têtes) mais l'encode en binaire et fait circuler plusieurs requêtes en parallèle sur une seule connexion TCP. **HTTP/3** remplace TCP par **QUIC**, un protocole construit sur UDP qui intègre TLS. Pour le développeur d'applications, les notions de cette leçon restent valables.

## À retenir

- HTTP fonctionne en requête/réponse : méthode, chemin, en-têtes (`Host`), code de statut.
- Codes : 2xx succès, 3xx redirection, 4xx erreur du client, 5xx erreur du serveur.
- HTTP circule **en clair** ; **HTTPS** = HTTP dans **TLS**, port 443.
- TLS apporte confidentialité, intégrité et authentification du serveur par **certificat** signé par une autorité.
- Le cadenas ne garantit pas l'honnêteté du site ; ne désactivez jamais la vérification des certificats.

## Exercices

### Exercice 1 — Interpréter un code

Un utilisateur obtient successivement : `404` sur `/factures/2026`, `403` sur `/admin` et `503` sur toute l'application. Que signifient ces codes, et le réseau est-il en cause ?

```solution-text
- 404 Not Found : la ressource demandée n'existe pas (mauvaise URL).
- 403 Forbidden : le serveur a compris la demande mais refuse l'accès (droits insuffisants).
- 503 Service Unavailable : le serveur (ou un intermédiaire) ne peut pas traiter la demande pour
  l'instant (surcharge, maintenance, application arrêtée).
Dans les trois cas, une réponse HTTP est arrivée : la connexion réseau jusqu'au serveur web
fonctionne. Le problème est applicatif ou côté serveur.
```

### Exercice 2 — Ajouter une route

Ajoutez au mini-serveur une route `/heure-fixe` qui renvoie le texte `12:00` avec le type `text/plain`, puis testez-la.

```solution-python
import http.client
import http.server
import threading

class Gestionnaire(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/heure-fixe":
            corps = b"12:00"
            self.send_response(200)
            self.send_header("Content-Type", "text/plain; charset=utf-8")
            self.send_header("Content-Length", str(len(corps)))
            self.end_headers()
            self.wfile.write(corps)
        else:
            self.send_error(404)

    def log_message(self, *args):
        pass

serveur = http.server.HTTPServer(("127.0.0.1", 0), Gestionnaire)
threading.Thread(target=serveur.serve_forever, daemon=True).start()
c = http.client.HTTPConnection("127.0.0.1", serveur.server_address[1], timeout=5)
c.request("GET", "/heure-fixe")
r = c.getresponse()
print(r.status, r.getheader("Content-Type"), r.read().decode())
c.close()
serveur.shutdown()
serveur.server_close()
```

```text
200 text/plain; charset=utf-8 12:00
```

### Exercice 3 — Vrai ou faux

Justifiez : a) « Avec HTTPS, mon fournisseur d'accès ne sait pas quel site je visite. » b) « Un certificat auto-signé chiffre la connexion, donc il est aussi sûr qu'un certificat d'une autorité reconnue. »

```solution-text
a) Faux en général : il voit l'adresse IP du serveur, et le nom du site apparaît le plus souvent
   dans la requête DNS et dans le SNI. Il ne voit pas, en revanche, les pages précises ni leur contenu.
b) Faux : le chiffrement fonctionne, mais rien ne prouve l'identité du serveur. Un attaquant peut
   présenter son propre certificat auto-signé ; sans vérification par une autorité de confiance
   (ou une empreinte connue à l'avance), on ne peut pas détecter l'interception.
```
"""

M4_L3 = r"""
## Le Wi-Fi, un réseau local sans fil

Le **Wi-Fi** désigne les réseaux locaux sans fil fondés sur les normes **IEEE 802.11**. Pour les couches supérieures, il joue le même rôle qu'Ethernet : il transporte des trames entre machines identifiées par leurs **adresses MAC**. Mais le support est très différent : des **ondes radio** partagées par tous les appareils à portée.

Le vocabulaire de base :

- **point d'accès** (*AP*, *access point*) : l'équipement qui émet le réseau et le relie au réseau filaire ;
- **SSID** (*Service Set Identifier*) : le **nom** du réseau affiché aux utilisateurs ;
- **BSSID** : l'adresse MAC de la radio d'un point d'accès ; un même SSID peut être diffusé par plusieurs points d'accès, chacun avec son BSSID ;
- **itinérance** (*roaming*) : un appareil qui se déplace passe d'un point d'accès à un autre du même réseau.

## Les générations

Depuis quelques années, les générations portent des noms commerciaux simples :

| Nom commercial | Norme IEEE | Bandes de fréquences |
|---|---|---|
| Wi-Fi 4 | 802.11n | 2,4 GHz et 5 GHz |
| Wi-Fi 5 | 802.11ac | 5 GHz |
| Wi-Fi 6 | 802.11ax | 2,4 GHz et 5 GHz |
| Wi-Fi 6E | 802.11ax | ajoute la bande des 6 GHz |
| Wi-Fi 7 | 802.11be | 2,4, 5 et 6 GHz |

Les débits annoncés sur les boîtes sont des maximums théoriques, partagés entre tous les appareils et rarement atteints en pratique. Un appareil et un point d'accès communiquent avec la meilleure norme qu'ils ont **en commun**.

## Bandes et canaux

- **2,4 GHz** : meilleure portée et meilleure traversée des murs, mais peu de place et beaucoup d'interférences (voisins, appareils Bluetooth, fours à micro-ondes).
- **5 GHz** : plus de canaux, plus de débit, portée plus courte.
- **6 GHz** : encore plus de canaux disponibles, portée plus courte, réservée aux appareils récents.

Chaque bande est découpée en **canaux**. En 2,4 GHz, les centres des canaux sont espacés de seulement 5 MHz, alors qu'un signal occupe environ 20 MHz : deux canaux proches **se recouvrent** et se gênent. La règle habituelle est de n'utiliser que les canaux **1, 6 et 11**, qui ne se recouvrent pas.

```python
def frequence_24ghz(canal):
    return 2407 + 5 * canal  # centre du canal en MHz (canaux 1 à 13)

def se_recouvrent(c1, c2, largeur=20):
    return abs(frequence_24ghz(c1) - frequence_24ghz(c2)) < largeur

for c in (1, 6, 11):
    print(f"Canal {c:>2} : {frequence_24ghz(c)} MHz")
for plan in [(1, 6, 11), (1, 3, 6)]:
    conflits = [(a, b) for i, a in enumerate(plan) for b in plan[i + 1:] if se_recouvrent(a, b)]
    print(plan, "-> recouvrements :", conflits if conflits else "aucun")
```

```text
Canal  1 : 2412 MHz
Canal  6 : 2437 MHz
Canal 11 : 2462 MHz
(1, 6, 11) -> recouvrements : aucun
(1, 3, 6) -> recouvrements : [(1, 3), (3, 6)]
```

Deux points d'accès voisins réglés sur des canaux qui se recouvrent se perturbent davantage que s'ils partageaient exactement le même canal. En 5 GHz, on peut aussi regrouper des canaux pour élargir la bande (40, 80 MHz ou plus) : plus de débit, mais moins de canaux indépendants pour les points d'accès voisins.

## Un support partagé

Sur un même canal, **un seul appareil émet à la fois**. Le Wi-Fi utilise un mécanisme d'accès appelé **CSMA/CA** : avant d'émettre, chaque appareil écoute le canal et attend qu'il soit libre, avec un petit délai aléatoire pour éviter que deux appareils partent en même temps. Conséquences pratiques :

- le débit d'un point d'accès est **partagé** entre tous ses clients ;
- un appareil éloigné, qui communique lentement, occupe le canal plus longtemps et ralentit les autres ;
- pour les postes fixes qui ont besoin de stabilité, un câble Ethernet reste préférable.

## La qualité du signal

La puissance reçue s'exprime en **dBm** (décibels-milliwatts), une valeur négative : plus elle est **proche de 0**, meilleur est le signal. À titre d'ordre de grandeur, autour de −50 dBm le signal est excellent, et en dessous de −75 à −80 dBm la connexion devient instable. Les murs épais, les surfaces métalliques et la distance affaiblissent le signal. L'outil `nmcli` (Linux) liste les réseaux visibles. Exemple illustratif, avec des noms fictifs :

```bash
nmcli -f SSID,CHAN,SIGNAL,SECURITY device wifi list
```

```text
SSID              CHAN  SIGNAL  SECURITY
Atelier-Pro       36    82      WPA3
Atelier-Invites   6     74      WPA2
Voisin-Box        6     41      WPA2
```

Ici, `SIGNAL` est un pourcentage calculé par l'outil. On remarque aussi que le réseau invités partage le canal 6 avec un voisin.

## Sécuriser un réseau Wi-Fi

Les ondes traversent les murs : n'importe qui à portée peut capter les trames. Le chiffrement est donc indispensable.

| Protocole | État |
|---|---|
| Réseau ouvert | aucun chiffrement ; à éviter, ou à réserver aux invités avec isolement |
| **WEP** | ancien, **cassé** : ne plus jamais l'utiliser |
| **WPA2** | encore très répandu ; chiffrement AES ; acceptable avec une phrase de passe robuste |
| **WPA3** | recommandé ; sa méthode d'authentification (SAE) résiste mieux aux attaques par dictionnaire hors ligne |

Chaque protocole existe en deux modes :

- **Personnel** (*PSK*, clé partagée) : une même phrase de passe pour tous. Adapté à la maison et aux très petites structures ; quand un salarié part, il faut changer la phrase de passe partout.
- **Entreprise** (**802.1X**) : chaque utilisateur s'authentifie avec ses propres identifiants ou un certificat, vérifiés par un serveur **RADIUS**. Un départ se traite en désactivant un seul compte.

La force d'une phrase de passe dépend de sa longueur et de son caractère aléatoire. Comparons le nombre de combinaisons à essayer :

```python
import math

cas = {
    "8 minuscules aléatoires": 26 ** 8,
    "12 caractères aléatoires (62 symboles)": 62 ** 12,
    "5 mots tirés au hasard parmi 7 776": 7776 ** 5,
}
for nom, combinaisons in cas.items():
    print(f"{nom:<40} environ 2^{math.log2(combinaisons):.0f} combinaisons")
```

```text
8 minuscules aléatoires                  environ 2^38 combinaisons
12 caractères aléatoires (62 symboles)   environ 2^71 combinaisons
5 mots tirés au hasard parmi 7 776       environ 2^65 combinaisons
```

Chaque bit supplémentaire double le travail d'un attaquant. Une phrase de passe faite de plusieurs mots **réellement tirés au hasard** est à la fois longue et facile à retenir.

## Bonnes pratiques

- **WPA3** (ou WPA2/WPA3 en mode mixte si d'anciens appareils l'exigent), jamais WEP ni réseau ouvert pour le personnel.
- Désactiver **WPS**, une fonction d'appairage simplifiée dont certaines variantes sont vulnérables.
- Un **réseau invités** séparé (SSID et VLAN distincts), isolé du réseau interne, avec isolement des clients entre eux.
- Changer les identifiants d'administration par défaut des points d'accès et les mettre à jour.
- Masquer le SSID n'apporte **pas** de sécurité : il reste visible dans les échanges des appareils qui s'y connectent.
- En entreprise, préférer **802.1X** et surveiller l'apparition de points d'accès non autorisés.

## À retenir

- Le Wi-Fi (IEEE 802.11) transporte des trames avec adresses MAC, sur un support radio **partagé** (CSMA/CA).
- **SSID** = nom du réseau ; **BSSID** = MAC d'une radio de point d'accès.
- 2,4 GHz : portée et interférences, canaux **1, 6, 11** ; 5 et 6 GHz : plus de canaux, portée plus courte.
- Signal en **dBm** : plus proche de 0, meilleur.
- Sécurité : **WPA3** (ou WPA2 robuste), jamais WEP ; mode Entreprise (802.1X) pour les organisations ; réseau invités isolé.

## Exercices

### Exercice 1 — Choisir les canaux

Trois points d'accès couvrent un même étage en 2,4 GHz. Le premier est sur le canal 1. Quels canaux donner aux deux autres ? Et si l'on proposait 1, 4 et 8 ?

```solution-python
def recouvrement(c1, c2):
    return abs((2407 + 5 * c1) - (2407 + 5 * c2)) < 20

for plan in [(1, 6, 11), (1, 4, 8)]:
    paires = [(a, b) for i, a in enumerate(plan) for b in plan[i + 1:] if recouvrement(a, b)]
    print(plan, paires)
# 1, 6, 11 : aucun recouvrement. 1, 4, 8 : les canaux 1 et 4 se recouvrent ;
# 4 et 8 sont séparés de 20 MHz tout juste, sans aucune marge. Le plan 1, 6, 11 est préférable.
```

```text
(1, 6, 11) []
(1, 4, 8) [(1, 4)]
```

### Exercice 2 — Personnel ou Entreprise ?

Une agence de 40 salariés, avec un turnover important, utilise un Wi-Fi WPA2-Personnel dont la phrase de passe n'a pas changé depuis trois ans. Quels risques, et que recommandez-vous ?

```solution-text
Risques : tous les anciens salariés (et toute personne à qui la phrase a été donnée) peuvent encore
se connecter ; impossible de savoir qui est connecté ni de révoquer une seule personne.
Recommandations : passer en WPA3-Entreprise (ou WPA2-Entreprise) avec 802.1X et un serveur RADIUS
relié à l'annuaire, pour que chaque départ se traite par la désactivation d'un compte ; créer un
réseau invités séparé et isolé ; à défaut, au minimum changer la phrase de passe et la renouveler
à chaque départ.
```

### Exercice 3 — Diagnostiquer la lenteur

Dans une salle de réunion, le Wi-Fi est lent alors que le signal affiché est bon (−52 dBm). Le point d'accès est en 2,4 GHz sur le canal 6 ; on détecte cinq autres réseaux sur les canaux 5, 6 et 7. Proposez des pistes.

```solution-text
Le signal est bon : le problème vient plutôt de l'encombrement du canal. Les réseaux sur 5 et 7
recouvrent le canal 6, et ceux sur 6 le partagent. Pistes : activer la bande 5 GHz (plus de canaux
libres) et y orienter les appareils compatibles ; choisir le canal 1 ou 11 s'ils sont moins chargés ;
vérifier le nombre de clients connectés à ce point d'accès ; câbler les postes fixes de la salle.
```
"""

# ---------------------------------------------------------------------------
# Module 5 — Diagnostiquer et sécuriser
# ---------------------------------------------------------------------------
M5_L1 = r"""
## Une méthode avant les outils

Face à « Internet ne marche pas », la pire stratégie consiste à essayer des choses au hasard. La méthode la plus sûre suit les couches, **du bas vers le haut** : on ne cherche pas un problème de DNS tant que le câble est débranché.

| Étape | Question | Outils |
|---|---|---|
| 1. Lien | L'interface est-elle connectée et active ? | voyants, `ip link`, état du Wi-Fi |
| 2. Adressage | Ai-je une adresse IP, un masque et une passerelle corrects ? | `ip addr`, `ip route`, `ipconfig /all` |
| 3. Réseau local | La passerelle répond-elle ? | `ping` de la passerelle, `ip neigh` |
| 4. Au-delà | Une adresse IP extérieure répond-elle ? Où le chemin s'arrête-t-il ? | `ping`, `traceroute` |
| 5. Noms | Le nom se traduit-il en adresse ? | `nslookup`, `dig` |
| 6. Service | Le port du service est-il ouvert et l'application répond-elle ? | `ss`, test de port, `curl` |

Après chaque test, notez le résultat : c'est le test qui **échoue en premier** qui localise la panne. Changez **une seule chose à la fois** et vérifiez son effet.

> Toutes les sorties de commandes de cette leçon sont des **exemples illustratifs**, construits avec des adresses de documentation ou des adresses privées, et non des mesures réelles. Les valeurs (temps, TTL, noms d'interface) varient d'une machine à l'autre.

## Inspecter sa configuration : ip

Sous Linux, la commande `ip` remplace les anciens `ifconfig` et `route`. Sous Windows, l'équivalent est `ipconfig /all`.

```bash
ip -br addr
```

```text
lo               UNKNOWN        127.0.0.1/8 ::1/128
eth0             UP             192.168.1.20/24 fe80::1c2b:3aff:fe4d:5e6f/64
```

L'option `-br` (*brief*) donne une ligne par interface : son nom, son état (`UP`, `DOWN`) et ses adresses. Les commandes associées : `ip link` (état des interfaces), `ip route` (table de routage, module 3) et `ip neigh` (cache ARP).

## Tester la joignabilité : ping

`ping` envoie des messages **ICMP Echo Request** et attend les **Echo Reply**. Il mesure le temps d'aller-retour (*RTT*) et les pertes.

```bash
ping -c 3 192.0.2.1
```

```text
PING 192.0.2.1 (192.0.2.1) 56(84) bytes of data.
64 bytes from 192.0.2.1: icmp_seq=1 ttl=63 time=12.4 ms
64 bytes from 192.0.2.1: icmp_seq=2 ttl=63 time=11.9 ms
64 bytes from 192.0.2.1: icmp_seq=3 ttl=63 time=12.1 ms

--- 192.0.2.1 ping statistics ---
3 packets transmitted, 3 received, 0% packet loss, time 2003ms
rtt min/avg/max/mdev = 11.900/12.133/12.400/0.205 ms
```

- `-c 3` limite à trois envois (sous Linux, `ping` continue sinon jusqu'à Ctrl+C ; sous Windows, il en envoie quatre par défaut) ;
- `ttl=63` est le TTL restant à l'arrivée de la réponse ;
- `0% packet loss` : aucune perte.

> Un ping sans réponse ne prouve **pas** que la machine est éteinte : beaucoup de pare-feu bloquent ICMP. À l'inverse, un ping réussi ne prouve pas que le service web fonctionne. C'est un indice, pas un verdict.

## Suivre le chemin : traceroute

`traceroute` (Linux) ou `tracert` (Windows) affiche les routeurs traversés, en exploitant le TTL (module 3) : il envoie des sondes avec un TTL de 1, 2, 3… et note qui renvoie le message ICMP « Time Exceeded ».

```bash
traceroute -n 203.0.113.10
```

```text
traceroute to 203.0.113.10 (203.0.113.10), 30 hops max, 60 byte packets
 1  192.168.1.1  0.912 ms  0.874 ms  0.861 ms
 2  198.51.100.1  8.441 ms  8.402 ms  8.395 ms
 3  * * *
 4  198.51.100.77  11.204 ms  11.187 ms  11.162 ms
 5  203.0.113.10  12.033 ms  12.010 ms  11.998 ms
```

- chaque ligne est un saut, avec trois mesures de temps ;
- `-n` évite la résolution inverse des adresses (l'affichage est plus rapide) ;
- `* * *` : ce routeur n'a pas répondu aux sondes. Ce n'est pas forcément une panne, puisque les sauts suivants répondent : beaucoup de routeurs limitent ou filtrent ces réponses.

Si toutes les lignes à partir d'un certain saut affichent `* * *`, le chemin s'arrête probablement à cet endroit (panne, filtrage ou route manquante).

## Interroger le DNS : nslookup et dig

`nslookup` existe sur Linux, macOS et Windows ; `dig` donne des réponses plus détaillées.

```bash
nslookup www.example.com
```

```text
Server:		192.168.1.1
Address:	192.168.1.1#53

Non-authoritative answer:
Name:	www.example.com
Address: 203.0.113.10
```

« Non-authoritative » signifie que la réponse vient du cache d'un résolveur et non d'un serveur faisant autorité. On peut aussi interroger un serveur précis pour comparer, par exemple `dig @192.168.1.1 www.example.com A`. Si le nom ne se résout pas mais que l'adresse IP répond au ping, le problème est dans la résolution de noms (serveur DNS mal configuré, injoignable ou enregistrement absent).

## Les ports à l'écoute : ss

`ss` (*socket statistics*) liste les sockets de la machine. Sous Windows, on utilise `netstat -an`.

```bash
ss -tln
```

```text
State   Recv-Q  Send-Q  Local Address:Port  Peer Address:Port
LISTEN  0       128           0.0.0.0:22         0.0.0.0:*
LISTEN  0       511         127.0.0.1:5432       0.0.0.0:*
LISTEN  0       511                 *:443              *:*
```

Options : `-t` TCP, `-u` UDP, `-l` sockets en écoute, `-n` numéros de port (pas de noms), `-p` programme associé (nécessite souvent les droits d'administration). Lecture :

- `0.0.0.0:22` : SSH écoute sur **toutes** les interfaces IPv4 ;
- `127.0.0.1:5432` : PostgreSQL n'écoute que sur la boucle locale ; il est **injoignable depuis le réseau**, ce qui est souvent voulu… ou la cause d'une panne ;
- `*:443` : écoute sur toutes les adresses, IPv4 et IPv6.

## Tester un port depuis un programme

Pour savoir si un service TCP répond, on peut tenter une connexion. Ce script le fait sur la boucle locale : un port avec un serveur en écoute, et un port sans service.

```python
import errno
import socket

ecoute = socket.socket()
ecoute.bind(("127.0.0.1", 0))
ecoute.listen()
port_ouvert = ecoute.getsockname()[1]

temporaire = socket.socket()
temporaire.bind(("127.0.0.1", 0))
port_ferme = temporaire.getsockname()[1]
temporaire.close()  # plus personne n'écoute sur ce port

def tester(port):
    with socket.socket() as s:
        s.settimeout(2)
        code = s.connect_ex(("127.0.0.1", port))
    return "ouvert" if code == 0 else f"fermé ({errno.errorcode[code]})"

print("Port avec serveur :", tester(port_ouvert))
print("Port sans service :", tester(port_ferme))
ecoute.close()
```

```text
Port avec serveur : ouvert
Port sans service : fermé (ECONNREFUSED)
```

Trois résultats sont possibles face à une vraie machine distante :

- **connexion établie** : le service écoute et le chemin est ouvert ;
- **connexion refusée** (`ECONNREFUSED`) : la machine est joignable mais rien n'écoute sur ce port ;
- **délai dépassé** : aucune réponse, souvent un pare-feu qui jette les paquets, ou une machine injoignable.

> Ne testez les ports que de machines dont vous êtes responsable ou pour lesquelles vous avez une autorisation écrite : sonder le réseau d'autrui peut être illégal.

## Résumé des commandes

| Besoin | Linux | Windows |
|---|---|---|
| Adresses et interfaces | `ip addr`, `ip link` | `ipconfig /all` |
| Table de routage | `ip route` | `route print` |
| Cache ARP | `ip neigh` | `arp -a` |
| Joignabilité | `ping` | `ping` |
| Chemin | `traceroute` | `tracert` |
| DNS | `dig`, `nslookup` | `nslookup` |
| Ports et connexions | `ss` | `netstat -an` |

## À retenir

- Diagnostiquez **du bas vers le haut** : lien, adressage, passerelle, Internet, DNS, service.
- `ip addr` / `ip route` / `ip neigh` montrent la configuration ; `ipconfig /all` sous Windows.
- `ping` teste la joignabilité (ICMP), `traceroute` le chemin (TTL) ; un ICMP bloqué n'est pas une panne.
- `nslookup` / `dig` testent la résolution de noms ; `ss -tln` liste les ports en écoute.
- Connexion **refusée** = machine joignable sans service ; **délai dépassé** = filtrage ou machine injoignable.

## Exercices

### Exercice 1 — Localiser la panne

Un poste réussit `ping 192.168.1.1` (sa passerelle) et `ping 203.0.113.10`, mais `ping www.example.com` affiche « Name or service not known ». Quelle couche est en cause, et que vérifiez-vous ?

```solution-text
La connectivité IP fonctionne jusqu'à Internet (la passerelle et une adresse extérieure répondent).
Seule la traduction du nom échoue : c'est la résolution DNS.
À vérifier : les serveurs DNS configurés (ipconfig /all, ou le résolveur indiqué par le système),
qu'ils répondent (nslookup www.example.com <serveur>), le fichier hosts, et l'option DNS distribuée
par le serveur DHCP.
```

### Exercice 2 — Lire ss

Une application web sur le serveur ne répond pas depuis les postes, mais `curl http://127.0.0.1:8080` fonctionne sur le serveur lui-même. `ss -tln` affiche `LISTEN 0 511 127.0.0.1:8080 0.0.0.0:*`. Expliquez.

```solution-text
L'application n'écoute que sur l'adresse de bouclage 127.0.0.1 : elle n'accepte que les connexions
venant du serveur lui-même. Les postes du réseau ne peuvent pas la joindre (connexion refusée).
Il faut la configurer pour écouter sur l'adresse du serveur sur le réseau, ou sur 0.0.0.0, puis
vérifier que le pare-feu autorise le port 8080 depuis les postes concernés.
```

### Exercice 3 — Ordonner les tests

Remettez ces tests dans un ordre logique de diagnostic : `nslookup intranet.example.com`, vérifier le voyant de la carte réseau, `ping` de la passerelle, `ip addr`, test du port 443 du serveur intranet, `ping` de l'adresse IP du serveur intranet.

```solution-text
1. Vérifier le voyant de la carte réseau (couche 1).
2. ip addr (adresse, masque : couche 3 locale).
3. ping de la passerelle (réseau local).
4. ping de l'adresse IP du serveur intranet (routage jusqu'au serveur).
5. nslookup intranet.example.com (résolution du nom).
6. Test du port 443 du serveur intranet (service applicatif).
```
"""

M5_L2 = r"""
## Pourquoi sécuriser le réseau ?

Un réseau relie des machines : c'est aussi un chemin pour les attaquants. Une machine infectée peut tenter d'en contaminer d'autres, un service exposé par erreur peut être découvert en quelques heures par des robots qui balaient Internet. La sécurité réseau repose sur quelques principes simples :

- **moindre privilège** : n'autoriser que les flux nécessaires ;
- **défense en profondeur** : plusieurs barrières indépendantes plutôt qu'une seule ;
- **segmentation** : limiter ce qu'une machine compromise peut atteindre ;
- **chiffrement** : protéger les données qui transitent par des réseaux non maîtrisés.

## Le pare-feu

Un **pare-feu** (*firewall*) examine les paquets et décide de les **autoriser** ou de les **bloquer** selon des **règles**. Une règle porte en général sur l'interface ou la zone, les adresses source et destination, le protocole et le port de destination.

Deux principes de fonctionnement :

- les règles sont examinées **dans l'ordre** ; la **première** qui correspond s'applique ;
- une **politique par défaut** s'applique quand aucune règle ne correspond. La bonne pratique est le **refus par défaut** (*default deny*) : tout ce qui n'est pas explicitement autorisé est bloqué.

```python
import ipaddress

REGLES = [
    ("autoriser", "192.168.10.0/24", "tcp", 22),    # SSH depuis le réseau d'administration
    ("autoriser", "0.0.0.0/0",       "tcp", 443),   # HTTPS pour tout le monde
    ("bloquer",   "192.168.30.0/24", "tcp", None),  # invités : rien d'autre en TCP
]
POLITIQUE_PAR_DEFAUT = "bloquer"

def filtrer(source, protocole, port):
    adresse = ipaddress.ip_address(source)
    for numero, (action, reseau, proto, port_regle) in enumerate(REGLES, start=1):
        if (adresse in ipaddress.ip_network(reseau) and proto == protocole
                and port_regle in (None, port)):
            return f"{action} (règle {numero})"
    return f"{POLITIQUE_PAR_DEFAUT} (politique par défaut)"

for paquet in [("192.168.10.5", "tcp", 22), ("192.168.30.7", "tcp", 22),
               ("192.168.30.7", "tcp", 443), ("198.51.100.9", "tcp", 3389),
               ("192.168.10.5", "udp", 53)]:
    print(f"{paquet[0]:<13} {paquet[1]}/{paquet[2]:<5} -> {filtrer(*paquet)}")
```

```text
192.168.10.5  tcp/22    -> autoriser (règle 1)
192.168.30.7  tcp/22    -> bloquer (règle 3)
192.168.30.7  tcp/443   -> autoriser (règle 2)
198.51.100.9  tcp/3389  -> bloquer (politique par défaut)
192.168.10.5  udp/53    -> bloquer (politique par défaut)
```

Observez le troisième paquet : un invité vers le port 443 est **autorisé**, car la règle 2 passe avant la règle 3. L'ordre des règles change le résultat. Si l'on voulait interdire HTTPS aux invités vers ce serveur, la règle de blocage devrait être placée avant.

## Pare-feu à états

Un pare-feu simple (dit **sans état**) juge chaque paquet isolément. Les pare-feu modernes sont **à états** (*stateful*) : ils suivent les connexions. Quand un poste interne ouvre une connexion vers l'extérieur, les paquets de **réponse** sont automatiquement acceptés, sans règle entrante dédiée. Les paquets entrants qui ne correspondent à aucune connexion connue sont, eux, soumis aux règles (et bloqués par défaut).

## Le pare-feu d'une machine

Chaque serveur et chaque poste devrait avoir son propre pare-feu local, en plus du pare-feu du réseau. Sous Ubuntu, **ufw** (*Uncomplicated Firewall*) simplifie la configuration. Exemple (commandes d'administration, non exécutées ici) :

```bash
sudo ufw default deny incoming
sudo ufw default allow outgoing
sudo ufw allow from 192.168.10.0/24 to any port 22 proto tcp
sudo ufw allow 443/tcp
sudo ufw enable
sudo ufw status verbose
```

> Sur une machine distante, autorisez SSH **avant** d'activer le pare-feu : sinon vous perdez immédiatement l'accès.

Sous Windows, le pare-feu Windows Defender joue ce rôle, avec des profils différents selon le type de réseau (domaine, privé, public).

## La segmentation

Un réseau « à plat », où toutes les machines se voient, laisse un attaquant rebondir librement d'une machine à l'autre (on parle de **mouvement latéral**). La **segmentation** découpe le réseau en **zones** de confiance différente, en général une par VLAN et par sous-réseau, reliées par un routeur ou un pare-feu qui filtre les flux entre zones.

| Zone | Exemples | Accès typiques |
|---|---|---|
| Postes du personnel | PC, portables | vers les serveurs internes et Internet |
| Serveurs | fichiers, applications | depuis les postes, sur des ports précis |
| **DMZ** | site web public, messagerie | depuis Internet sur des ports précis ; peu d'accès vers l'interne |
| Invités | visiteurs | Internet uniquement |
| Objets connectés | caméras, imprimantes | presque rien : vers leur serveur de gestion |
| Administration | interfaces des équipements | depuis quelques postes d'administration seulement |

La **DMZ** (*zone démilitarisée*) accueille les services exposés à Internet : s'ils sont compromis, l'attaquant n'est pas directement dans le réseau interne.

On formalise les autorisations dans une **matrice de flux** : pour chaque paire de zones, les protocoles et ports permis. Tout ce qui n'y figure pas est bloqué.

## Les VPN

Un **VPN** (*Virtual Private Network*) crée un **tunnel chiffré** à travers un réseau non maîtrisé, en général Internet. Deux usages principaux :

- **site à site** : relier le réseau d'une agence à celui du siège, comme s'ils étaient directement connectés ;
- **accès distant** : permettre à un salarié en déplacement d'accéder au réseau de l'entreprise.

Technologies courantes : **IPsec** (très répandu entre équipements), **WireGuard** (récent, configuration réduite) et **OpenVPN** (fondé sur TLS). Points d'attention :

- le VPN donne accès au réseau interne : il faut une **authentification forte** (certificat, double facteur) et des droits limités au nécessaire ;
- en **split tunneling**, seul le trafic destiné à l'entreprise passe dans le tunnel ; le reste sort directement ;
- un VPN commercial grand public déplace la confiance vers le fournisseur : il ne rend ni anonyme ni invulnérable.

## Autres bonnes pratiques

- **Fermer** les services inutiles : chaque port ouvert est une porte de plus (`ss -tln` pour les recenser).
- Remplacer les protocoles en clair (Telnet, FTP, HTTP pour l'administration) par leurs versions chiffrées (SSH, SFTP, HTTPS).
- Ne jamais exposer directement sur Internet des services d'administration (SSH avec mot de passe, bureau à distance) : passer par un VPN, utiliser des clés.
- Mettre à jour les équipements réseau, changer les mots de passe par défaut.
- **Journaliser** : les journaux du pare-feu, du DHCP et du DNS sont précieux pour comprendre un incident.
- Contrôler l'accès au réseau lui-même : 802.1X sur les ports et le Wi-Fi, ports inutilisés désactivés.

Les approches dites « zero trust » prolongent ces idées : ne plus faire confiance à une machine parce qu'elle est « à l'intérieur », mais vérifier l'identité et l'état de chaque accès.

## À retenir

- Pare-feu : règles lues **dans l'ordre**, la première qui correspond s'applique ; **refus par défaut**.
- Un pare-feu **à états** accepte automatiquement les réponses des connexions établies.
- **Segmentez** : zones (VLAN + sous-réseaux) et matrice de flux ; la **DMZ** isole les services publics.
- Un **VPN** chiffre un tunnel (site à site ou accès distant) ; il exige une authentification forte.
- Fermez les services inutiles, chiffrez l'administration, mettez à jour, journalisez.

## Exercices

### Exercice 1 — L'ordre des règles

Un administrateur écrit : 1) autoriser TCP/443 depuis 0.0.0.0/0 ; 2) bloquer tout depuis 203.0.113.0/24. Il pense avoir bloqué le réseau 203.0.113.0/24. Qu'en est-il pour `203.0.113.66` vers le port 443 ? Corrigez.

```solution-python
import ipaddress

def filtrer(regles, source, port):
    for action, reseau, port_regle in regles:
        if ipaddress.ip_address(source) in ipaddress.ip_network(reseau) and port_regle in (None, port):
            return action
    return "bloquer (défaut)"

avant = [("autoriser", "0.0.0.0/0", 443), ("bloquer", "203.0.113.0/24", None)]
apres = [("bloquer", "203.0.113.0/24", None), ("autoriser", "0.0.0.0/0", 443)]
print("Avant :", filtrer(avant, "203.0.113.66", 443))
print("Après :", filtrer(apres, "203.0.113.66", 443))
```

```text
Avant : autoriser
Après : bloquer
```

### Exercice 2 — Matrice de flux

Une petite entreprise a quatre zones : Personnel, Serveurs (un serveur de fichiers SMB sur TCP/445 et un intranet HTTPS), Invités, Caméras (enregistrées par un enregistreur situé dans la zone Serveurs, port TCP/554). Proposez les flux autorisés.

```solution-text
- Personnel -> Serveurs : TCP/445 (fichiers), TCP/443 (intranet).
- Personnel -> Internet : TCP/443 et TCP/80, DNS vers le résolveur interne.
- Invités -> Internet : TCP/443 et TCP/80, DNS ; aucun accès aux autres zones internes.
- Serveurs (enregistreur) -> Caméras : TCP/554.
- Caméras -> tout le reste : rien (sauf éventuellement NTP et les mises à jour vers un serveur précis).
- Administration des équipements : depuis un ou deux postes d'administration seulement.
Tout le reste : bloqué par défaut.
```

### Exercice 3 — Accès à distance

Un prestataire demande que le bureau à distance (RDP, TCP/3389) d'un serveur soit ouvert sur Internet « pour intervenir plus vite ». Que proposez-vous ?

```solution-text
Refuser l'ouverture directe : un service d'administration exposé sur Internet est une cible
permanente (essais de mots de passe, failles). Proposer un accès VPN nominatif pour le prestataire,
avec authentification forte (double facteur), limité au seul serveur et au seul port nécessaires,
idéalement activé seulement pendant les interventions et journalisé.
```
"""

M5_L3 = r"""
## Le contexte

L'**Atelier Lumen** (entreprise fictive) fabrique des luminaires. Il s'installe dans de nouveaux locaux et vous confie son réseau. Vous disposez du bloc privé `10.42.0.0/23` pour IPv4 et du préfixe `2001:db8:42::/48` (préfixe de documentation, qui tient lieu ici de préfixe attribué par l'opérateur) pour IPv6.

Les besoins exprimés :

| Service | VLAN | Machines à prévoir (avec marge) |
|---|---|---|
| Wi-Fi invités | 50 | 100 |
| Bureaux (personnel) | 10 | 70 |
| Atelier (postes de production) | 20 | 35 |
| Objets connectés (caméras, imprimantes) | 40 | 20 |
| Direction | 15 | 12 |
| Serveurs | 30 | 10 |
| Liaison routeur ↔ pare-feu | — | 2 |

Le mini-projet comporte deux parties : **concevoir** le plan d'adressage, puis **diagnostiquer** une panne signalée quelques semaines après la mise en service. Essayez chaque étape avant de lire la solution proposée.

## Partie 1 — Étape 1 : choisir les préfixes et répartir le bloc

Pour chaque besoin, on cherche le plus petit préfixe dont le nombre d'hôtes (2^h − 2) suffit, puis on attribue du plus grand au plus petit (VLSM, module 2). Vérifions d'abord que tout tient dans le /23 :

```python
import ipaddress
import math

besoins = {"Invités": 100, "Bureaux": 70, "Atelier": 35, "Objets": 20,
           "Direction": 12, "Serveurs": 10, "Liaison": 2}

def prefixe_pour(nb):
    return 32 - math.ceil(math.log2(nb + 2))

total = sum(2 ** (32 - prefixe_pour(nb)) for nb in besoins.values())
bloc = ipaddress.ip_network("10.42.0.0/23")
print("Adresses nécessaires :", total, "/ disponibles :", bloc.num_addresses)

libre = bloc.network_address
plan = {}
for nom, nb in sorted(besoins.items(), key=lambda item: item[1], reverse=True):
    reseau = ipaddress.ip_network(f"{libre}/{prefixe_pour(nb)}")
    plan[nom] = reseau
    libre = reseau.broadcast_address + 1
    hotes = list(reseau.hosts())
    print(f"{nom:<10} {str(reseau):<15} masque {str(reseau.netmask):<15} "
          f"hôtes {hotes[0]} - {hotes[-1]} ({len(hotes)})  broadcast {reseau.broadcast_address}")
print("Première adresse libre restante :", libre)
```

```text
Adresses nécessaires : 388 / disponibles : 512
Invités    10.42.0.0/25    masque 255.255.255.128 hôtes 10.42.0.1 - 10.42.0.126 (126)  broadcast 10.42.0.127
Bureaux    10.42.0.128/25  masque 255.255.255.128 hôtes 10.42.0.129 - 10.42.0.254 (126)  broadcast 10.42.0.255
Atelier    10.42.1.0/26    masque 255.255.255.192 hôtes 10.42.1.1 - 10.42.1.62 (62)  broadcast 10.42.1.63
Objets     10.42.1.64/27   masque 255.255.255.224 hôtes 10.42.1.65 - 10.42.1.94 (30)  broadcast 10.42.1.95
Direction  10.42.1.96/28   masque 255.255.255.240 hôtes 10.42.1.97 - 10.42.1.110 (14)  broadcast 10.42.1.111
Serveurs   10.42.1.112/28  masque 255.255.255.240 hôtes 10.42.1.113 - 10.42.1.126 (14)  broadcast 10.42.1.127
Liaison    10.42.1.128/30  masque 255.255.255.252 hôtes 10.42.1.129 - 10.42.1.130 (2)  broadcast 10.42.1.131
Première adresse libre restante : 10.42.1.132
```

Le plan utilise 388 adresses sur 512 : il reste une réserve de `10.42.1.132` à `10.42.1.255` pour une extension future.

## Étape 2 : vérifier le plan

Un plan se vérifie avant d'être déployé : chaque sous-réseau doit être inclus dans le bloc, et aucun ne doit en chevaucher un autre.

```python
import ipaddress
from itertools import combinations

bloc = ipaddress.ip_network("10.42.0.0/23")
plan = {nom: ipaddress.ip_network(t) for nom, t in {
    "Invités": "10.42.0.0/25", "Bureaux": "10.42.0.128/25", "Atelier": "10.42.1.0/26",
    "Objets": "10.42.1.64/27", "Direction": "10.42.1.96/28", "Serveurs": "10.42.1.112/28",
    "Liaison": "10.42.1.128/30"}.items()}

print("Inclus dans le bloc :", all(r.subnet_of(bloc) for r in plan.values()))
conflits = [(a, b) for (a, ra), (b, rb) in combinations(plan.items(), 2) if ra.overlaps(rb)]
print("Chevauchements :", conflits if conflits else "aucun")
reste = [r for r in bloc.address_exclude(ipaddress.ip_network("10.42.0.0/24"))]
libres = list(ipaddress.collapse_addresses(
    n for r in reste for n in r.subnets(new_prefix=30)
    if not any(n.overlaps(p) for p in plan.values())))
print("Espace libre :", [str(r) for r in libres])
```

```text
Inclus dans le bloc : True
Chevauchements : aucun
Espace libre : ['10.42.1.132/30', '10.42.1.136/29', '10.42.1.144/28', '10.42.1.160/27', '10.42.1.192/26']
```

L'espace libre se décompose en cinq blocs alignés, du /30 au /26 (de `10.42.1.132` à `10.42.1.255`) : c'est là que l'on placera de futurs sous-réseaux.

## Étape 3 : conventions et DHCP

Fixez des **conventions** et appliquez-les partout : c'est ce qui rend un réseau facile à dépanner.

- **Passerelle** : la **première** adresse utilisable de chaque sous-réseau (le routeur ou le pare-feu, sur l'interface du VLAN).
- **Adresses fixes** (serveurs, imprimantes, équipements) : en début de plage, après la passerelle.
- **Étendue DHCP** : le reste de la plage ; un **relais DHCP** sur le pare-feu transmet les demandes de chaque VLAN au serveur DHCP placé dans le VLAN Serveurs.
- **DNS** : le serveur interne `10.42.1.114` (VLAN Serveurs), qui transmet les requêtes extérieures à un résolveur ; le DHCP distribue cette adresse à tous les VLAN, sauf aux invités qui reçoivent un résolveur public.

```python
import ipaddress

def fiche(nom, reseau_texte, nb_fixes):
    reseau = ipaddress.ip_network(reseau_texte)
    hotes = list(reseau.hosts())
    passerelle = hotes[0]
    fixes = hotes[1:1 + nb_fixes]
    dhcp = hotes[1 + nb_fixes:]
    plage_fixes = f"{fixes[0]} - {fixes[-1]}" if fixes else "aucune"
    print(f"{nom:<9} passerelle {str(passerelle):<11} fixes {plage_fixes:<25} "
          f"DHCP {dhcp[0]} - {dhcp[-1]} ({len(dhcp)} baux)")

fiche("Invités", "10.42.0.0/25", 0)
fiche("Bureaux", "10.42.0.128/25", 10)
fiche("Atelier", "10.42.1.0/26", 5)
fiche("Objets", "10.42.1.64/27", 8)
fiche("Direction", "10.42.1.96/28", 2)
```

```text
Invités   passerelle 10.42.0.1   fixes aucune                    DHCP 10.42.0.2 - 10.42.0.126 (125 baux)
Bureaux   passerelle 10.42.0.129 fixes 10.42.0.130 - 10.42.0.139 DHCP 10.42.0.140 - 10.42.0.254 (115 baux)
Atelier   passerelle 10.42.1.1   fixes 10.42.1.2 - 10.42.1.6     DHCP 10.42.1.7 - 10.42.1.62 (56 baux)
Objets    passerelle 10.42.1.65  fixes 10.42.1.66 - 10.42.1.73   DHCP 10.42.1.74 - 10.42.1.94 (21 baux)
Direction passerelle 10.42.1.97  fixes 10.42.1.98 - 10.42.1.99   DHCP 10.42.1.100 - 10.42.1.110 (11 baux)
```

Le VLAN Serveurs n'a pas d'étendue DHCP : toutes ses machines ont une adresse fixe (`10.42.1.113` pour la passerelle, puis `10.42.1.114` pour le DNS et le DHCP, `10.42.1.115` pour les fichiers…). La liaison `10.42.1.128/30` relie le pare-feu (`10.42.1.129`) au routeur de l'opérateur (`10.42.1.130`).

## Étape 4 : IPv6

En IPv6, chaque VLAN reçoit simplement un /64 pris dans le /48. Convention lisible : le numéro de VLAN écrit dans le quatrième groupe.

```python
import ipaddress

site = ipaddress.ip_network("2001:db8:42::/48")
for vlan, nom in [(10, "Bureaux"), (15, "Direction"), (20, "Atelier"),
                  (30, "Serveurs"), (40, "Objets"), (50, "Invités")]:
    lan = ipaddress.ip_network(f"2001:db8:42:{vlan}::/64")
    passerelle = lan.network_address + 1
    print(f"VLAN {vlan:<3} {nom:<10} {lan}  passerelle {passerelle}  dans le site : {lan.subnet_of(site)}")
```

```text
VLAN 10  Bureaux    2001:db8:42:10::/64  passerelle 2001:db8:42:10::1  dans le site : True
VLAN 15  Direction  2001:db8:42:15::/64  passerelle 2001:db8:42:15::1  dans le site : True
VLAN 20  Atelier    2001:db8:42:20::/64  passerelle 2001:db8:42:20::1  dans le site : True
VLAN 30  Serveurs   2001:db8:42:30::/64  passerelle 2001:db8:42:30::1  dans le site : True
VLAN 40  Objets     2001:db8:42:40::/64  passerelle 2001:db8:42:40::1  dans le site : True
VLAN 50  Invités    2001:db8:42:50::/64  passerelle 2001:db8:42:50::1  dans le site : True
```

Les postes obtiennent leurs adresses par SLAAC à partir des annonces du routeur ; les serveurs reçoivent des adresses fixes.

## Étape 5 : la matrice de flux

| Source → destination | Autorisé |
|---|---|
| Bureaux, Direction → Serveurs | DNS (UDP/TCP 53), fichiers (TCP 445), intranet (TCP 443) |
| Atelier → Serveurs | DNS, intranet (TCP 443) |
| Bureaux, Direction, Atelier → Internet | HTTP/HTTPS (TCP 80, 443) |
| Invités → Internet | HTTP/HTTPS, DNS vers le résolveur public ; **rien** vers l'interne |
| Serveurs → Objets | gestion des caméras et des imprimantes, sur les ports nécessaires |
| Objets → reste | rien, sauf vers le serveur de gestion |
| Direction → Atelier | aucun besoin : bloqué |
| Tout le reste | **bloqué par défaut** |

## Partie 2 — La panne

Trois semaines après la mise en service, un salarié du VLAN Bureaux appelle : « Je n'ai plus accès à l'intranet ni à Internet depuis mon poste. Mes collègues n'ont aucun problème. » Le technicien précédent a « dépanné » ce poste la semaine dernière en lui donnant une **adresse fixe**.

Puisque les collègues fonctionnent, la panne est probablement **propre à ce poste**. On suit la méthode du module 5, de bas en haut. Les sorties ci-dessous sont des **exemples illustratifs** du scénario.

**Couches 1 et 2 — le lien.** Le voyant est allumé et l'interface est active :

```text
$ ip -br link
lo     UNKNOWN  00:00:00:00:00:00 <LOOPBACK,UP,LOWER_UP>
eth0   UP       02:00:00:00:00:a7 <BROADCAST,MULTICAST,UP,LOWER_UP>
```

**Couche 3 — la configuration.**

```text
$ ip -br addr show eth0
eth0   UP   10.42.0.200/24
$ ip route
default via 10.42.0.1 dev eth0
10.42.0.0/24 dev eth0 proto kernel scope link src 10.42.0.200
```

Il est temps de comparer cette configuration au plan. Écrivons un petit vérificateur :

```python
import ipaddress

PLAN_BUREAUX = ipaddress.ip_network("10.42.0.128/25")
PASSERELLE_ATTENDUE = ipaddress.ip_address("10.42.0.129")
DNS_ATTENDU = ipaddress.ip_address("10.42.1.114")

def verifier(adresse, passerelle, dns):
    poste = ipaddress.ip_interface(adresse)
    gw = ipaddress.ip_address(passerelle)
    problemes = []
    if poste.network != PLAN_BUREAUX:
        problemes.append(f"réseau {poste.network} au lieu de {PLAN_BUREAUX} (masque {poste.netmask})")
    if poste.ip not in PLAN_BUREAUX:
        problemes.append(f"adresse {poste.ip} hors du VLAN Bureaux")
    if gw not in poste.network:
        problemes.append(f"passerelle {gw} injoignable depuis {poste.network}")
    if gw != PASSERELLE_ATTENDUE:
        problemes.append(f"passerelle {gw} au lieu de {PASSERELLE_ATTENDUE}")
    if ipaddress.ip_address(dns) != DNS_ATTENDU:
        problemes.append(f"DNS {dns} au lieu de {DNS_ATTENDU}")
    return problemes or ["configuration conforme au plan"]

print("Poste en panne :")
for p in verifier("10.42.0.200/24", "10.42.0.1", "10.42.1.114"):
    print(" -", p)
print("Poste d'un collègue :")
for p in verifier("10.42.0.163/25", "10.42.0.129", "10.42.1.114"):
    print(" -", p)
```

```text
Poste en panne :
 - réseau 10.42.0.0/24 au lieu de 10.42.0.128/25 (masque 255.255.255.0)
 - passerelle 10.42.0.1 au lieu de 10.42.0.129
Poste d'un collègue :
 - configuration conforme au plan
```

**Analyse.** Le poste a reçu un masque **/24** au lieu de **/25** et la passerelle `10.42.0.1`, au lieu de `10.42.0.129`. Son adresse `10.42.0.200` est en outre située dans l'étendue DHCP du VLAN (`10.42.0.140` à `10.42.0.254`) : le serveur DHCP pourrait l'attribuer à un autre poste et provoquer un conflit d'adresses. Or `10.42.0.1` est la passerelle du VLAN **Invités** : sur le VLAN Bureaux, personne ne répond à cette adresse. Vérifions-le (exemple illustratif) :

```text
$ ping -c 2 10.42.0.1
PING 10.42.0.1 (10.42.0.1) 56(84) bytes of data.
From 10.42.0.200 icmp_seq=1 Destination Host Unreachable
From 10.42.0.200 icmp_seq=2 Destination Host Unreachable

--- 10.42.0.1 ping statistics ---
2 packets transmitted, 0 received, +2 errors, 100% packet loss, time 1015ms
$ ip neigh show 10.42.0.1
10.42.0.1 dev eth0 FAILED
```

« Destination Host Unreachable » émis par le poste lui-même et l'entrée ARP en `FAILED` confirment le diagnostic : la requête ARP pour la passerelle reste sans réponse (module 3). Toutes les destinations hors du /24 partent vers une passerelle inexistante ; et à cause du masque trop large, le poste croit même que les adresses `10.42.0.1` à `10.42.0.127` (le VLAN Invités) sont ses voisines directes.

**Correction.** La bonne pratique est de **remettre le poste en DHCP** : il reçoit alors automatiquement la bonne adresse, le bon masque, la bonne passerelle et le bon DNS. Si une adresse fixe est vraiment nécessaire, on la prend dans la zone des adresses fixes du VLAN (`10.42.0.130` à `10.42.0.139`), avec le masque `/25` et la passerelle `10.42.0.129`, ou mieux, on crée une **réservation DHCP**.

**Vérification après correction** (exemple illustratif) : on refait les tests dans le même ordre.

```text
$ ip -br addr show eth0
eth0   UP   10.42.0.171/25
$ ping -c 1 10.42.0.129
64 bytes from 10.42.0.129: icmp_seq=1 ttl=64 time=0.41 ms
$ nslookup intranet.example.com
Server:		10.42.1.114
Address:	10.42.1.114#53

Name:	intranet.example.com
Address: 10.42.1.116
```

La passerelle répond, le nom de l'intranet se résout via le DNS interne : la panne est résolue. Il reste à la **documenter** (symptôme, cause, correction) et à rappeler la règle : pas d'adresse fixe en dehors des plages prévues.

## Pour aller plus loin

Prolongez le projet par vous-même :

1. Le VLAN Atelier doit accueillir 30 postes supplémentaires. Le /26 ne suffit plus et il faudrait un /25 : en reste-t-il un entièrement libre dans le bloc ? Comparez deux solutions (créer un second VLAN atelier dans `10.42.1.192/26`, ou renuméroter) et leurs inconvénients.
2. Écrivez avec `ipaddress` un script qui vérifie qu'une liste de réservations DHCP (MAC, adresse) tombe bien dans les zones fixes de chaque VLAN.
3. Rédigez les règles du pare-feu correspondant à la matrice de flux, dans un ordre correct, et testez-les avec le simulateur de la leçon précédente.
4. Imaginez une seconde panne : un poste de l'atelier résout bien les noms, joint la passerelle, mais n'ouvre pas l'intranet ; `ss` sur le serveur intranet montre `127.0.0.1:443`. Rédigez le diagnostic.

## À retenir

- Un plan d'adressage se construit à partir des **besoins** (avec marge), en **VLSM** du plus grand au plus petit, et se **vérifie** (inclusion, chevauchements, réserve).
- Des **conventions** constantes (passerelle en première adresse, zone fixe, étendue DHCP) facilitent l'exploitation et le dépannage.
- En IPv6, un **/64 par VLAN**, numéroté de façon lisible.
- La **matrice de flux** traduit la segmentation en règles de pare-feu, avec refus par défaut.
- Le diagnostic suit les couches **de bas en haut**, compare la configuration au **plan**, corrige une seule chose, revérifie et documente.
"""

# ---------------------------------------------------------------------------
# Quiz
# ---------------------------------------------------------------------------
QUIZ_M3 = [
    ("single", "À quoi sert ARP ?", None,
     ["Traduire un nom de domaine en adresse IP", "Trouver l'adresse MAC correspondant à une adresse IPv4 du réseau local",
      "Attribuer une adresse IP automatiquement", "Choisir la meilleure route vers Internet"], [1],
     "ARP fait le lien entre couche 3 et couche 2 : il obtient la MAC d'une adresse IPv4 située sur le même réseau local, pour construire la trame. Le DNS traduit les noms, DHCP attribue les adresses."),
    ("single", "Comment est envoyée une requête ARP ?", None,
     ["En unicast vers le routeur", "En multicast vers les serveurs DNS",
      "Via TCP sur le port 80", "En broadcast à toutes les machines du réseau local"], [3],
     "L'émetteur ne connaît pas encore la MAC de la cible : il diffuse la question à tout le réseau local (ff:ff:ff:ff:ff:ff). Seule la machine concernée répond, en unicast."),
    ("single", "Le PC 192.168.1.20/24 (passerelle 192.168.1.1) envoie un paquet à 203.0.113.10. Pour quelle adresse fait-il une requête ARP ?", None,
     ["203.0.113.10", "192.168.1.255", "192.168.1.1", "Aucune, ARP ne sert qu'en IPv6"], [2],
     "203.0.113.10 n'est pas dans 192.168.1.0/24 : la trame doit partir vers la passerelle, dont le PC cherche la MAC. L'adresse IP de destination du paquet reste 203.0.113.10."),
    ("multiple", "Lorsqu'un paquet traverse un routeur, qu'est-ce qui change ?", None,
     ["Les adresses MAC source et destination", "L'adresse IP de destination (hors NAT)",
      "Le TTL, diminué de 1", "Le contenu HTTP"], [0, 2],
     "Le routeur crée une nouvelle trame pour le lien suivant (nouvelles MAC) et décrémente le TTL. Les adresses IP restent celles des extrémités (sauf NAT) et le contenu applicatif n'est pas touché."),
    ("single", "Une table contient 0.0.0.0/0, 10.0.0.0/8 et 10.1.0.0/16. Quelle route est utilisée pour 10.1.2.3 ?", None,
     ["0.0.0.0/0", "10.0.0.0/8", "10.1.0.0/16", "La première ligne de la table"], [2],
     "Les trois routes correspondent ; la règle du préfixe le plus long retient la plus précise, 10.1.0.0/16. L'ordre des lignes n'intervient pas."),
    ("single", "Que se passe-t-il quand le TTL d'un paquet atteint 0 dans un routeur ?", None,
     ["Le paquet est jeté et un ICMP Time Exceeded est envoyé à l'émetteur", "Le paquet est renvoyé vers la route par défaut",
      "Le TTL est remis à 64", "Le paquet est fragmenté"], [0],
     "Le TTL empêche un paquet de tourner indéfiniment dans une boucle. Le routeur qui le fait tomber à 0 le jette et prévient l'émetteur ; traceroute exploite ce mécanisme."),
    ("true_false", "La passerelle par défaut d'une machine peut se trouver dans un autre réseau que le sien.", None,
     ["Vrai", "Faux"], [1],
     "La machine doit pouvoir joindre sa passerelle directement, par ARP sur le réseau local. Une passerelle hors du réseau de l'interface est injoignable et la configuration ne fonctionne pas."),
    ("single", "Quel est l'ordre des messages DHCP ?", None,
     ["Request, Offer, Discover, Ack", "Discover, Request, Offer, Ack",
      "Discover, Offer, Request, Ack", "Offer, Discover, Ack, Request"], [2],
     "DORA : le client cherche (Discover), le serveur propose (Offer), le client accepte (Request), le serveur confirme (Ack)."),
    ("single", "Quel enregistrement DNS associe un nom à une adresse IPv6 ?", None,
     ["A", "MX", "PTR", "AAAA"], [3],
     "AAAA porte une adresse IPv6 (128 bits, quatre fois plus qu'une adresse IPv4, d'où les quatre A). A porte une IPv4, MX les serveurs de messagerie, PTR la résolution inverse."),
    ("multiple", "Quelles affirmations sur le DNS sont exactes ?", None,
     ["Il utilise principalement UDP, port 53", "Le TTL indique combien de temps une réponse peut rester en cache",
      "Chaque ordinateur interroge directement les serveurs racine à chaque requête", "Il peut aussi utiliser TCP, port 53"], [0, 1, 3],
     "Le DNS utilise surtout UDP/53, et TCP/53 pour les grosses réponses. Le TTL règle la durée de cache. Un ordinateur passe par un résolveur, qui seul parcourt la hiérarchie et met les réponses en cache."),
]

QUIZ_M4 = [
    ("single", "Quel est le rôle d'un numéro de port ?", None,
     ["Identifier la carte réseau", "Identifier le réseau local",
      "Mesurer la qualité de la connexion", "Identifier le programme (le service) sur la machine"], [3],
     "L'adresse IP désigne la machine ; le port désigne le programme qui doit recevoir les données (443 pour le serveur HTTPS, par exemple)."),
    ("single", "Quelle séquence ouvre une connexion TCP ?", None,
     ["SYN, SYN-ACK, ACK", "ACK, SYN, FIN", "SYN, FIN, ACK", "Discover, Offer, Ack"], [0],
     "La poignée de main en trois temps : le client envoie SYN, le serveur répond SYN-ACK, le client confirme par ACK. Discover/Offer appartiennent à DHCP."),
    ("multiple", "Quelles propriétés sont garanties par TCP mais pas par UDP ?", None,
     ["Retransmission des données perdues", "Remise dans l'ordre d'envoi",
      "Utilisation de ports", "Établissement d'une connexion"], [0, 1, 3],
     "TCP établit une connexion, numérote et acquitte les données, les retransmet et les remet dans l'ordre. UDP utilise aussi des ports : ce n'est pas une différence."),
    ("single", "Pourquoi une requête DNS utilise-t-elle généralement UDP ?", None,
     ["Parce que UDP chiffre les données", "Parce que TCP est interdit sur le port 53",
      "Parce qu'un seul aller-retour court suffit, sans le coût d'ouverture d'une connexion", "Parce que UDP garantit la livraison"], [2],
     "Une question et une réponse courtes : UDP évite la poignée de main. Si la réponse se perd, le client renvoie la question. TCP/53 reste utilisé pour les grosses réponses."),
    ("single", "Un client tente une connexion TCP vers un port où aucun programme n'écoute, sur une machine joignable sans pare-feu. Que reçoit-il ?", None,
     ["Rien, jusqu'à expiration du délai", "Un segment RST : connexion refusée",
      "Un SYN-ACK", "Un ICMP Time Exceeded"], [1],
     "Le système de destination répond par RST, ce qui produit l'erreur « connexion refusée ». Un délai dépassé évoque plutôt un pare-feu qui jette les paquets."),
    ("single", "Que signifie un code de statut HTTP 404 ?", None,
     ["La ressource demandée n'existe pas", "Le serveur est en panne",
      "Accès interdit", "La connexion réseau est coupée"], [0],
     "404 Not Found : le serveur a bien répondu, mais ne trouve pas la ressource. 403 signifie un accès interdit, 5xx une erreur côté serveur."),
    ("multiple", "Qu'apporte TLS à HTTP dans HTTPS ?", None,
     ["La confidentialité des échanges", "L'intégrité des données",
      "L'authentification du serveur par certificat", "La garantie que le site est honnête"], [0, 1, 2],
     "TLS chiffre, détecte les modifications et prouve l'identité du domaine. Il ne dit rien de l'honnêteté du site : un site de hameçonnage peut avoir un certificat valide."),
    ("true_false", "Avec HTTPS, les adresses IP source et destination des paquets sont chiffrées.", None,
     ["Vrai", "Faux"], [1],
     "Les en-têtes IP doivent rester lisibles pour que les routeurs acheminent les paquets. TLS chiffre le contenu HTTP transporté, pas les adresses."),
    ("single", "Pourquoi recommande-t-on les canaux 1, 6 et 11 en Wi-Fi 2,4 GHz ?", None,
     ["Ce sont les seuls autorisés", "Ils ne se recouvrent pas entre eux",
      "Ils offrent la meilleure portée", "Ils sont réservés au WPA3"], [1],
     "Les canaux sont espacés de 5 MHz mais un signal occupe environ 20 MHz : des canaux proches se recouvrent. 1, 6 et 11 sont suffisamment éloignés pour ne pas se gêner."),
    ("single", "Quel choix de sécurité Wi-Fi est le plus adapté à une entreprise de 50 salariés ?", None,
     ["WEP avec une clé longue", "Réseau ouvert avec SSID masqué",
      "WPA3-Entreprise (802.1X) avec un réseau invités séparé", "WPA2-Personnel avec la même phrase de passe depuis des années"], [2],
     "802.1X donne à chacun ses identifiants, révocables individuellement. WEP est cassé, masquer le SSID ne protège rien et une phrase de passe partagée et jamais changée reste connue des anciens salariés."),
]

QUIZ_M5 = [
    ("single", "Un poste joint sa passerelle et l'adresse 203.0.113.10, mais pas www.example.com. Quelle est la cause la plus probable ?", None,
     ["La résolution DNS", "Le câble réseau", "Le masque de sous-réseau", "Le Wi-Fi"], [0],
     "La connectivité IP fonctionne jusqu'à Internet : seules les couches basses sont validées. L'échec ne concerne que la traduction du nom, donc le DNS."),
    ("single", "Que mesure principalement ping ?", None,
     ["Le débit maximal de la connexion", "Les ports ouverts",
      "Le chemin complet des paquets", "La joignabilité d'une machine et le temps d'aller-retour"], [3],
     "ping envoie des ICMP Echo Request et mesure les réponses : joignabilité, temps d'aller-retour et pertes. Le chemin relève de traceroute, les ports de ss ou d'un test de connexion."),
    ("true_false", "Une ligne « * * * » au milieu d'un traceroute, suivie de sauts qui répondent, prouve une panne sur ce routeur.", None,
     ["Vrai", "Faux"], [1],
     "Les paquets passent puisque les sauts suivants répondent. Ce routeur ne renvoie simplement pas (ou limite) les messages ICMP Time Exceeded, ce qui est courant."),
    ("single", "Que signifie 127.0.0.1:5432 dans la sortie de ss -tln ?", None,
     ["Le service écoute sur toutes les interfaces", "Le port 5432 est bloqué par le pare-feu",
      "Le service n'accepte que les connexions venant de la machine elle-même", "Le service est connecté à une machine distante"], [2],
     "127.0.0.1 est l'adresse de bouclage : le service n'est joignable que localement. Pour l'ouvrir au réseau, il faudrait écouter sur l'adresse de l'interface ou sur 0.0.0.0."),
    ("multiple", "Une connexion vers un port TCP échoue par « délai dépassé ». Quelles explications sont plausibles ?", None,
     ["Un pare-feu jette silencieusement les paquets", "La machine distante est injoignable",
      "Le service écoute et accepte la connexion", "Un problème de routage sur le chemin"], [0, 1, 3],
     "Sans aucune réponse, on soupçonne un filtrage silencieux, une machine absente ou une route manquante. Un service qui écoute accepterait la connexion ; un port fermé sans filtrage répondrait par un refus."),
    ("single", "Dans quel ordre le diagnostic d'une connexion doit-il se dérouler ?", None,
     ["DNS, application, câble, adresse IP", "Service, DNS, passerelle, câble",
      "Dans n'importe quel ordre, l'essentiel est d'être rapide", "Câble, adresse IP, passerelle, Internet, DNS, service"], [3],
     "On remonte les couches du bas vers le haut : un test de haut niveau ne peut réussir si une couche inférieure est en panne. Le premier test qui échoue localise le problème."),
    ("single", "Un pare-feu applique : 1) autoriser TCP/443 depuis tout le monde ; 2) bloquer tout depuis 198.51.100.0/24. Que devient un paquet de 198.51.100.8 vers le port 443 ?", None,
     ["Il est bloqué par la règle 2", "Il est autorisé par la règle 1",
      "Il est bloqué par la politique par défaut", "Le pare-feu signale une erreur de configuration"], [1],
     "Les règles sont lues dans l'ordre et la première qui correspond s'applique : la règle 1 autorise le paquet avant que la règle 2 ne soit examinée. Il faut placer le blocage en premier."),
    ("single", "Quel est l'intérêt principal d'une DMZ ?", None,
     ["Isoler les services exposés à Internet du réseau interne", "Accélérer l'accès à Internet",
      "Remplacer le VPN", "Attribuer les adresses IP automatiquement"], [0],
     "Les serveurs publics sont les plus exposés. Placés en DMZ, ils sont séparés du réseau interne : s'ils sont compromis, l'attaquant n'y accède pas directement."),
    ("multiple", "Quelles pratiques améliorent la sécurité d'un réseau d'entreprise ?", None,
     ["Refuser par défaut et autoriser seulement les flux nécessaires", "Séparer invités, postes, serveurs et objets connectés dans des VLAN distincts",
      "Exposer le bureau à distance sur Internet pour les prestataires", "Remplacer Telnet par SSH"], [0, 1, 3],
     "Refus par défaut, segmentation et protocoles chiffrés réduisent la surface d'attaque. Un service d'administration exposé directement sur Internet est au contraire une cible permanente : on passe par un VPN."),
    ("single", "Dans le mini-projet, quel est le problème du poste configuré en 10.42.0.200/24 avec la passerelle 10.42.0.1 ?", None,
     ["Aucun, la configuration est valide", "Son adresse est l'adresse de broadcast",
      "Son masque et sa passerelle ne correspondent pas au VLAN Bureaux (10.42.0.128/25, passerelle 10.42.0.129)", "Il lui manque une adresse IPv6"], [2],
     "Le VLAN Bureaux est 10.42.0.128/25 avec la passerelle 10.42.0.129. Avec un /24 et la passerelle du VLAN Invités, injoignable depuis ce VLAN, le poste ne peut rien joindre hors de son réseau supposé."),
]
