"""Modules 3 à 5 de « Kubernetes » (importé par content/kubernetes.py)."""

# ---------------------------------------------------------------------------
# Module 3 — Réseau et configuration
# ---------------------------------------------------------------------------
M3_L1 = r"""
## Le problème : des Pods qui changent d'adresse

Le tableau doit appeler l'API notes. Mais les Pods de l'API sont éphémères : à chaque mise à jour, panne ou mise à l'échelle, ils changent d'adresse IP, et ils sont plusieurs. Le tableau ne peut pas suivre ces adresses lui-même.

Un **Service** résout ce problème : c'est une **adresse virtuelle stable**, associée à un **nom DNS**, qui répartit le trafic entre les Pods sélectionnés par labels. Les Pods vont et viennent ; le Service, lui, ne bouge pas.

## Un Service ClusterIP pour l'API

```yaml
apiVersion: v1
kind: Service
metadata:
  name: notes
  namespace: smkcours
  labels:
    app: notes
spec:
  type: ClusterIP
  selector:
    app: notes
  ports:
    - name: http
      port: 8080
      targetPort: http
      protocol: TCP
```

- `selector` : le Service envoie le trafic aux Pods qui portent `app: notes`, ceux du Deployment du module 2.
- `port` : le port **du Service**, celui que les clients appellent.
- `targetPort` : le port **des Pods**. Ici on utilise le **nom** `http` déclaré dans le `containerPort` du Deployment : si l'application change un jour de port, seul le Deployment est à modifier.
- `type: ClusterIP` (la valeur par défaut) : l'adresse n'est joignable **qu'à l'intérieur** du cluster.

```bash
kubectl apply -f svc-notes.yaml
kubectl get svc notes
kubectl get endpointslices -l kubernetes.io/service-name=notes
```

Exemple de sortie (illustratif ; les adresses varient) :

```text
service/notes created
NAME    TYPE        CLUSTER-IP     EXTERNAL-IP   PORT(S)    AGE
notes   ClusterIP   10.96.142.17   <none>        8080/TCP   5s
NAME          ADDRESSTYPE   PORTS   ENDPOINTS                           AGE
notes-x7k2p   IPv4          8080    10.244.1.5,10.244.2.7,10.244.1.6   5s
```

Les **EndpointSlices** listent les adresses des Pods **prêts** derrière le Service ; Kubernetes les tient à jour en permanence. Un Pod qui n'est pas prêt (sonde de disponibilité en échec, module 4) en est retiré et ne reçoit plus de trafic.

> Premier réflexe de dépannage : un Service qui ne répond pas a souvent des EndpointSlices **vides**. Cause habituelle : le `selector` ne correspond aux labels d'aucun Pod (faute de frappe, label oublié), ou aucun Pod n'est prêt.

## Le DNS interne

CoreDNS crée automatiquement des noms pour chaque Service :

| Depuis… | Nom à utiliser |
|---|---|
| un Pod du même namespace | `notes` |
| un Pod d'un autre namespace | `notes.smkcours` |
| nom complet (FQDN) | `notes.smkcours.svc.cluster.local` |

(`cluster.local` est le domaine par défaut ; il peut être différent sur certains clusters.)

C'est exactement ce qui permet au tableau de garder `API_URL=http://notes:8080`, comme dans Compose. Vérifions depuis un Pod du tableau, avec son client intégré :

```bash
kubectl exec deploy/tableau -- /tableau -get http://notes:8080/sante
```

Exemple de sortie (illustratif) :

```text
ok
```

`deploy/tableau` laisse kubectl choisir l'un des Pods du Deployment.

## Exposer le tableau : NodePort

Un Service de type **NodePort** ouvre en plus un port sur **chaque nœud** du cluster (par défaut dans la plage 30000-32767). Le trafic reçu sur ce port de n'importe quel nœud est transmis au Service.

```yaml
apiVersion: v1
kind: Service
metadata:
  name: tableau
  namespace: smkcours
spec:
  type: NodePort
  selector:
    app: tableau
  ports:
    - name: http
      port: 80
      targetPort: http
      nodePort: 30080
```

| Champ | Rôle | Valeur ici |
|---|---|---|
| `port` | port du Service à l'intérieur du cluster | 80 |
| `targetPort` | port des Pods (`http` = 8000 dans le Deployment du tableau) | `http` |
| `nodePort` | port ouvert sur chaque nœud (choisi automatiquement si omis) | 30080 |

Un NodePort crée aussi une adresse ClusterIP : les types s'emboîtent. Avec kind, les nœuds sont des conteneurs : pour joindre un NodePort depuis votre machine, il faut avoir déclaré une correspondance de ports (`extraPortMappings`) dans la configuration du cluster, ou utiliser `kubectl port-forward service/tableau 8000:80`. Avec minikube, `minikube service tableau -n smkcours` ouvre l'accès.

> NodePort est pratique pour tester, mais rarement exposé tel quel en production : ports non standard, adresses de nœuds qui changent. On lui préfère un répartiteur de charge ou un Ingress.

## LoadBalancer : un répartiteur externe

Le type **LoadBalancer** demande au fournisseur d'infrastructure de créer un **répartiteur de charge externe**, avec une adresse publique, qui envoie le trafic vers les nœuds :

```yaml
apiVersion: v1
kind: Service
metadata:
  name: tableau-public
  namespace: smkcours
spec:
  type: LoadBalancer
  selector:
    app: tableau
  ports:
    - name: http
      port: 80
      targetPort: http
```

Sur un cloud, l'adresse apparaît dans la colonne `EXTERNAL-IP` après quelques instants. Sur un cluster local, aucun fournisseur ne répond : la colonne reste à `<pending>`, sauf à utiliser `minikube tunnel` ou un composant qui simule ce rôle (MetalLB, par exemple). Chaque Service LoadBalancer crée en général **un répartiteur distinct**, ce qui a un coût sur un cloud : pour plusieurs applications HTTP, un Ingress unique (leçon suivante) est souvent préférable.

## Récapitulatif des types

| Type | Joignable depuis | Usage typique |
|---|---|---|
| `ClusterIP` | l'intérieur du cluster | API interne, base de données |
| `NodePort` | `<IP d'un nœud>:<nodePort>` | tests, intégration avec un répartiteur existant |
| `LoadBalancer` | une adresse externe fournie par l'infrastructure | exposer un service TCP sur un cloud |
| `ExternalName` | (alias DNS vers un nom externe) | désigner une base hébergée hors du cluster |

Il existe aussi le Service **headless** (`clusterIP: None`) : pas d'adresse virtuelle, le DNS renvoie directement les adresses des Pods. Il sert surtout aux StatefulSets (module 4).

## Comment le trafic est réparti

Par défaut, chaque nouvelle connexion est envoyée à l'un des Pods prêts, sans garantie d'ordre. Deux conséquences :

- l'application doit être **sans état** côté serveur, ou partager son état (base de données, cache) : deux requêtes successives peuvent arriver sur deux Pods différents ;
- les connexions longues (HTTP/2, gRPC, WebSocket) restent sur le même Pod : la répartition se fait **par connexion**, pas par requête.

C'est justement une limite de l'API notes 2.0 : elle écrit ses notes dans un fichier local. Avec trois copies, chaque Pod a son propre fichier et `GET /notes` renvoie un résultat différent selon le Pod atteint. Le mini-projet résoudra ce problème avec une base de données partagée.

## À retenir

- Un **Service** donne une adresse et un nom DNS stables à un groupe de Pods choisis par **sélecteur**.
- `port` est le port du Service, `targetPort` celui des Pods (de préférence par son **nom**), `nodePort` celui des nœuds.
- DNS : `notes` dans le même namespace, `notes.smkcours` ailleurs, `notes.smkcours.svc.cluster.local` en complet.
- **ClusterIP** (interne), **NodePort** (port sur chaque nœud), **LoadBalancer** (répartiteur externe fourni par l'infrastructure).
- Des **EndpointSlices** vides indiquent un sélecteur erroné ou des Pods non prêts.

## Exercices

### Exercice 1 — Le Service du tableau en interne

Écrivez un Service `tableau-interne` de type ClusterIP qui expose les Pods `app: tableau` sur le port 80 vers leur port nommé `http`. Quel nom DNS complet aura-t-il dans le namespace `smkcours` ?

```solution-yaml
apiVersion: v1
kind: Service
metadata:
  name: tableau-interne
  namespace: smkcours
spec:
  selector:
    app: tableau
  ports:
    - name: http
      port: 80
      targetPort: http
# Le type ClusterIP est la valeur par défaut.
# Nom DNS complet : tableau-interne.smkcours.svc.cluster.local
```

### Exercice 2 — Un Service muet

Un Service `notes` a pour sélecteur `app: notes-api`, alors que les Pods portent `app: notes`. Que montre `kubectl get endpointslices -l kubernetes.io/service-name=notes`, et comment corriger ?

```solution-text
Les EndpointSlices ne contiennent aucune adresse (colonne ENDPOINTS vide ou <unset>) :
aucun Pod ne correspond au sélecteur, donc le Service n'a nulle part où envoyer le trafic.
Correction : mettre selector: {app: notes} dans le Service (ou ajouter le label au template
du Deployment), puis kubectl apply. Les adresses apparaissent aussitôt que les Pods sont prêts.
```

### Exercice 3 — Choisir le type

Quel type de Service choisissez-vous pour : (a) PostgreSQL, utilisé seulement par l'API ; (b) une démonstration rapide sur votre cluster minikube ; (c) un service TCP non HTTP qui doit être joignable depuis Internet sur un cloud ?

```solution-text
(a) ClusterIP : la base ne doit être joignable que depuis l'intérieur du cluster.
(b) NodePort (avec minikube service), ou simplement kubectl port-forward.
(c) LoadBalancer : l'infrastructure fournit une adresse externe. Un Ingress ne convient pas,
    car il ne traite que HTTP et HTTPS.
```
"""

M3_L2 = r"""
## Pourquoi un Ingress ?

Exposer chaque application HTTP avec son propre Service LoadBalancer devient vite coûteux et difficile à gérer : une adresse par application, un certificat TLS par application. Un **Ingress** décrit des **règles de routage HTTP et HTTPS** : selon le **nom d'hôte** et le **chemin** de la requête, le trafic est envoyé vers tel ou tel Service. Un seul point d'entrée sert ainsi plusieurs applications.

```text
Internet ──► contrôleur d'Ingress ──┬── tableau.smkcours.local ──► Service tableau ──► Pods tableau
                                    └── api.smkcours.local     ──► Service notes   ──► Pods notes
```

## Le contrôleur d'Ingress

Point essentiel : un objet Ingress n'est qu'une **description**. Il ne fait rien tant qu'un **contrôleur d'Ingress** n'est pas installé dans le cluster. Ce contrôleur est un reverse proxy (un serveur qui reçoit les requêtes et les relaie) qui lit les objets Ingress et se configure en conséquence. Il est lui-même exposé, en général par un Service LoadBalancer.

Plusieurs contrôleurs existent : Traefik, HAProxy, des contrôleurs basés sur NGINX ou Envoy, ou ceux des fournisseurs de cloud. Le projet communautaire **ingress-nginx**, longtemps le plus répandu, a été annoncé en fin de maintenance par la communauté Kubernetes : vérifiez toujours l'état et la maintenance du contrôleur que vous choisissez. Sur un cluster local, minikube en propose un par `minikube addons enable ingress` ; pour kind, la documentation du projet décrit l'installation d'un contrôleur et la configuration de ports nécessaire.

Chaque contrôleur installé déclare une **IngressClass** ; un Ingress indique laquelle doit le traiter :

```bash
kubectl get ingressclass
```

## Un premier Ingress

On suppose les Services `tableau-interne` (port 80, exercice de la leçon précédente) et `notes` (port 8080) en place.

```yaml
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: smkcours
  namespace: smkcours
spec:
  ingressClassName: nginx        # le nom affiché par kubectl get ingressclass
  rules:
    - host: tableau.smkcours.local
      http:
        paths:
          - path: /
            pathType: Prefix
            backend:
              service:
                name: tableau-interne
                port:
                  number: 80
    - host: api.smkcours.local
      http:
        paths:
          - path: /
            pathType: Prefix
            backend:
              service:
                name: notes
                port:
                  name: http
```

- `host` : le nom de domaine demandé par le client (en-tête `Host` de la requête HTTP).
- `path` et `pathType` : le chemin et la façon de le comparer.
- `backend.service` : le Service cible et son port, **par numéro ou par nom** (ici le port nommé `http` du Service notes).

Les Services cibles peuvent rester en **ClusterIP** : seul le contrôleur est exposé à l'extérieur.

```bash
kubectl apply -f ingress.yaml
kubectl get ingress smkcours
```

Exemple de sortie (illustratif ; la colonne ADDRESS dépend du contrôleur et de l'environnement) :

```text
ingress.networking.k8s.io/smkcours created
NAME       CLASS   HOSTS                                       ADDRESS     PORTS   AGE
smkcours   nginx   tableau.smkcours.local,api.smkcours.local   localhost   80      40s
```

Pour tester sans DNS, on fournit l'en-tête `Host` à la main, en visant l'adresse du contrôleur (ici supposée joignable sur `localhost`) :

```bash
curl -H "Host: api.smkcours.local" http://localhost/sante
```

Vous pouvez aussi ajouter les deux noms dans le fichier `/etc/hosts` de votre machine (ligne `127.0.0.1 tableau.smkcours.local api.smkcours.local`), puis ouvrir `http://tableau.smkcours.local` dans le navigateur.

## Les types de chemins

| `pathType` | Règle de correspondance | `/notes` correspond à… |
|---|---|---|
| `Exact` | chemin identique, au caractère près | `/notes` seulement |
| `Prefix` | préfixe découpé par segments de `/` | `/notes`, `/notes/`, `/notes/42`, mais pas `/notesbis` |
| `ImplementationSpecific` | laissé au contrôleur | dépend du contrôleur |

Quand plusieurs chemins correspondent, le plus long l'emporte. Un routage par chemin (`/api` vers l'API, `/` vers le tableau) est aussi possible, mais l'application reçoit alors le chemin complet (`/api/notes`) ; la réécriture d'URL n'est pas standardisée et passe par des **annotations propres à chaque contrôleur**. Le routage par nom d'hôte, utilisé ici, évite ce problème.

## HTTPS avec TLS

Un Ingress peut terminer le chiffrement TLS : le contrôleur présente le certificat et dialogue en HTTP clair avec les Pods, à l'intérieur du cluster. Le certificat et sa clé sont rangés dans un **Secret de type `kubernetes.io/tls`** :

```bash
kubectl create secret tls tableau-tls --cert=tableau.crt --key=tableau.key
```

```yaml
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: tableau-https
  namespace: smkcours
spec:
  ingressClassName: nginx
  tls:
    - hosts:
        - tableau.smkcours.local
      secretName: tableau-tls
  rules:
    - host: tableau.smkcours.local
      http:
        paths:
          - path: /
            pathType: Prefix
            backend:
              service:
                name: tableau-interne
                port:
                  number: 80
```

Gérer des certificats à la main est fastidieux (ils expirent). En pratique, on installe **cert-manager**, un contrôleur qui obtient et renouvelle automatiquement les certificats (par exemple auprès de Let's Encrypt) et les range dans les Secrets attendus.

> Le contrôleur d'Ingress reçoit **tout** le trafic entrant : c'est un composant critique. Tenez-le à jour, limitez ses droits, et méfiez-vous des annotations qui injectent de la configuration brute dans le proxy.

## Et après l'Ingress : la Gateway API

L'API Ingress est **stable mais figée** : elle n'évolue plus, et ses limites (réécriture, en-têtes, répartition pondérée, protocoles autres que HTTP) ont été comblées par des annotations différentes pour chaque contrôleur. La communauté Kubernetes développe pour lui succéder la **Gateway API**, plus expressive et mieux découpée selon les rôles :

| Ressource | Responsable typique | Rôle |
|---|---|---|
| `GatewayClass` | fournisseur de l'infrastructure | type de passerelle disponible |
| `Gateway` | équipe plateforme | point d'entrée : adresses, ports, certificats |
| `HTTPRoute` | équipe applicative | règles de routage vers ses Services |

Les deux coexistent : l'Ingress reste très présent dans les clusters et la documentation, la Gateway API est à privilégier pour les nouveaux projets lorsque le contrôleur choisi la prend en charge. Les notions (hôte, chemin, Service cible, TLS) restent les mêmes.

## À retenir

- Un **Ingress** route le trafic HTTP(S) vers des Services selon l'**hôte** et le **chemin**.
- Il ne fonctionne qu'avec un **contrôleur d'Ingress** installé ; `ingressClassName` désigne celui qui le traite.
- `pathType` : `Exact`, `Prefix` (par segments) ou `ImplementationSpecific`.
- TLS : un Secret `kubernetes.io/tls` référencé dans `spec.tls` ; **cert-manager** automatise les certificats.
- L'API Ingress est figée ; la **Gateway API** (`Gateway`, `HTTPRoute`) lui succède.

## Exercices

### Exercice 1 — Routage par chemin

Écrivez un Ingress `smkcours-chemins` (classe `nginx`, hôte `smkcours.local`) qui envoie `/sante` (chemin exact) au Service `notes` (port nommé `http`) et tout le reste au Service `tableau-interne` (port 80).

```solution-yaml
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: smkcours-chemins
  namespace: smkcours
spec:
  ingressClassName: nginx
  rules:
    - host: smkcours.local
      http:
        paths:
          - path: /sante
            pathType: Exact
            backend:
              service:
                name: notes
                port:
                  name: http
          - path: /
            pathType: Prefix
            backend:
              service:
                name: tableau-interne
                port:
                  number: 80
```

### Exercice 2 — Rien ne répond

Vous appliquez un Ingress valide, mais `kubectl get ingress` n'affiche aucune adresse et les requêtes n'aboutissent pas. Citez deux causes possibles et une vérification pour chacune.

```solution-text
1. Aucun contrôleur d'Ingress n'est installé : kubectl get ingressclass ne renvoie rien,
   ou aucun Pod de contrôleur ne tourne (kubectl get pods -A, à chercher par nom).
2. ingressClassName ne correspond à aucune classe installée : comparer avec kubectl get ingressclass.
Autre cause fréquente quand l'adresse existe mais que la réponse est une erreur 503 : le Service cible
n'a pas d'EndpointSlices (sélecteur erroné ou Pods non prêts).
```

### Exercice 3 — Correspondances de chemins

Avec `path: /notes` et `pathType: Prefix`, lesquels de ces chemins correspondent : `/notes`, `/notes/12`, `/notesbis`, `/NOTES` ?

```solution-text
- /notes : oui (identique).
- /notes/12 : oui (préfixe par segments).
- /notesbis : non (le segment « notesbis » est différent de « notes »).
- /NOTES : non (la comparaison respecte la casse).
```
"""

M3_L3 = r"""
## Séparer la configuration de l'image

Une même image doit pouvoir tourner en développement, en recette et en production avec des réglages différents. Dans la formation Docker, vous passiez ces réglages par `-e` ou par un fichier `.env`. Kubernetes fournit deux objets dédiés :

- la **ConfigMap**, pour la configuration non sensible (messages, adresses, options) ;
- le **Secret**, pour les données sensibles (mots de passe, jetons, certificats).

Tous deux stockent des paires clé-valeur et sont limités à 1 Mio par objet : ils servent à de la configuration, pas à des fichiers volumineux.

## Créer une ConfigMap

```yaml
apiVersion: v1
kind: ConfigMap
metadata:
  name: notes-config
  namespace: smkcours
data:
  MESSAGE: "Bienvenue sur les notes de la promo"
  APP_VERSION: "2.0"
  notes.conf: |
    # Fichier de configuration d'exemple
    langue=fr
    taille_max=500
```

Les valeurs sont **toujours des chaînes** : mettez les nombres entre guillemets. Une clé peut contenir un fichier entier grâce au bloc `|` de YAML. En impératif, `kubectl create configmap notes-config --from-literal=MESSAGE=Bonjour --from-file=notes.conf` produit le même type d'objet.

## Utiliser une ConfigMap dans un Pod

Trois façons de consommer une ConfigMap, souvent combinées :

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: notes
  namespace: smkcours
spec:
  replicas: 3
  selector:
    matchLabels:
      app: notes
  template:
    metadata:
      labels:
        app: notes
    spec:
      containers:
        - name: notes
          image: smkcours-notes:2.0
          ports:
            - name: http
              containerPort: 8080
          envFrom:                       # 1. toutes les clés deviennent des variables
            - configMapRef:
                name: notes-config
          env:
            - name: MESSAGE              # 2. une clé précise, éventuellement renommée
              valueFrom:
                configMapKeyRef:
                  name: notes-config
                  key: MESSAGE
          volumeMounts:                  # 3. des clés montées comme fichiers
            - name: config
              mountPath: /etc/notes
              readOnly: true
      volumes:
        - name: config
          configMap:
            name: notes-config
            items:
              - key: notes.conf
                path: notes.conf
```

1. `envFrom` importe **toutes** les clés comme variables d'environnement (les clés qui ne sont pas des noms de variables valides, comme `notes.conf`, sont ignorées).
2. `valueFrom.configMapKeyRef` choisit une clé : pratique pour renommer ou ne prendre qu'une valeur. En cas de doublon, une variable de `env` l'emporte sur celle de `envFrom`.
3. Un volume `configMap` crée un fichier par clé dans le dossier monté : ici `/etc/notes/notes.conf`.

> Si la ConfigMap référencée n'existe pas, le conteneur ne démarre pas : le Pod affiche `CreateContainerConfigError`. Créez toujours la configuration **avant** les Deployments qui l'utilisent (ou appliquez le dossier entier en une fois).

## Modifier la configuration

Que se passe-t-il quand vous modifiez la ConfigMap ?

| Mode de consommation | Mise à jour dans les Pods existants |
|---|---|
| variables d'environnement | **jamais** : elles sont lues au démarrage du conteneur |
| volume | oui, **après un délai** (synchronisation du kubelet), sauf montage avec `subPath` |

L'application doit en outre relire le fichier pour en tenir compte. La méthode la plus simple et la plus sûre consiste à redémarrer progressivement les Pods :

```bash
kubectl apply -f configmap-notes.yaml
kubectl rollout restart deployment/notes
```

Variante courante : donner un nom versionné à chaque ConfigMap (`notes-config-v2`) et modifier la référence dans le Deployment, ce qui déclenche un déploiement et permet un retour arrière propre. Kustomize (module 5) automatise ce procédé. Une ConfigMap peut enfin être déclarée `immutable: true` : elle ne peut plus être modifiée, ce qui évite les changements accidentels et allège la surveillance par le kubelet.

## Les Secrets

Un **Secret** ressemble à une ConfigMap, mais il est destiné aux données sensibles et reçoit quelques protections supplémentaires (affichage masqué dans `kubectl describe`, possibilité de chiffrement dans etcd, droits RBAC séparés). Préparons les identifiants de la base PostgreSQL qui servira au module 4. En impératif, sans écrire le mot de passe dans un fichier versionné :

```bash
kubectl create secret generic postgres-auth \
  --from-literal=POSTGRES_USER=notes \
  --from-file=POSTGRES_PASSWORD=./mot-de-passe.txt
```

Le fichier `mot-de-passe.txt` (hors du dépôt Git) contient le mot de passe, sans retour à la ligne final. `--from-literal` pour un mot de passe le laisserait dans l'historique de votre shell.

En déclaratif, le champ `stringData` accepte des valeurs en clair, que Kubernetes encode à l'enregistrement :

```yaml
apiVersion: v1
kind: Secret
metadata:
  name: postgres-auth
  namespace: smkcours
type: Opaque
stringData:
  POSTGRES_USER: notes
  POSTGRES_PASSWORD: changez-moi   # exemple : ne versionnez jamais un vrai mot de passe
```

## Base64 n'est pas du chiffrement

Relisez le Secret avec `kubectl get secret postgres-auth -o yaml` : les valeurs du champ `data` sont encodées en **base64**. C'est un simple encodage, réversible par n'importe qui :

```python
import base64

encode = base64.b64encode(b"changez-moi").decode()
print("Dans le Secret :", encode)
print("Décodé :", base64.b64decode(encode).decode())
```

```text
Dans le Secret : Y2hhbmdlei1tb2k=
Décodé : changez-moi
```

En ligne de commande, `kubectl get secret postgres-auth -o jsonpath='{.data.POSTGRES_PASSWORD}' | base64 -d` affiche le mot de passe. Toute personne autorisée à **lire** les Secrets d'un namespace connaît donc leur contenu.

## Utiliser un Secret

Comme une ConfigMap : en variables d'environnement (`secretKeyRef`, `envFrom.secretRef`) ou en fichiers (volume `secret`). L'image officielle `postgres` accepte les deux, grâce aux variables `POSTGRES_PASSWORD` ou `POSTGRES_PASSWORD_FILE` :

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: postgres-essai
  namespace: smkcours
  labels:
    app: postgres-essai
spec:
  containers:
    - name: postgres
      image: postgres:16
      ports:
        - containerPort: 5432
      env:
        - name: POSTGRES_USER
          valueFrom:
            secretKeyRef:
              name: postgres-auth
              key: POSTGRES_USER
        - name: POSTGRES_PASSWORD_FILE
          value: /etc/secrets/POSTGRES_PASSWORD
      volumeMounts:
        - name: auth
          mountPath: /etc/secrets
          readOnly: true
  volumes:
    - name: auth
      secret:
        secretName: postgres-auth
```

Préférez les **fichiers** pour les valeurs les plus sensibles : les variables d'environnement se retrouvent facilement dans des journaux, des rapports de plantage ou la sortie d'outils de diagnostic, et sont héritées par les processus enfants. Les fichiers d'un volume `secret` sont créés par défaut avec les droits `0644` ; le champ `defaultMode` permet de les restreindre, à condition que l'utilisateur du conteneur puisse encore les lire. Par souci de simplicité, les leçons suivantes et le mini-projet passent les identifiants de PostgreSQL par des variables d'environnement.

## Les limites de sécurité des Secrets

Un Secret n'est pas un coffre-fort. Connaissez ses limites :

| Limite | Conséquence | Parade |
|---|---|---|
| base64 seulement | lisible par quiconque peut lire l'objet | RBAC strict sur `secrets` (verbes `get`, `list`, `watch`) |
| stockage en clair dans etcd par défaut | une sauvegarde d'etcd expose tous les secrets | activer le **chiffrement au repos** (souvent via un service de clés, KMS, sur les offres managées) |
| montage par tout Pod du namespace | quiconque peut créer un Pod dans le namespace peut lire ses Secrets | limiter qui crée des Pods ; un namespace par application sensible |
| manifestes versionnés | un mot de passe dans Git y reste dans l'historique | ne jamais versionner de Secret en clair |

Pour gérer les secrets avec Git et à grande échelle, l'écosystème propose plusieurs approches : **Sealed Secrets** (secrets chiffrés, déchiffrables seulement par le cluster), **SOPS** (fichiers chiffrés), ou **External Secrets Operator**, qui synchronise des Secrets depuis un gestionnaire externe (HashiCorp Vault, gestionnaires de secrets des fournisseurs cloud).

## À retenir

- **ConfigMap** pour la configuration, **Secret** pour les données sensibles ; valeurs en chaînes, 1 Mio maximum.
- Consommation par `envFrom`, `valueFrom` (`configMapKeyRef`, `secretKeyRef`) ou volume ; une référence manquante bloque le démarrage.
- Les variables d'environnement ne sont jamais mises à jour à chaud : `kubectl rollout restart` après un changement.
- Un Secret est seulement **encodé en base64** ; sans chiffrement au repos, il est en clair dans etcd.
- RBAC strict, chiffrement d'etcd, fichiers plutôt que variables, et jamais de secret en clair dans Git.

## Exercices

### Exercice 1 — Configurer le tableau

Écrivez une ConfigMap `tableau-config` contenant `TITRE` (« Tableau de la promo 2026 ») et `API_URL` (`http://notes:8080`), puis le fragment de conteneur qui importe toutes ses clés.

```solution-yaml
apiVersion: v1
kind: ConfigMap
metadata:
  name: tableau-config
  namespace: smkcours
data:
  TITRE: "Tableau de la promo 2026"
  API_URL: "http://notes:8080"
---
# Fragment du conteneur tableau dans le Deployment :
# envFrom:
#   - configMapRef:
#       name: tableau-config
```

### Exercice 2 — La modification invisible

Vous modifiez `MESSAGE` dans `notes-config` et appliquez. `curl` renvoie toujours l'ancien message. Pourquoi, et que faites-vous ?

```solution-text
Le Deployment lit MESSAGE par une variable d'environnement : les variables sont fixées au démarrage
du conteneur et ne sont jamais mises à jour dans les Pods existants.
Solution : kubectl rollout restart deployment/notes, qui recrée progressivement les Pods ;
les nouveaux lisent la nouvelle valeur. (Variante : référencer une ConfigMap versionnée, notes-config-v2.)
```

### Exercice 3 — Évaluer un risque

Une développeuse a le droit de créer des Pods dans le namespace `smkcours`, mais pas de lire les Secrets. Peut-elle obtenir le mot de passe de `postgres-auth` ? Justifiez et proposez une mesure.

```solution-text
Oui : elle peut créer un Pod qui monte le Secret (volume ou variable d'environnement) et afficher son contenu.
Le droit de créer des Pods dans un namespace donne indirectement accès à ses Secrets.
Mesures : isoler les secrets sensibles dans un namespace où seuls les comptes de déploiement créent des Pods,
appliquer le moindre privilège avec RBAC, et utiliser un gestionnaire de secrets externe si nécessaire.
```
"""

# ---------------------------------------------------------------------------
# Module 4 — Données, tâches et fiabilité
# ---------------------------------------------------------------------------
M4_L1 = r"""
## Le problème des données

Le système de fichiers d'un conteneur disparaît avec lui. Pour l'API notes, qui écrit dans `/data/notes.txt`, chaque redémarrage efface toutes les notes. Kubernetes propose des **volumes** de durées de vie différentes :

| Volume | Durée de vie | Usage |
|---|---|---|
| `emptyDir` | celle du **Pod** (survit aux redémarrages de conteneur) | cache, fichiers temporaires, partage entre conteneurs |
| `configMap`, `secret` | celle de l'objet source | fichiers de configuration (module 3) |
| `hostPath` | celle du **nœud** | cas très particuliers (agents système) ; à éviter |
| volume persistant (PVC) | **indépendante** du Pod | bases de données, fichiers utilisateurs |

## emptyDir

Un `emptyDir` est créé vide au démarrage du Pod et supprimé avec lui. Il est utile avec un système de fichiers en lecture seule : l'application garde un dossier inscriptible.

```yaml
volumes:
  - name: cache
    emptyDir:
      sizeLimit: 100Mi      # au-delà, le Pod est évincé
  - name: tmp-memoire
    emptyDir:
      medium: Memory        # en mémoire vive, compté dans la mémoire du conteneur
```

> `hostPath` monte un dossier du nœud dans le Pod. Il lie le Pod à une machine précise et peut donner accès à des fichiers sensibles de l'hôte : les profils de sécurité `baseline` et `restricted` (module 5) l'interdisent. Ne l'utilisez pas pour vos applications.

## PersistentVolume et PersistentVolumeClaim

Kubernetes sépare deux rôles :

- le **PersistentVolume** (PV) représente un **espace de stockage réel** (disque cloud, partage NFS, volume d'une baie…). C'est une ressource du cluster, sans namespace ;
- le **PersistentVolumeClaim** (PVC) est une **demande** de stockage faite par une application : « il me faut 1 Gio, accessible en lecture-écriture ». Il appartient à un namespace.

Kubernetes **lie** (*bind*) chaque PVC à un PV compatible. Le Pod, lui, ne connaît que le PVC : le même manifeste fonctionne sur un cloud ou sur un cluster local, seul le stockage sous-jacent change.

```text
Pod ──► PVC « notes-donnees » (1Gi, RWO) ──lié à──► PV (disque réel)
```

## Le provisionnement dynamique et les StorageClass

Créer les PV à la main serait fastidieux. Une **StorageClass** décrit un type de stockage et le **provisionneur** capable de le créer à la demande : quand un PVC demande cette classe, le PV correspondant est créé automatiquement.

```bash
kubectl get storageclass
```

Exemple de sortie sur kind (illustratif) :

```text
NAME                 PROVISIONER             RECLAIMPOLICY   VOLUMEBINDINGMODE      ALLOWVOLUMEEXPANSION   AGE
standard (default)   rancher.io/local-path   Delete          WaitForFirstConsumer   false                  1h
```

kind et minikube fournissent une classe par défaut nommée `standard`, qui stocke les données sur le nœud : parfait pour apprendre, pas pour la production. Sur un cloud, les classes par défaut créent des disques réseau du fournisseur.

| Paramètre | Valeurs | Sens |
|---|---|---|
| `reclaimPolicy` | `Delete` / `Retain` | à la suppression du PVC, le volume est détruit, ou conservé pour récupération manuelle |
| `volumeBindingMode` | `Immediate` / `WaitForFirstConsumer` | le volume est créé tout de suite, ou seulement quand un Pod l'utilise (et donc sur la bonne zone ou le bon nœud) |
| `allowVolumeExpansion` | `true` / `false` | le PVC peut-il être agrandi après coup |

> Avec `reclaimPolicy: Delete`, supprimer le PVC **détruit les données**. Pour une base de production, vérifiez la politique et prévoyez des sauvegardes : un volume persistant n'est pas une sauvegarde.

## Les modes d'accès

| Mode | Abréviation | Sens |
|---|---|---|
| `ReadWriteOnce` | RWO | lecture-écriture par **un seul nœud** à la fois (plusieurs Pods du même nœud possibles) |
| `ReadOnlyMany` | ROX | lecture seule par plusieurs nœuds |
| `ReadWriteMany` | RWX | lecture-écriture par plusieurs nœuds (stockage partagé de type NFS) |
| `ReadWriteOncePod` | RWOP | lecture-écriture par **un seul Pod** |

Les disques en mode bloc (la majorité des disques cloud) ne proposent que RWO. RWX demande un stockage de fichiers partagé.

## Des notes persistantes

Demandons un volume pour l'API :

```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: notes-donnees
  namespace: smkcours
spec:
  accessModes: ["ReadWriteOnce"]
  storageClassName: standard
  resources:
    requests:
      storage: 1Gi
```

Puis montons-le dans un Deployment adapté :

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: notes-persistant
  namespace: smkcours
spec:
  replicas: 1
  strategy:
    type: Recreate
  selector:
    matchLabels:
      app: notes-persistant
  template:
    metadata:
      labels:
        app: notes-persistant
    spec:
      securityContext:
        fsGroup: 65534
      containers:
        - name: notes
          image: smkcours-notes:2.0
          ports:
            - name: http
              containerPort: 8080
          volumeMounts:
            - name: donnees
              mountPath: /data
      volumes:
        - name: donnees
          persistentVolumeClaim:
            claimName: notes-donnees
```

Trois choix méritent une explication :

- **`fsGroup: 65534`** : l'API tourne avec l'utilisateur 65534 (image 2.0). Un volume neuf appartient souvent à root ; `fsGroup` demande à Kubernetes d'attribuer le volume à ce groupe pour que l'API puisse y écrire. Sans lui : `écriture impossible : … permission denied`, comme dans la formation Docker.
- **`replicas: 1`** : l'API écrit dans un simple fichier, sans verrou ; plusieurs copies écrivant dans le même fichier se gêneraient. Ce n'est pas une application conçue pour se répartir.
- **`strategy: Recreate`** : avec RWO, un nouveau Pod placé sur un autre nœud ne pourrait pas attacher le volume tant que l'ancien le tient (erreur `Multi-Attach`). Recreate libère le volume d'abord, au prix d'une brève coupure.

```bash
kubectl apply -f pvc-notes.yaml -f deploy-notes-persistant.yaml
kubectl get pvc notes-donnees
```

Exemple de sortie (illustratif ; selon la version, d'autres colonnes peuvent apparaître) :

```text
NAME            STATUS   VOLUME                                     CAPACITY   ACCESS MODES   STORAGECLASS   AGE
notes-donnees   Bound    pvc-3f6c2a1e-8d4b-4c1e-9a57-2b8e0f1d7c44   1Gi        RWO            standard       30s
```

`Bound` : le PVC est lié à un PV créé dynamiquement. Ajoutez une note (avec `kubectl port-forward`), supprimez le Pod : le Deployment en recrée un, qui retrouve la note. Avec `WaitForFirstConsumer`, un PVC reste `Pending` tant qu'aucun Pod ne l'utilise : c'est normal.

## Un PersistentVolume statique

Sans provisionneur, un administrateur peut déclarer des PV à l'avance, par exemple un partage NFS existant :

```yaml
apiVersion: v1
kind: PersistentVolume
metadata:
  name: partage-nfs
spec:
  capacity:
    storage: 10Gi
  accessModes: ["ReadWriteMany"]
  persistentVolumeReclaimPolicy: Retain
  storageClassName: ""
  nfs:
    server: nfs.exemple.fr
    path: /exports/smkcours
```

Un PVC qui demande `storageClassName: ""`, un mode et une taille compatibles sera lié à ce PV. Aujourd'hui, la plupart des stockages passent par des pilotes **CSI** (*Container Storage Interface*) installés dans le cluster, qui assurent le provisionnement dynamique, l'agrandissement ou les instantanés (*snapshots*).

## À retenir

- `emptyDir` vit avec le Pod ; un volume persistant survit aux Pods ; `hostPath` est à proscrire pour les applications.
- Le **PVC** est une demande (namespace) ; le **PV** est le stockage réel (cluster) ; Kubernetes les lie.
- Une **StorageClass** permet le provisionnement dynamique ; attention à `reclaimPolicy: Delete`.
- Modes d'accès : **RWO** (un nœud), **ROX**, **RWX** (plusieurs nœuds), **RWOP** (un Pod).
- `fsGroup` rend un volume inscriptible par un utilisateur non root ; une application à fichier unique reste à une seule copie.

## Exercices

### Exercice 1 — Un PVC pour les sauvegardes

Écrivez un PVC `sauvegardes` de 5 Gio, en lecture-écriture par un seul nœud, avec la classe par défaut du cluster (sans préciser de classe).

```solution-yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: sauvegardes
  namespace: smkcours
spec:
  accessModes: ["ReadWriteOnce"]
  resources:
    requests:
      storage: 5Gi
# Sans storageClassName, la classe marquée (default) est utilisée.
# Attention : storageClassName: "" signifierait au contraire « aucune classe » (PV statique).
```

### Exercice 2 — Diagnostiquer un PVC Pending

Un PVC reste en `Pending` depuis dix minutes alors qu'un Pod l'utilise. Citez trois causes possibles.

```solution-text
1. Aucune StorageClass par défaut, et le PVC n'en précise pas : aucun provisionneur ne crée le volume.
2. La classe demandée n'existe pas, ou son provisionneur (pilote CSI) n'est pas installé ou est en erreur.
3. Le mode d'accès demandé n'est pas pris en charge (RWX sur un stockage de disques), ou, pour un PV statique,
   aucun PV ne correspond (taille, mode, classe).
La commande kubectl describe pvc <nom> montre la raison dans ses événements.
```

### Exercice 3 — Trois copies et un volume

Un collègue passe `notes-persistant` à `replicas: 3` avec le même PVC RWO. Décrivez les problèmes possibles.

```solution-text
- Les Pods placés sur un autre nœud que le premier ne peuvent pas attacher le volume RWO :
  ils restent bloqués au démarrage (erreur Multi-Attach dans les événements).
- Les Pods placés sur le même nœud démarrent, mais écrivent dans le même fichier sans coordination :
  risque de lignes mélangées ou perdues.
Une application qui doit se répartir sur plusieurs copies doit stocker son état dans un service conçu
pour cela (base de données), comme dans le mini-projet.
```
"""

M4_L2 = r"""
## Applications sans état et avec état

Un Deployment traite ses Pods comme **interchangeables** : noms aléatoires, ordre de démarrage quelconque, volume partagé ou absent. C'est idéal pour l'API, pas pour une base de données, qui a besoin :

- d'une **identité stable** (un nom qui ne change pas, pour la réplication ou les clients) ;
- d'un **volume propre** à chaque copie, qui la suit si elle est recréée ;
- d'un **ordre** de démarrage et d'arrêt maîtrisé.

C'est le rôle du **StatefulSet**.

## Un StatefulSet PostgreSQL

Un StatefulSet s'accompagne d'un **Service headless** (`clusterIP: None`) qui donne un nom DNS à chaque Pod. Les identifiants viennent du Secret `postgres-auth` créé au module 3.

```yaml
apiVersion: v1
kind: Service
metadata:
  name: postgres
  namespace: smkcours
spec:
  clusterIP: None
  selector:
    app: postgres
  ports:
    - name: postgres
      port: 5432
      targetPort: postgres
---
apiVersion: apps/v1
kind: StatefulSet
metadata:
  name: postgres
  namespace: smkcours
spec:
  serviceName: postgres
  replicas: 1
  selector:
    matchLabels:
      app: postgres
  template:
    metadata:
      labels:
        app: postgres
    spec:
      containers:
        - name: postgres
          image: postgres:16
          ports:
            - name: postgres
              containerPort: 5432
          envFrom:
            - secretRef:
                name: postgres-auth
          env:
            - name: POSTGRES_DB
              value: notes
            - name: PGDATA
              value: /var/lib/postgresql/data/pgdata
          volumeMounts:
            - name: donnees
              mountPath: /var/lib/postgresql/data
  volumeClaimTemplates:
    - metadata:
        name: donnees
      spec:
        accessModes: ["ReadWriteOnce"]
        resources:
          requests:
            storage: 1Gi
```

Les points propres au StatefulSet :

| Élément | Effet |
|---|---|
| `serviceName: postgres` | le Service headless qui fournit les noms DNS des Pods |
| noms des Pods | `postgres-0`, `postgres-1`… : un numéro **ordinal** stable |
| DNS par Pod | `postgres-0.postgres.smkcours.svc.cluster.local` |
| `volumeClaimTemplates` | un PVC **par Pod**, nommé `<modèle>-<pod>` : ici `donnees-postgres-0` |

`PGDATA` place les données dans un sous-dossier du volume : certains stockages créent à la racine un dossier `lost+found` que PostgreSQL refuse de trouver dans un répertoire de données qu'il doit initialiser.

```bash
kubectl apply -f postgres.yaml
kubectl get statefulset,pods -l app=postgres
```

Exemple de sortie (illustratif) :

```text
NAME                        READY   AGE
statefulset.apps/postgres   1/1     45s

NAME             READY   STATUS    RESTARTS   AGE
pod/postgres-0   1/1     Running   0          45s
```

`kubectl get pvc` affiche en outre le PVC `donnees-postgres-0`, créé à partir du modèle. Supprimez le Pod `postgres-0` : il est recréé **avec le même nom** et rattaché au **même PVC**, donc aux mêmes données.

## Les garanties d'ordre

Par défaut (`podManagementPolicy: OrderedReady`), un StatefulSet de trois copies crée `postgres-0`, attend qu'il soit prêt, puis `postgres-1`, puis `postgres-2` ; il les supprime dans l'ordre inverse. Les mises à jour progressives se font aussi du plus grand ordinal au plus petit. Supprimer un StatefulSet, ou le réduire, **ne supprime pas** ses PVC par défaut : les données sont protégées contre une erreur de manipulation (pensez à les nettoyer vous-même si vous n'en avez plus besoin).

> Un StatefulSet à trois copies ne fait **pas** une base répliquée : il fournit trois Pods avec identité et volume propres, mais c'est le logiciel (ici PostgreSQL) qui doit être configuré pour la réplication et la bascule. Pour une base de production, on utilise un **opérateur** spécialisé (par exemple CloudNativePG pour PostgreSQL), qui automatise réplication, sauvegardes et bascule, ou une base managée hors du cluster.

## Les Jobs : des tâches qui se terminent

Un **Job** exécute des Pods jusqu'à ce qu'un nombre donné d'entre eux **se termine avec succès**. Il convient aux tâches ponctuelles : migration de schéma, import, sauvegarde, calcul. Commençons par un PVC pour stocker les sauvegardes, puis un Job de sauvegarde unique :

```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: sauvegardes
  namespace: smkcours
spec:
  accessModes: ["ReadWriteOnce"]
  resources:
    requests:
      storage: 5Gi
---
apiVersion: batch/v1
kind: Job
metadata:
  name: sauvegarde-ponctuelle
  namespace: smkcours
spec:
  backoffLimit: 2
  activeDeadlineSeconds: 600
  ttlSecondsAfterFinished: 3600
  template:
    spec:
      restartPolicy: OnFailure
      containers:
        - name: pg-dump
          image: postgres:16
          command: ["sh", "-c", "pg_dump -h postgres -U \"$POSTGRES_USER\" -d notes -f /sauvegardes/notes-$(date +%Y%m%d-%H%M).sql"]
          env:
            - name: POSTGRES_USER
              valueFrom:
                secretKeyRef:
                  name: postgres-auth
                  key: POSTGRES_USER
            - name: PGPASSWORD
              valueFrom:
                secretKeyRef:
                  name: postgres-auth
                  key: POSTGRES_PASSWORD
          volumeMounts:
            - name: sauvegardes
              mountPath: /sauvegardes
      volumes:
        - name: sauvegardes
          persistentVolumeClaim:
            claimName: sauvegardes
```

| Champ | Rôle |
|---|---|
| `restartPolicy` | obligatoirement `OnFailure` ou `Never` pour un Job |
| `backoffLimit` | nombre de nouvelles tentatives avant de déclarer le Job en échec (6 par défaut) |
| `activeDeadlineSeconds` | durée maximale du Job, toutes tentatives comprises |
| `ttlSecondsAfterFinished` | suppression automatique du Job terminé (et de ses Pods) après ce délai |
| `completions`, `parallelism` | nombre de succès attendus et de Pods simultanés (1 et 1 par défaut) |

`PGPASSWORD` est la variable d'environnement que lisent les outils clients de PostgreSQL ; `pg_dump` se connecte au Service `postgres`. Suivez le Job avec `kubectl get jobs` et lisez son journal avec `kubectl logs job/sauvegarde-ponctuelle`.

> Un Job peut être relancé plusieurs fois (échec, nœud perdu) : sa tâche doit être **idempotente**, c'est-à-dire produire le même résultat si elle s'exécute deux fois.

## Les CronJobs : des tâches planifiées

Un **CronJob** crée un Job selon un calendrier au format **cron** (minute, heure, jour du mois, mois, jour de la semaine) :

```yaml
apiVersion: batch/v1
kind: CronJob
metadata:
  name: sauvegarde-nuit
  namespace: smkcours
spec:
  schedule: "30 2 * * *"
  timeZone: "Europe/Paris"
  concurrencyPolicy: Forbid
  successfulJobsHistoryLimit: 3
  failedJobsHistoryLimit: 1
  jobTemplate:
    spec:
      backoffLimit: 2
      activeDeadlineSeconds: 600
      template:
        spec:
          restartPolicy: OnFailure
          containers:
            - name: pg-dump
              image: postgres:16
              command: ["sh", "-c", "pg_dump -h postgres -U \"$POSTGRES_USER\" -d notes -f /sauvegardes/notes-$(date +%Y%m%d-%H%M).sql"]
              env:
                - name: POSTGRES_USER
                  valueFrom:
                    secretKeyRef:
                      name: postgres-auth
                      key: POSTGRES_USER
                - name: PGPASSWORD
                  valueFrom:
                    secretKeyRef:
                      name: postgres-auth
                      key: POSTGRES_PASSWORD
              volumeMounts:
                - name: sauvegardes
                  mountPath: /sauvegardes
          volumes:
            - name: sauvegardes
              persistentVolumeClaim:
                claimName: sauvegardes
```

- `"30 2 * * *"` : tous les jours à 2 h 30, dans le fuseau donné par `timeZone` (sans ce champ, le fuseau du contrôleur, souvent UTC).
- `concurrencyPolicy` : `Allow` (défaut) laisse plusieurs exécutions se chevaucher, `Forbid` saute l'exécution si la précédente tourne encore, `Replace` remplace l'exécution en cours.
- Les limites d'historique gardent les derniers Jobs réussis et échoués pour consulter leurs journaux.

Pour tester sans attendre la nuit : `kubectl create job sauvegarde-test --from=cronjob/sauvegarde-nuit`.

## Un mot sur les DaemonSets

Dernier contrôleur de charge de travail : le **DaemonSet** exécute **un Pod sur chaque nœud** (ou sur une sélection de nœuds), et en ajoute un automatiquement quand un nœud rejoint le cluster. On l'utilise pour les agents d'infrastructure : collecte de journaux, supervision des nœuds, plugin réseau. Vous en écrirez rarement pour vos applications.

## À retenir

- **StatefulSet** : noms ordinaux stables (`postgres-0`), DNS par Pod via un Service **headless**, un PVC par Pod grâce aux `volumeClaimTemplates`.
- Les PVC d'un StatefulSet survivent à sa suppression ; la réplication d'une base reste l'affaire du logiciel ou d'un **opérateur**.
- **Job** : exécute une tâche jusqu'au succès, avec `backoffLimit`, `activeDeadlineSeconds` et `restartPolicy` `OnFailure` ou `Never`.
- **CronJob** : crée des Jobs selon un calendrier cron ; `timeZone` et `concurrencyPolicy: Forbid` évitent bien des surprises.
- **DaemonSet** : un Pod par nœud, pour les agents d'infrastructure.

## Exercices

### Exercice 1 — Lire un calendrier cron

Que signifient `"0 */6 * * *"`, `"15 8 * * 1-5"` et `"0 3 1 * *"` ?

```solution-text
"0 */6 * * *"  : à la minute 0, toutes les 6 heures (0 h, 6 h, 12 h, 18 h).
"15 8 * * 1-5" : à 8 h 15, du lundi (1) au vendredi (5).
"0 3 1 * *"    : à 3 h 00, le premier jour de chaque mois.
```

### Exercice 2 — Deployment ou StatefulSet ?

Choisissez le contrôleur adapté : (a) l'API notes 3.0, qui stocke tout dans PostgreSQL ; (b) un cluster de trois nœuds d'une base de données répliquée ; (c) un agent de collecte de journaux sur chaque machine ; (d) une migration de schéma à exécuter une fois avant une mise à jour.

```solution-text
(a) Deployment : l'API est sans état, ses copies sont interchangeables.
(b) StatefulSet (idéalement piloté par un opérateur) : identité stable et volume par membre.
(c) DaemonSet : un Pod par nœud.
(d) Job : une tâche qui doit se terminer avec succès.
```

### Exercice 3 — Un Job de vérification

Écrivez un Job `verif-postgres` (image `postgres:16`, trois tentatives au maximum, supprimé une heure après la fin) qui exécute `pg_isready -h postgres -p 5432`.

```solution-yaml
apiVersion: batch/v1
kind: Job
metadata:
  name: verif-postgres
  namespace: smkcours
spec:
  backoffLimit: 3
  ttlSecondsAfterFinished: 3600
  template:
    spec:
      restartPolicy: Never
      containers:
        - name: verif
          image: postgres:16
          command: ["pg_isready", "-h", "postgres", "-p", "5432"]
```
"""

M4_L3 = r"""
## « En marche » ne veut pas dire « en bonne santé »

Par défaut, Kubernetes considère un conteneur comme valide tant que son processus tourne. Mais une application peut être bloquée, en cours de démarrage ou privée de sa base de données tout en restant « en marche ». Les **sondes** (*probes*) donnent au kubelet un moyen de vérifier l'état réel, comme le healthcheck de Docker, mais avec trois questions distinctes :

| Sonde | Question | Effet d'un échec |
|---|---|---|
| **startup** | l'application a-t-elle fini de démarrer ? | tant qu'elle n'a pas réussi, les deux autres sondes sont suspendues ; après trop d'échecs, le conteneur est redémarré |
| **liveness** | l'application est-elle vivante (pas bloquée) ? | le conteneur est **redémarré** |
| **readiness** | l'application peut-elle recevoir du trafic maintenant ? | le Pod est **retiré des EndpointSlices** des Services, sans redémarrage |

## Ajouter des sondes à l'API

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: notes
  namespace: smkcours
spec:
  replicas: 3
  selector:
    matchLabels:
      app: notes
  template:
    metadata:
      labels:
        app: notes
    spec:
      containers:
        - name: notes
          image: smkcours-notes:2.0
          ports:
            - name: http
              containerPort: 8080
          startupProbe:
            httpGet:
              path: /sante
              port: http
            periodSeconds: 2
            failureThreshold: 15
          livenessProbe:
            httpGet:
              path: /sante
              port: http
            periodSeconds: 10
            timeoutSeconds: 2
            failureThreshold: 3
          readinessProbe:
            httpGet:
              path: /sante
              port: http
            periodSeconds: 5
            failureThreshold: 2
          resources:
            requests:
              cpu: 100m
              memory: 64Mi
            limits:
              memory: 128Mi
```

Les mécanismes de sonde disponibles : `httpGet` (réussite si le code HTTP est entre 200 et 399), `tcpSocket` (réussite si le port accepte la connexion), `exec` (réussite si la commande renvoie 0, par exemple `["/notes", "-get", "http://127.0.0.1:8080/sante"]`) et `grpc`. Les réglages communs :

| Réglage | Défaut | Sens |
|---|---|---|
| `initialDelaySeconds` | 0 | attente avant la première vérification |
| `periodSeconds` | 10 | intervalle entre deux vérifications |
| `timeoutSeconds` | 1 | délai de réponse maximal |
| `failureThreshold` | 3 | échecs consécutifs avant d'agir |
| `successThreshold` | 1 | succès consécutifs pour revenir à l'état sain |

Ici la sonde de démarrage laisse jusqu'à `15 × 2 = 30` secondes à l'application pour démarrer, sans pénaliser la réactivité de la sonde de vie ensuite.

> Piège classique : une sonde **liveness** qui vérifie la base de données. Si la base tombe, tous les Pods de l'API échouent à la sonde et sont redémarrés en boucle, ce qui n'arrange rien. La liveness ne doit tester que le processus lui-même ; une dépendance indisponible relève de la **readiness** (retirer le Pod du trafic) ou de la gestion d'erreur de l'application.

La readiness est aussi ce qui rend les mises à jour sûres : avec `maxUnavailable: 0`, un ancien Pod n'est supprimé que lorsqu'un nouveau est **prêt**. Sans sonde de disponibilité, un Pod est déclaré prêt dès que son processus démarre, même s'il ne répond pas encore.

## Requêtes et limites de ressources

Chaque conteneur peut déclarer :

- des **requêtes** (*requests*) : la quantité **réservée**. Le planificateur ne place un Pod que sur un nœud dont la capacité non réservée couvre ses requêtes ;
- des **limites** (*limits*) : le **plafond** de consommation.

| Unité | Exemple | Sens |
|---|---|---|
| processeur | `1`, `500m`, `100m` | 1 cœur, un demi-cœur, un dixième de cœur (`m` = millicœur) |
| mémoire | `64Mi`, `1Gi` | mébioctets, gibioctets (puissances de 2) |
| mémoire | `64M`, `1G` | mégaoctets, gigaoctets (puissances de 10), source fréquente de confusion |

Le dépassement n'a pas le même effet selon la ressource :

- **processeur** au-delà de la limite : le conteneur est **ralenti** (*throttling*), pas tué ;
- **mémoire** au-delà de la limite : le conteneur est **tué** par le noyau (`OOMKilled`, code de sortie 137) puis redémarré selon `restartPolicy`.

C'est pourquoi beaucoup d'équipes fixent toujours une limite mémoire (souvent égale ou proche de la requête) mais pas de limite processeur, pour éviter des ralentissements inutiles ; c'est le choix fait ci-dessus. Le planificateur ne regarde que les **requêtes**, jamais la consommation réelle : des requêtes trop faibles entassent les Pods sur un nœud, des requêtes trop fortes gaspillent le cluster.

## Les classes de qualité de service

Selon ses requêtes et limites, chaque Pod reçoit une **classe QoS**, utilisée pour choisir quels Pods évincer quand un nœud manque de mémoire :

| Classe | Condition | Priorité d'éviction |
|---|---|---|
| `Guaranteed` | chaque conteneur a des requêtes **égales** aux limites, pour le processeur et la mémoire | évincé en dernier |
| `Burstable` | au moins une requête ou limite, sans remplir la condition précédente | intermédiaire |
| `BestEffort` | aucune requête ni limite | évincé en premier |

Notre API est `Burstable`. Les composants critiques gagnent à être `Guaranteed`. Un administrateur peut imposer des valeurs par défaut et des plafonds par namespace avec `LimitRange` et `ResourceQuota` (module 5).

## La mise à l'échelle automatique horizontale (HPA)

Le **HorizontalPodAutoscaler** (HPA) ajuste le nombre de copies d'un Deployment selon une métrique, le plus souvent l'utilisation du processeur **rapportée aux requêtes**. Il lui faut une source de métriques, en général **metrics-server**, un module complémentaire à installer (préinstallé sur de nombreuses offres managées ; sur minikube : `minikube addons enable metrics-server`). Il alimente aussi `kubectl top pods`.

```yaml
apiVersion: autoscaling/v2
kind: HorizontalPodAutoscaler
metadata:
  name: notes
  namespace: smkcours
spec:
  scaleTargetRef:
    apiVersion: apps/v1
    kind: Deployment
    name: notes
  minReplicas: 2
  maxReplicas: 6
  metrics:
    - type: Resource
      resource:
        name: cpu
        target:
          type: Utilization
          averageUtilization: 70
  behavior:
    scaleDown:
      stabilizationWindowSeconds: 300
```

`averageUtilization: 70` signifie : viser en moyenne 70 % des **requêtes** processeur (ici 70 % de 100m, soit 70m par Pod). Sans requêtes déclarées, le HPA ne peut pas calculer ce pourcentage. Le calcul de base est le suivant :

```python
import math

def replicas_voulus(actuels, utilisation_moyenne, cible):
    return math.ceil(actuels * utilisation_moyenne / cible)

for actuels, utilisation in [(2, 140), (4, 35), (3, 70), (6, 95)]:
    voulu = min(max(replicas_voulus(actuels, utilisation, 70), 2), 6)
    print(f"{actuels} Pods à {utilisation} % -> {voulu} Pods")
```

```text
2 Pods à 140 % -> 4 Pods
4 Pods à 35 % -> 2 Pods
3 Pods à 70 % -> 3 Pods
6 Pods à 95 % -> 6 Pods
```

Le résultat est borné par `minReplicas` et `maxReplicas` (d'où 6 et non 9 à la dernière ligne). Le contrôleur applique en plus une tolérance (pas de changement si l'écart est faible) et la fenêtre `stabilizationWindowSeconds` évite de retirer des Pods trop vite après un pic (300 secondes est d'ailleurs la valeur par défaut pour la réduction).

```bash
kubectl get hpa notes
```

Exemple de sortie (illustratif ; le format de la colonne TARGETS varie selon la version) :

```text
NAME    REFERENCE          TARGETS       MINPODS   MAXPODS   REPLICAS   AGE
notes   Deployment/notes   cpu: 35%/70%  2         6         2          5m
```

> Quand un HPA pilote un Deployment, retirez `replicas` de son manifeste : sinon chaque `kubectl apply` remettrait le nombre de copies à la valeur du fichier, en conflit avec le HPA. Rappel : avec l'image 2.0, chaque copie a ses propres notes (fichier local) ; le mini-projet règle ce point avec PostgreSQL.

Deux compléments existent : le **VerticalPodAutoscaler** (projet séparé) ajuste les requêtes des Pods, et l'**autoscaler de cluster** ajoute ou retire des nœuds quand des Pods ne trouvent pas de place, une fonction proposée par la plupart des offres managées.

## À retenir

- **startup** protège les démarrages lents, **liveness** redémarre un conteneur bloqué, **readiness** retire un Pod du trafic.
- Une liveness ne teste jamais les dépendances ; la readiness rend les mises à jour progressives sûres.
- Les **requêtes** servent au placement, les **limites** plafonnent : processeur ralenti, mémoire `OOMKilled`.
- Classes QoS : `Guaranteed`, `Burstable`, `BestEffort` (évincé en premier).
- Le **HPA** (`autoscaling/v2`) ajuste les copies selon l'utilisation rapportée aux requêtes ; il lui faut metrics-server et un Deployment sans `replicas` figé.

## Exercices

### Exercice 1 — Des sondes pour le tableau

Ajoutez au conteneur du tableau (port nommé `http`, route `/sante`) une sonde de disponibilité toutes les 5 secondes et une sonde de vie toutes les 15 secondes avec un délai de réponse de 2 secondes.

```solution-yaml
readinessProbe:
  httpGet:
    path: /sante
    port: http
  periodSeconds: 5
livenessProbe:
  httpGet:
    path: /sante
    port: http
  periodSeconds: 15
  timeoutSeconds: 2
```

### Exercice 2 — Quelle classe QoS ?

Donnez la classe de chaque Pod (un seul conteneur) : (a) requêtes `cpu: 200m, memory: 256Mi`, limites identiques ; (b) requête `memory: 128Mi` seulement ; (c) aucune section `resources` ; (d) requêtes `cpu: 100m, memory: 64Mi`, limite `memory: 64Mi` seulement.

```solution-text
(a) Guaranteed : requêtes et limites égales pour le processeur et la mémoire.
(b) Burstable : une requête, mais pas de limites égales.
(c) BestEffort : ni requête ni limite.
(d) Burstable : la mémoire est alignée, mais il n'y a pas de limite processeur égale à la requête.
```

### Exercice 3 — Anticiper le HPA

Un HPA vise 60 % d'utilisation processeur, avec `minReplicas: 2` et `maxReplicas: 10`. Quatre Pods tournent à 90 % en moyenne. Combien de copies le HPA demande-t-il ? Et si l'utilisation tombe à 20 % avec ces nouvelles copies ?

```solution-text
Premier cas : ceil(4 × 90 / 60) = ceil(6) = 6 Pods.
Second cas : ceil(6 × 20 / 60) = ceil(2) = 2 Pods, qui respecte minReplicas = 2.
La réduction n'interviendra qu'après la fenêtre de stabilisation (300 secondes par défaut).
```
"""

# ---------------------------------------------------------------------------
# Module 5 — Exploiter en production
# ---------------------------------------------------------------------------
M5_L1 = r"""
## Le namespace comme frontière

Au module 1, le namespace servait à ranger. En production, il devient une **frontière** : on y attache des droits (RBAC), des quotas, un niveau de sécurité des Pods et des règles réseau. Une organisation courante : un namespace par application et par environnement (`notes-recette`, `notes-production`), ou par équipe.

Un namespace ne cloisonne pas tout : les nœuds sont partagés, et le réseau est **ouvert par défaut** entre tous les namespaces. L'isolation se construit avec les outils de cette leçon.

## Quotas et valeurs par défaut

Une **ResourceQuota** plafonne la consommation totale d'un namespace ; une **LimitRange** fixe des valeurs par défaut pour les conteneurs qui n'en déclarent pas :

```yaml
apiVersion: v1
kind: ResourceQuota
metadata:
  name: quota
  namespace: smkcours
spec:
  hard:
    requests.cpu: "4"
    requests.memory: 8Gi
    limits.memory: 12Gi
    pods: "40"
    persistentvolumeclaims: "10"
---
apiVersion: v1
kind: LimitRange
metadata:
  name: valeurs-par-defaut
  namespace: smkcours
spec:
  limits:
    - type: Container
      defaultRequest:
        cpu: 100m
        memory: 64Mi
      default:
        memory: 256Mi
```

Quand un quota porte sur `requests.cpu` ou `requests.memory`, tout Pod qui ne déclare pas ces requêtes est **refusé** : la LimitRange évite ce refus en complétant les valeurs manquantes.

## Comptes de service et RBAC

Les humains s'authentifient avec des identités gérées hors de Kubernetes (certificats, fournisseur d'identité). Les **programmes** qui tournent dans le cluster utilisent des **comptes de service** (*ServiceAccount*). Chaque namespace en a un nommé `default`, attribué aux Pods qui n'en précisent pas.

L'autorisation repose sur **RBAC** (*Role-Based Access Control*) :

| Objet | Portée | Rôle |
|---|---|---|
| `Role` | un namespace | liste de permissions : verbes sur des ressources |
| `ClusterRole` | tout le cluster | idem, pour des ressources globales ou réutilisable dans plusieurs namespaces |
| `RoleBinding` | un namespace | attribue un Role ou un ClusterRole à des sujets dans ce namespace |
| `ClusterRoleBinding` | tout le cluster | attribue un ClusterRole partout |

Les permissions sont **uniquement additives** : tout ce qui n'est pas explicitement autorisé est refusé. Exemple : un outil de supervision qui doit seulement lire les Pods et leurs journaux dans `smkcours`.

```yaml
apiVersion: v1
kind: ServiceAccount
metadata:
  name: lecteur
  namespace: smkcours
automountServiceAccountToken: false
---
apiVersion: rbac.authorization.k8s.io/v1
kind: Role
metadata:
  name: lecture-pods
  namespace: smkcours
rules:
  - apiGroups: [""]
    resources: ["pods", "pods/log"]
    verbs: ["get", "list", "watch"]
---
apiVersion: rbac.authorization.k8s.io/v1
kind: RoleBinding
metadata:
  name: lecteur-lecture-pods
  namespace: smkcours
subjects:
  - kind: ServiceAccount
    name: lecteur
    namespace: smkcours
roleRef:
  apiGroup: rbac.authorization.k8s.io
  kind: Role
  name: lecture-pods
```

`apiGroups: [""]` désigne le groupe de base (celui de `apiVersion: v1`) ; pour les Deployments, ce serait `"apps"`. Vérifiez les droits obtenus sans deviner :

```bash
kubectl auth can-i list pods -n smkcours --as=system:serviceaccount:smkcours:lecteur
kubectl auth can-i delete pods -n smkcours --as=system:serviceaccount:smkcours:lecteur
kubectl auth can-i get secrets -n smkcours --as=system:serviceaccount:smkcours:lecteur
```

Exemple de sortie (illustratif, cohérent avec le Role ci-dessus) :

```text
yes
no
no
```

Bonnes pratiques RBAC :

- **moindre privilège** : partez de zéro et ajoutez ; réutilisez les ClusterRoles prédéfinis `view`, `edit` et `admin` avec un RoleBinding limité à un namespace ;
- réservez `cluster-admin` à quelques administrateurs, jamais à une application ;
- `list` et `watch` sur les `secrets` révèlent leur contenu, tout comme `get` ; le droit de créer des Pods donne accès aux Secrets du namespace (module 3) ;
- désactivez le montage du jeton (`automountServiceAccountToken: false`) pour les Pods qui n'appellent pas l'API Kubernetes, c'est-à-dire presque toutes les applications : un attaquant qui compromet le Pod n'obtient alors aucun jeton.

## Pod Security : profils et contexte de sécurité

Les **Pod Security Standards** définissent trois profils de sécurité, appliqués par namespace grâce au contrôleur d'admission **Pod Security Admission** intégré :

| Profil | Contenu |
|---|---|
| `privileged` | aucune restriction (composants système) |
| `baseline` | interdit les élévations connues : conteneurs privilégiés, `hostPath`, réseau ou processus de l'hôte… |
| `restricted` | en plus : non-root obligatoire, pas d'élévation de privilèges, capabilities supprimées, profil seccomp |

On les active par des labels sur le namespace, avec trois modes : `enforce` (refuser), `warn` (avertir l'utilisateur), `audit` (journaliser).

```yaml
apiVersion: v1
kind: Namespace
metadata:
  name: smkcours
  labels:
    pod-security.kubernetes.io/enforce: restricted
    pod-security.kubernetes.io/warn: restricted
```

Un Pod admis dans un namespace `restricted` doit déclarer un **contexte de sécurité** complet. Pour l'API notes, déjà construite non-root (utilisateur 65534) dans la formation Docker :

```yaml
spec:
  automountServiceAccountToken: false
  securityContext:
    runAsNonRoot: true
    runAsUser: 65534
    runAsGroup: 65534
    seccompProfile:
      type: RuntimeDefault
  containers:
    - name: notes
      image: smkcours-notes:2.0
      securityContext:
        allowPrivilegeEscalation: false
        readOnlyRootFilesystem: true
        capabilities:
          drop: ["ALL"]
```

Vous reconnaissez les options de durcissement de Docker : `--read-only`, `--cap-drop ALL`, `no-new-privileges`. Activez d'abord le mode `warn` sur un namespace existant pour repérer les Pods non conformes avant de passer à `enforce`. Dans notre namespace `smkcours`, par exemple, les Pods PostgreSQL et les Jobs du module 4 tournent en root et seraient refusés à leur prochaine création : c'est pourquoi le mini-projet part d'un namespace neuf.

## NetworkPolicy : cloisonner le réseau

Par défaut, tout Pod peut joindre tout autre Pod du cluster. Une **NetworkPolicy** restreint ce trafic pour les Pods qu'elle sélectionne. Dès qu'un Pod est sélectionné par une politique de type `Ingress`, seul le trafic entrant explicitement autorisé lui parvient. Le schéma recommandé : tout interdire, puis ouvrir le strict nécessaire.

```yaml
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: refus-par-defaut
  namespace: smkcours
spec:
  podSelector: {}
  policyTypes: ["Ingress"]
---
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: tableau-vers-notes
  namespace: smkcours
spec:
  podSelector:
    matchLabels:
      app: notes
  policyTypes: ["Ingress"]
  ingress:
    - from:
        - podSelector:
            matchLabels:
              app: tableau
      ports:
        - protocol: TCP
          port: 8080
```

La première politique sélectionne tous les Pods du namespace (`podSelector: {}`) sans rien autoriser ; la seconde permet aux Pods du tableau de joindre l'API sur le port 8080. On retrouve le réseau interne de Compose, en plus fin. On peut aussi filtrer le trafic **sortant** (`Egress`), en pensant à autoriser le DNS, sans quoi plus aucun nom ne se résout.

> Les NetworkPolicies sont appliquées par le **plugin réseau**. Avec un plugin qui ne les prend pas en charge, elles sont acceptées par l'API mais **sans aucun effet**. Calico et Cilium, par exemple, les appliquent ; vérifiez toujours en testant une connexion qui devrait être refusée.

## Autres bonnes pratiques

- **Images** : versions précises (jamais `latest`), voire empreintes `@sha256:…`, analysées par un scanner de vulnérabilités ; registre privé avec `imagePullSecrets` si nécessaire.
- **Cluster** : versions maintenues et mises à jour régulières, journaux d'audit du serveur d'API activés, accès au plan de contrôle restreint.
- **Secrets** : chiffrement au repos et gestionnaire externe pour les plus sensibles (module 3).

## À retenir

- Le namespace porte les **quotas** (ResourceQuota, LimitRange), les **droits**, le **profil de sécurité** et les **règles réseau**.
- Les programmes utilisent des **ServiceAccounts** ; RBAC relie sujets et permissions par `Role`/`RoleBinding` (ou leurs variantes de cluster).
- Moindre privilège, `kubectl auth can-i` pour vérifier, jeton désactivé quand il est inutile.
- **Pod Security Admission** applique `privileged`, `baseline` ou `restricted` par labels de namespace.
- Une **NetworkPolicy** de refus par défaut, puis des ouvertures ciblées ; le plugin réseau doit les prendre en charge.

## Exercices

### Exercice 1 — Un rôle de déploiement

Écrivez un Role `deployeur` (namespace `smkcours`) qui permet de lire, créer, modifier et supprimer des Deployments, et seulement de lire les Pods.

```solution-yaml
apiVersion: rbac.authorization.k8s.io/v1
kind: Role
metadata:
  name: deployeur
  namespace: smkcours
rules:
  - apiGroups: ["apps"]
    resources: ["deployments"]
    verbs: ["get", "list", "watch", "create", "update", "patch", "delete"]
  - apiGroups: [""]
    resources: ["pods"]
    verbs: ["get", "list", "watch"]
```

### Exercice 2 — Refusé par Pod Security

Dans un namespace `restricted`, ce conteneur est refusé. Listez ce qui manque.

```yaml
containers:
  - name: notes
    image: smkcours-notes:2.0
```

```solution-text
Le profil restricted exige notamment :
- runAsNonRoot: true (au niveau du Pod ou du conteneur) ;
- allowPrivilegeEscalation: false ;
- capabilities: drop: ["ALL"] ;
- seccompProfile de type RuntimeDefault (ou Localhost).
readOnlyRootFilesystem et automountServiceAccountToken: false ne sont pas exigés par le profil,
mais sont recommandés.
```

### Exercice 3 — Protéger PostgreSQL

Écrivez une NetworkPolicy `notes-vers-postgres` qui n'autorise vers les Pods `app: postgres` que le trafic des Pods `app: notes` sur le port TCP 5432.

```solution-yaml
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: notes-vers-postgres
  namespace: smkcours
spec:
  podSelector:
    matchLabels:
      app: postgres
  policyTypes: ["Ingress"]
  ingress:
    - from:
        - podSelector:
            matchLabels:
              app: notes
      ports:
        - protocol: TCP
          port: 5432
```
"""

M5_L2 = r"""
## Helm : empaqueter des manifestes

Votre application compte maintenant une dizaine de manifestes, presque identiques entre la recette et la production : seuls l'image, le nombre de copies, le nom d'hôte ou les ressources changent. Copier les fichiers et les modifier à la main mène vite à des divergences. **Helm** est le gestionnaire de paquets le plus répandu pour Kubernetes.

| Notion | Définition |
|---|---|
| **chart** | un paquet : des modèles de manifestes et des valeurs par défaut |
| **values** | les paramètres d'une installation (fichier `values.yaml`, surchargeable) |
| **release** | une installation nommée d'un chart dans un namespace, avec son historique de révisions |
| **dépôt** | un emplacement où sont publiés des charts (serveur HTTP ou registre OCI) |

Un chart minimal :

```text
notes/
├── Chart.yaml          # nom, version du chart, version de l'application
├── values.yaml         # valeurs par défaut
└── templates/
    ├── deployment.yaml
    └── service.yaml
```

```yaml
# values.yaml
image:
  repository: smkcours-notes
  tag: "2.0"
replicas: 2
message: "Bonjour depuis Helm"
```

Les modèles utilisent le langage de gabarits de Go : `{{ ... }}` est remplacé par une valeur au rendu. Ce fichier n'est donc **pas** du YAML valide avant d'être rendu par Helm :

```yaml
# templates/deployment.yaml (extrait)
apiVersion: apps/v1
kind: Deployment
metadata:
  name: {{ .Release.Name }}
spec:
  replicas: {{ .Values.replicas }}
  template:
    spec:
      containers:
        - name: notes
          image: "{{ .Values.image.repository }}:{{ .Values.image.tag }}"
          env:
            - name: MESSAGE
              value: {{ .Values.message | quote }}
```

Les commandes du quotidien :

```bash
helm template notes ./notes -f values-recette.yaml   # afficher les manifestes rendus, sans rien installer
helm install notes ./notes -n smkcours -f values-recette.yaml
helm upgrade notes ./notes -n smkcours --set image.tag=2.1
helm history notes -n smkcours
helm rollback notes 1 -n smkcours
helm uninstall notes -n smkcours
```

Helm sert aussi à installer des logiciels tiers (contrôleurs d'Ingress, cert-manager, supervision) depuis leurs dépôts (`helm repo add`, puis `helm install`). Lisez toujours les valeurs par défaut d'un chart tiers, et `helm template` permet de relire ce qui sera réellement créé.

> Alternative intégrée à kubectl : **Kustomize** (`kubectl apply -k <dossier>`) ne fait pas de gabarits ; il part de manifestes YAML valides et leur applique des **superpositions** (*overlays*) par environnement. Les deux approches sont courantes, parfois combinées.

## Observabilité : journaux, métriques, traces

Observer un système, c'est pouvoir répondre à « que se passe-t-il ? » sans ajouter de code à chaque question. Trois sources se complètent :

| Signal | Question | Outils courants |
|---|---|---|
| **journaux** | que s'est-il passé, en détail ? | `kubectl logs` ; centralisation avec Fluent Bit, Loki, Elasticsearch ou OpenSearch |
| **métriques** | combien, à quelle vitesse, avec quelle tendance ? | metrics-server (`kubectl top`) ; Prometheus et Grafana |
| **traces** | par où est passée une requête, et où a-t-elle perdu du temps ? | OpenTelemetry, Jaeger, Tempo |

Règles de base : l'application écrit ses journaux sur la **sortie standard** (le kubelet les récupère, l'API notes le fait déjà) ; les journaux d'un Pod supprimé disparaissent avec lui, d'où la centralisation ; les **événements** Kubernetes ne sont conservés qu'un temps limité (une heure par défaut).

```bash
kubectl logs deploy/notes --tail=20        # un Pod du Deployment, 20 dernières lignes
kubectl logs -l app=notes --prefix         # tous les Pods du label, préfixés par leur nom
kubectl logs notes-6b8f9c7d5-4xkzp --previous   # le conteneur précédent, avant son dernier redémarrage
kubectl top pods                           # consommation actuelle (metrics-server requis)
```

## Une méthode de dépannage

Face à un problème, procédez toujours du général au particulier :

1. `kubectl get pods` (avec `-o wide`) : quel est l'état, combien de redémarrages, sur quel nœud ?
2. `kubectl describe pod <nom>` : conditions, état de chaque conteneur, dernier code de sortie et surtout **événements** en bas de la sortie ;
3. `kubectl logs <pod>` et `kubectl logs <pod> --previous` : que dit l'application ?
4. `kubectl get events --sort-by=.metadata.creationTimestamp` : chronologie du namespace ;
5. tester de l'intérieur : `kubectl exec`, `kubectl port-forward`, ou `kubectl debug` pour ajouter un conteneur d'outillage temporaire à un Pod dont l'image n'a pas de shell :

```bash
kubectl debug -it notes-6b8f9c7d5-4xkzp --image=busybox:1.36 --target=notes
```

## Les causes typiques

| État | Signification | Pistes |
|---|---|---|
| `ErrImagePull`, `ImagePullBackOff` | l'image ne peut pas être téléchargée | nom ou tag erroné, registre privé sans `imagePullSecrets`, image locale non chargée (kind) |
| `CrashLoopBackOff` | le conteneur démarre puis s'arrête, en boucle, avec des délais croissants | `logs --previous`, code de sortie ; variable manquante, base injoignable, mauvaise commande |
| `Pending` | aucun nœud ne peut accueillir le Pod | requêtes trop élevées, PVC non lié, contrainte de placement impossible, quota |
| `CreateContainerConfigError` | la configuration du conteneur est invalide | ConfigMap, Secret ou clé référencés introuvables |
| `OOMKilled` (dernier état) | dépassement de la limite mémoire | augmenter la limite ou corriger une fuite mémoire |
| `Running` mais `0/1` prêt | la sonde de disponibilité échoue | route de la sonde, port, dépendance indisponible |

Trois extraits de la section `Events` de `kubectl describe pod`, à titre d'exemples illustratifs (le texte exact varie selon les versions et l'environnement).

Une image mal orthographiée (`smkcours-note:2.0`) :

```text
Events:
  Type     Reason     Age                From               Message
  ----     ------     ----               ----               -------
  Normal   Scheduled  40s                default-scheduler  Successfully assigned smkcours/notes-7f9d8b6c4-q2x8z to smkcours-worker
  Normal   Pulling    18s (x2 over 39s)  kubelet            Pulling image "smkcours-note:2.0"
  Warning  Failed     17s (x2 over 38s)  kubelet            Error: ErrImagePull
  Warning  Failed     5s (x2 over 37s)   kubelet            Error: ImagePullBackOff
```

Un Pod qui demande plus de mémoire que n'en offre aucun nœud :

```text
Events:
  Type     Reason            Age   From               Message
  ----     ------            ----  ----               -------
  Warning  FailedScheduling  12s   default-scheduler  0/3 nodes are available: 1 node(s) had untolerated taint {node-role.kubernetes.io/control-plane: }, 2 Insufficient memory.
```

Un conteneur qui plante au démarrage, avec ses redémarrages successifs :

```text
Events:
  Type     Reason   Age                 From     Message
  ----     ------   ----                ----     -------
  Normal   Pulled   2m (x5 over 4m)     kubelet  Container image "smkcours-notes:3.0" already present on machine
  Warning  BackOff  15s (x12 over 3m)   kubelet  Back-off restarting failed container notes in pod notes-5c7b9d8f6-mz4kd_smkcours(…)
```

Dans le dernier cas, `describe` ne dit pas **pourquoi** l'application s'arrête : c'est `kubectl logs <pod> --previous` qui montre son dernier message d'erreur.

> Un Service qui ne répond pas, alors que les Pods sont `Running` ? Vérifiez dans l'ordre : `kubectl get endpointslices -l kubernetes.io/service-name=<service>` (adresses présentes ?), le `selector`, le `targetPort`, la readiness, puis les NetworkPolicies.

## Du cluster local au service managé

kind et minikube conviennent à l'apprentissage et aux tests. En production, la plupart des organisations utilisent un **service Kubernetes managé** : Google Kubernetes Engine (GKE), Amazon Elastic Kubernetes Service (EKS), Azure Kubernetes Service (AKS), ou les offres d'autres hébergeurs. Le fournisseur gère alors le plan de contrôle (disponibilité, sauvegarde d'etcd, mises à jour proposées) et intègre le cluster à son infrastructure : répartiteurs de charge pour les Services `LoadBalancer`, disques pour les PVC, gestion des identités, autoscaler de nœuds.

Ce qui **reste à votre charge** : vos manifestes, la sécurité de vos charges de travail (RBAC, Pod Security, NetworkPolicy, secrets), le choix et la mise à jour des nœuds selon les offres, la supervision de vos applications et la maîtrise des coûts. Les fonctionnalités, interfaces et tarifs évoluent souvent et diffèrent d'un fournisseur à l'autre : comparez-les dans leur documentation officielle au moment de choisir. Bonne nouvelle : les notions de cette formation sont les mêmes partout.

## À retenir

- **Helm** empaquette des manifestes en **charts** paramétrés par des **values** ; une **release** a un historique (`upgrade`, `rollback`). **Kustomize** est l'alternative sans gabarits.
- Journaux sur la sortie standard et centralisés ; métriques avec metrics-server et Prometheus ; traces avec OpenTelemetry.
- Méthode : `get` → `describe` (événements) → `logs` (`--previous`) → `events` → `exec`/`debug`.
- `ImagePullBackOff` : image ; `CrashLoopBackOff` : application ; `Pending` : placement ; `CreateContainerConfigError` : référence manquante.
- Un service **managé** prend en charge le plan de contrôle ; la sécurité et l'exploitation des applications restent les vôtres.

## Exercices

### Exercice 1 — Diagnostiquer

Pour chaque symptôme, donnez la cause la plus probable et la commande qui la confirme : (a) `CrashLoopBackOff` avec 7 redémarrages ; (b) `CreateContainerConfigError` ; (c) `Pending` depuis 5 minutes.

```solution-text
(a) L'application s'arrête au démarrage (configuration manquante, dépendance injoignable, commande erronée).
    Confirmer : kubectl logs <pod> --previous, et le code de sortie dans kubectl describe pod <pod>.
(b) Une ConfigMap, un Secret ou une clé référencés n'existent pas.
    Confirmer : kubectl describe pod <pod> (le message nomme l'objet ou la clé manquante).
(c) Aucun nœud ne convient : ressources insuffisantes, PVC non lié, contrainte de placement, quota.
    Confirmer : kubectl describe pod <pod>, événement FailedScheduling ; kubectl get pvc si un volume est en jeu.
```

### Exercice 2 — Paramétrer avec Helm

Écrivez la commande qui installe le chart `./notes` sous le nom `notes-recette` dans le namespace `recette`, avec 3 copies et l'image 2.1, puis celle qui revient à la révision 1.

```solution-bash
helm install notes-recette ./notes -n recette --set replicas=3 --set image.tag=2.1
helm rollback notes-recette 1 -n recette
# Pour des réglages durables, préférez un fichier : -f values-recette.yaml, versionné avec le chart.
```

### Exercice 3 — Managé ou non ?

Une entreprise hésite entre installer Kubernetes elle-même sur ses serveurs et un service managé. Citez deux tâches dont le service managé la décharge, et deux qui restent les siennes.

```solution-text
Prises en charge par le fournisseur : la disponibilité et les sauvegardes du plan de contrôle (dont etcd),
les mises à jour du plan de contrôle, l'intégration des répartiteurs de charge et des disques.
Restent à l'entreprise : ses manifestes et leurs mises à jour, la sécurité de ses applications
(RBAC, Pod Security, NetworkPolicy, secrets), la supervision applicative et la maîtrise des coûts.
```
"""

M5_L3 = r"""
## L'objectif

Ce mini-projet réunit toute la formation : vous allez déployer l'API notes avec une base **PostgreSQL**, dans un namespace sécurisé, avec configuration, secrets, sondes, mise à l'échelle automatique et mise à jour **sans interruption**.

Pour ce projet, l'équipe a fait évoluer l'API : la version 3.0 enregistre les notes dans PostgreSQL au lieu d'un fichier, ce qui la rend **sans état** et permet enfin plusieurs copies. Son code ne fait pas partie de la formation ; voici son **contrat** :

| Élément | Valeur |
|---|---|
| image | `smkcours-notes:3.0` (puis `3.1`), utilisateur 65534, port 8080 |
| variables lues | `DB_HOST`, `DB_PORT`, `DB_NAME`, `DB_USER`, `DB_PASSWORD`, `MESSAGE`, `APP_VERSION` |
| `/sante` | 200 si le processus répond (ne teste pas la base) |
| `/pret` | 200 seulement si la base est joignable |
| arrêt | sur SIGTERM, termine les requêtes en cours puis s'arrête |

Ces images sont fictives : si vous ne les avez pas, n'importe quelle application web qui respecte ce contrat convient, et les manifestes restent valables.

Cahier des charges : namespace au profil `restricted` ; configuration dans une ConfigMap, mot de passe dans un Secret jamais versionné ; base en StatefulSet avec volume persistant, joignable seulement par l'API ; API avec trois sondes, ressources, au moins 3 copies, HPA, budget de perturbation ; accès HTTP par Ingress ; mise à jour vérifiée sans erreur.

## Étape 1 — Namespace, configuration et secret

```yaml
# k8s/01-base.yaml
apiVersion: v1
kind: Namespace
metadata:
  name: smkcours-projet
  labels:
    pod-security.kubernetes.io/enforce: restricted
    pod-security.kubernetes.io/warn: restricted
---
apiVersion: v1
kind: ConfigMap
metadata:
  name: notes-config
  namespace: smkcours-projet
data:
  MESSAGE: "Bienvenue sur les notes de la promo"
  DB_HOST: "postgres"
  DB_PORT: "5432"
  DB_NAME: "notes"
```

Le Secret est créé à part, à partir d'un mot de passe aléatoire qui ne quitte pas votre machine :

```bash
kubectl apply -f k8s/01-base.yaml
openssl rand -base64 24 | tr -d '\n' > mot-de-passe.txt
kubectl -n smkcours-projet create secret generic postgres-auth \
  --from-literal=POSTGRES_USER=notes --from-file=POSTGRES_PASSWORD=./mot-de-passe.txt
```

## Étape 2 — PostgreSQL

```yaml
# k8s/02-postgres.yaml
apiVersion: v1
kind: Service
metadata:
  name: postgres
  namespace: smkcours-projet
spec:
  clusterIP: None
  selector:
    app: postgres
  ports:
    - name: postgres
      port: 5432
      targetPort: postgres
---
apiVersion: apps/v1
kind: StatefulSet
metadata:
  name: postgres
  namespace: smkcours-projet
spec:
  serviceName: postgres
  replicas: 1
  selector:
    matchLabels:
      app: postgres
  template:
    metadata:
      labels:
        app: postgres
    spec:
      automountServiceAccountToken: false
      securityContext:
        runAsNonRoot: true
        runAsUser: 999
        runAsGroup: 999
        fsGroup: 999
        seccompProfile:
          type: RuntimeDefault
      containers:
        - name: postgres
          image: postgres:16
          ports:
            - name: postgres
              containerPort: 5432
          env:
            - name: POSTGRES_DB
              valueFrom:
                configMapKeyRef:
                  name: notes-config
                  key: DB_NAME
            - name: POSTGRES_USER
              valueFrom:
                secretKeyRef:
                  name: postgres-auth
                  key: POSTGRES_USER
            - name: POSTGRES_PASSWORD
              valueFrom:
                secretKeyRef:
                  name: postgres-auth
                  key: POSTGRES_PASSWORD
            - name: PGDATA
              value: /var/lib/postgresql/data/pgdata
          readinessProbe:
            exec:
              command: ["sh", "-c", "pg_isready -U \"$POSTGRES_USER\" -d \"$POSTGRES_DB\""]
            periodSeconds: 5
          livenessProbe:
            exec:
              command: ["sh", "-c", "pg_isready -U \"$POSTGRES_USER\" -d \"$POSTGRES_DB\""]
            initialDelaySeconds: 30
            periodSeconds: 10
          resources:
            requests:
              cpu: 250m
              memory: 256Mi
            limits:
              memory: 512Mi
          securityContext:
            allowPrivilegeEscalation: false
            capabilities:
              drop: ["ALL"]
          volumeMounts:
            - name: donnees
              mountPath: /var/lib/postgresql/data
  volumeClaimTemplates:
    - metadata:
        name: donnees
      spec:
        accessModes: ["ReadWriteOnce"]
        resources:
          requests:
            storage: 1Gi
```

Le profil `restricted` impose de tourner en non-root : on lance donc PostgreSQL directement avec l'utilisateur `postgres` de l'image (999) et `fsGroup` lui donne le volume.

## Étape 3 — L'API

```yaml
# k8s/03-notes.yaml
apiVersion: v1
kind: ServiceAccount
metadata:
  name: notes
  namespace: smkcours-projet
automountServiceAccountToken: false
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: notes
  namespace: smkcours-projet
spec:
  selector:
    matchLabels:
      app: notes
  strategy:
    type: RollingUpdate
    rollingUpdate:
      maxSurge: 1
      maxUnavailable: 0
  template:
    metadata:
      labels:
        app: notes
    spec:
      serviceAccountName: notes
      securityContext:
        runAsNonRoot: true
        runAsUser: 65534
        runAsGroup: 65534
        seccompProfile:
          type: RuntimeDefault
      containers:
        - name: notes
          image: smkcours-notes:3.0
          ports:
            - name: http
              containerPort: 8080
          envFrom:
            - configMapRef:
                name: notes-config
          env:
            - name: APP_VERSION
              value: "3.0"
            - name: DB_USER
              valueFrom:
                secretKeyRef:
                  name: postgres-auth
                  key: POSTGRES_USER
            - name: DB_PASSWORD
              valueFrom:
                secretKeyRef:
                  name: postgres-auth
                  key: POSTGRES_PASSWORD
          startupProbe:
            httpGet: {path: /sante, port: http}
            periodSeconds: 2
            failureThreshold: 15
          livenessProbe:
            httpGet: {path: /sante, port: http}
            periodSeconds: 10
          readinessProbe:
            httpGet: {path: /pret, port: http}
            periodSeconds: 5
            failureThreshold: 2
          resources:
            requests:
              cpu: 100m
              memory: 64Mi
            limits:
              memory: 128Mi
          securityContext:
            allowPrivilegeEscalation: false
            readOnlyRootFilesystem: true
            capabilities:
              drop: ["ALL"]
---
apiVersion: v1
kind: Service
metadata:
  name: notes
  namespace: smkcours-projet
spec:
  selector:
    app: notes
  ports:
    - name: http
      port: 80
      targetPort: http
---
apiVersion: autoscaling/v2
kind: HorizontalPodAutoscaler
metadata:
  name: notes
  namespace: smkcours-projet
spec:
  scaleTargetRef:
    apiVersion: apps/v1
    kind: Deployment
    name: notes
  minReplicas: 3
  maxReplicas: 8
  metrics:
    - type: Resource
      resource:
        name: cpu
        target:
          type: Utilization
          averageUtilization: 70
---
apiVersion: policy/v1
kind: PodDisruptionBudget
metadata:
  name: notes
  namespace: smkcours-projet
spec:
  minAvailable: 2
  selector:
    matchLabels:
      app: notes
```

Pas de `replicas` : le HPA fixe le nombre de copies (3 au minimum). Le **PodDisruptionBudget** garantit qu'au moins 2 Pods restent disponibles lors des interruptions volontaires, comme la vidange d'un nœud pour maintenance (`kubectl drain`). La readiness sur `/pret` retire du trafic un Pod qui perd la base, sans le redémarrer ; la liveness sur `/sante` ne dépend pas de la base.

## Étape 4 — Ingress et cloisonnement réseau

```yaml
# k8s/04-reseau.yaml
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: notes
  namespace: smkcours-projet
spec:
  ingressClassName: nginx
  rules:
    - host: notes.smkcours.local
      http:
        paths:
          - path: /
            pathType: Prefix
            backend:
              service:
                name: notes
                port:
                  name: http
---
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: refus-par-defaut
  namespace: smkcours-projet
spec:
  podSelector: {}
  policyTypes: ["Ingress"]
---
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: controleur-vers-notes
  namespace: smkcours-projet
spec:
  podSelector:
    matchLabels:
      app: notes
  policyTypes: ["Ingress"]
  ingress:
    - from:
        - namespaceSelector:
            matchLabels:
              kubernetes.io/metadata.name: ingress-nginx   # namespace de votre contrôleur
      ports:
        - protocol: TCP
          port: 8080
---
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: notes-vers-postgres
  namespace: smkcours-projet
spec:
  podSelector:
    matchLabels:
      app: postgres
  policyTypes: ["Ingress"]
  ingress:
    - from:
        - podSelector:
            matchLabels:
              app: notes
      ports:
        - protocol: TCP
          port: 5432
```

Adaptez `ingressClassName` et le namespace du contrôleur à votre cluster. Les ports d'une NetworkPolicy sont ceux **des Pods** (8080), pas ceux du Service (80).

## Étape 5 — Déployer et vérifier

```bash
kubectl apply -f k8s/
kubectl -n smkcours-projet rollout status statefulset/postgres
kubectl -n smkcours-projet rollout status deployment/notes
kubectl -n smkcours-projet get pods,svc,pvc,hpa
curl -X POST -d "Projet : déployer sur Kubernetes" http://notes.smkcours.local/notes
curl http://notes.smkcours.local/notes
```

Vérifiez point par point plutôt que de supposer :

| Contrôle | Commande | Attendu |
|---|---|---|
| Pods prêts | `get pods` | `postgres-0` et 3 Pods `notes-…` en `1/1 Running` |
| volume | `get pvc` | `donnees-postgres-0` en `Bound` |
| persistance | `kubectl -n smkcours-projet delete pod postgres-0`, puis `curl …/notes` | la note est toujours là |
| sécurité | `kubectl auth can-i get secrets -n smkcours-projet --as=system:serviceaccount:smkcours-projet:notes` | `no` |
| réseau | depuis un autre namespace, tenter de joindre `postgres.smkcours-projet:5432` | refusé (si le plugin réseau applique les NetworkPolicies) |

## Étape 6 — Mise à l'échelle

Générez de la charge depuis votre machine (plusieurs boucles `curl` en parallèle ou un outil de test de charge) et observez :

```bash
kubectl -n smkcours-projet get hpa notes -w
```

Le nombre de copies augmente quand l'utilisation moyenne dépasse 70 % des requêtes, puis redescend vers 3 quelques minutes après l'arrêt de la charge. Tous les Pods partagent la même base : `GET /notes` renvoie désormais la même liste quel que soit le Pod atteint.

## Étape 7 — Mise à jour sans interruption

Dans un premier terminal, sondez l'API en continu :

```bash
while true; do curl -s -o /dev/null -w "%{http_code}\n" http://notes.smkcours.local/sante; sleep 0.2; done
```

Dans un second, passez à la version 3.1 : modifiez l'image et `APP_VERSION` dans `k8s/03-notes.yaml`, puis :

```bash
kubectl apply -f k8s/03-notes.yaml
kubectl -n smkcours-projet rollout status deployment/notes
```

Le premier terminal ne doit afficher que des `200`. Trois mécanismes y contribuent : `maxUnavailable: 0` ne supprime un ancien Pod qu'une fois un nouveau **prêt** ; la readiness empêche d'envoyer du trafic à un Pod qui démarre ; l'API termine ses requêtes en cours sur SIGTERM. Si la version 3.1 échoue à sa sonde, le déploiement se bloque sans toucher aux anciens Pods : `kubectl -n smkcours-projet rollout undo deployment/notes`, puis remettez le manifeste en cohérence.

> Il reste un court instant entre l'envoi de SIGTERM et la mise à jour des règles réseau de tous les nœuds : une application très sollicitée peut y perdre quelques requêtes. C'est pourquoi l'arrêt gracieux et, côté client, une nouvelle tentative en cas d'erreur restent indispensables.

## Liste de contrôle finale

- [ ] namespace en `restricted`, tous les Pods admis ;
- [ ] aucun mot de passe dans les fichiers du dépôt ; `mot-de-passe.txt` exclu de Git ;
- [ ] trois sondes sur l'API, liveness indépendante de la base ;
- [ ] requêtes et limites mémoire partout ; HPA actif (`kubectl get hpa`) ;
- [ ] données conservées après suppression de `postgres-0` ;
- [ ] mise à jour 3.0 → 3.1 sans aucune erreur, retour arrière testé.

## À retenir

- Une application web sur Kubernetes combine : ConfigMap et Secret, StatefulSet et PVC pour la base, Deployment, Service et Ingress pour l'API.
- La **readiness** et `maxUnavailable: 0` rendent les mises à jour sans interruption ; la liveness ne teste jamais la base.
- Le **HPA** remplace `replicas` ; le **PodDisruptionBudget** protège la disponibilité pendant les maintenances.
- Sécurité en couches : profil `restricted`, jeton désactivé, NetworkPolicies, secret hors du dépôt.
- On **vérifie** chaque exigence par une commande, plutôt que de la supposer.

## Pour aller plus loin

1. Ajoutez le CronJob de sauvegarde du module 4 dans `smkcours-projet` (en le rendant conforme au profil `restricted`) et testez une restauration.
2. Transformez le dossier `k8s/` en chart Helm avec des valeurs `recette` et `production`.
3. Ajoutez une NetworkPolicy `Egress` qui n'autorise l'API qu'à joindre PostgreSQL et le DNS.
4. Remplacez le StatefulSet par un opérateur PostgreSQL ou une base managée, et comparez.
"""

QUIZ_M3 = [
    ("single", "Pourquoi le tableau doit-il appeler l'API par un Service plutôt que par l'adresse IP d'un Pod ?", None,
     ["Parce que les adresses des Pods changent et qu'il y en a plusieurs ; le Service offre un nom et une adresse stables", "Parce que les Pods n'ont pas d'adresse IP", "Parce qu'un Service chiffre automatiquement le trafic", "Parce que les Pods refusent les connexions directes"], [0],
     "Chaque Pod a une IP, mais elle change à chaque recréation, et une application a souvent plusieurs copies. Le Service fournit une adresse virtuelle et un nom DNS stables, et répartit le trafic entre les Pods prêts."),
    ("single", "Dans un Service, que désigne targetPort ?", None,
     ["Le port ouvert sur chaque nœud", "Le port que les clients du Service appellent", "Le port sur lequel les Pods écoutent", "Le port du serveur DNS"], [2],
     "port est le port du Service, appelé par les clients ; targetPort est celui des Pods, éventuellement par son nom (http) ; nodePort est le port ouvert sur les nœuds pour un NodePort."),
    ("single", "Depuis un Pod du namespace recette, quel nom permet de joindre le Service notes du namespace smkcours ?", None,
     ["notes", "notes.recette", "smkcours.notes", "notes.smkcours"], [3],
     "Le nom court notes ne fonctionne que dans le même namespace. Depuis un autre namespace, on ajoute le namespace : notes.smkcours (ou le nom complet notes.smkcours.svc.cluster.local)."),
    ("multiple", "Un Service ne répond pas et ses EndpointSlices sont vides. Quelles causes sont plausibles ?", None,
     ["Le selector du Service ne correspond aux labels d'aucun Pod",
      "Aucun Pod n'est prêt (sonde de disponibilité en échec)",
      "Le Service est de type ClusterIP",
      "Le namespace contient une ConfigMap"], [0, 1],
     "Les EndpointSlices ne listent que les Pods prêts qui correspondent au sélecteur. Un sélecteur erroné ou des Pods non prêts les laissent vides. Le type ClusterIP et la présence d'une ConfigMap n'y sont pour rien."),
    ("true_false", "Un objet Ingress suffit à exposer une application en HTTP, même si aucun contrôleur d'Ingress n'est installé.", None,
     ["Vrai", "Faux"], [1],
     "L'Ingress n'est qu'une description de règles. Il faut un contrôleur d'Ingress (un reverse proxy qui lit ces objets) pour que le trafic soit réellement routé."),
    ("single", "Avec path: /notes et pathType: Prefix, quel chemin ne correspond PAS ?", None,
     ["/notes", "/notesbis", "/notes/42", "/notes/"], [1],
     "Prefix compare des segments séparés par des barres obliques : /notes, /notes/ et /notes/42 commencent par le segment notes, mais /notesbis a un segment différent."),
    ("single", "Que faut-il pour qu'un Ingress serve tableau.smkcours.local en HTTPS ?", None,
     ["Passer le Service cible en type LoadBalancer", "Ajouter le port 443 dans le Deployment", "Un Secret de type kubernetes.io/tls référencé dans spec.tls", "Une ConfigMap contenant le certificat"], [2],
     "Le contrôleur termine TLS avec le certificat et la clé rangés dans un Secret kubernetes.io/tls, référencé par spec.tls avec la liste des hôtes. cert-manager peut créer et renouveler ce Secret automatiquement."),
    ("single", "Vous modifiez une ConfigMap lue par variables d'environnement. Que se passe-t-il dans les Pods existants ?", None,
     ["Rien : il faut recréer les Pods, par exemple avec kubectl rollout restart", "Les variables sont mises à jour en quelques secondes", "Les Pods sont redémarrés automatiquement", "La ConfigMap est refusée tant que des Pods l'utilisent"], [0],
     "Les variables d'environnement sont fixées au démarrage du conteneur. Seuls les volumes de ConfigMap sont mis à jour à chaud (après un délai, sauf subPath). kubectl rollout restart recrée progressivement les Pods."),
    ("multiple", "Quelles affirmations sur les Secrets Kubernetes sont exactes ?", None,
     ["Leurs valeurs sont encodées en base64, ce qui n'est pas un chiffrement",
      "Ils sont toujours chiffrés dans etcd, sans configuration",
      "Une personne qui peut créer des Pods dans le namespace peut lire leur contenu",
      "Le chiffrement au repos d'etcd peut être activé pour mieux les protéger"], [0, 2, 3],
     "Base64 est réversible par tous. Le chiffrement au repos n'est pas actif par défaut sur un cluster installé soi-même : il faut le configurer (les offres managées le proposent souvent). Créer un Pod qui monte le Secret suffit à en lire le contenu."),
    ("single", "Un Pod affiche CreateContainerConfigError juste après le déploiement. Quelle est la cause la plus probable ?", None,
     ["L'image n'existe pas", "La sonde de vie échoue", "Le nœud manque de mémoire", "Une ConfigMap ou un Secret référencé est introuvable"], [3],
     "Kubernetes ne peut pas construire la configuration du conteneur si une ConfigMap, un Secret ou une clé référencés manquent. Une image absente donnerait ErrImagePull, un manque de mémoire Pending."),
]

QUIZ_M4 = [
    ("single", "Quelle est la durée de vie d'un volume emptyDir ?", None,
     ["Celle du Pod : il survit aux redémarrages de conteneur mais disparaît avec le Pod", "Celle du conteneur : il est vidé à chaque redémarrage", "Celle du nœud", "Illimitée, comme un PVC"], [0],
     "Un emptyDir est créé avec le Pod et supprimé avec lui. Il survit aux redémarrages des conteneurs du Pod, ce qui en fait un bon cache ou un dossier d'échange, mais pas un stockage durable."),
    ("single", "Quelle est la différence entre un PersistentVolume et un PersistentVolumeClaim ?", None,
     ["Aucune, ce sont deux noms du même objet", "Le PVC est le disque, le PV est le Pod qui l'utilise", "Le PV est le stockage réel (ressource du cluster), le PVC est la demande d'une application (dans un namespace)", "Le PV n'existe que sur les clouds"], [2],
     "Le PVC exprime un besoin (taille, mode d'accès, classe) dans un namespace ; Kubernetes le lie à un PV, qui représente un stockage réel, créé à l'avance ou dynamiquement par une StorageClass."),
    ("single", "Que signifie le mode d'accès ReadWriteOnce ?", None,
     ["Le volume ne peut être écrit qu'une seule fois", "Le volume est en lecture seule", "Un seul conteneur dans tout le cluster peut le lire", "Le volume est monté en lecture-écriture par un seul nœud à la fois"], [3],
     "RWO limite l'attachement en lecture-écriture à un seul nœud ; plusieurs Pods de ce nœud peuvent l'utiliser. Pour un seul Pod, il existe ReadWriteOncePod ; pour plusieurs nœuds, ReadWriteMany."),
    ("multiple", "Qu'apporte un StatefulSet par rapport à un Deployment ?", None,
     ["Des noms de Pods stables et ordonnés (postgres-0, postgres-1…)",
      "Un PVC propre à chaque Pod grâce aux volumeClaimTemplates",
      "La réplication automatique des données de la base",
      "Un nom DNS par Pod via un Service headless"], [0, 1, 3],
     "Le StatefulSet garantit identité, volume et DNS stables pour chaque Pod. La réplication des données reste le travail du logiciel lui-même ou d'un opérateur spécialisé."),
    ("true_false", "Supprimer un StatefulSet supprime aussi, par défaut, les PVC créés par ses volumeClaimTemplates.", None,
     ["Vrai", "Faux"], [1],
     "Par défaut, les PVC sont conservés pour protéger les données contre une erreur de manipulation. Il faut les supprimer explicitement quand on n'en a plus besoin."),
    ("single", "Quelle valeur de restartPolicy est interdite dans le modèle de Pod d'un Job ?", None,
     ["Never", "Always", "OnFailure", "Aucune n'est interdite"], [1],
     "Un Job attend que ses Pods se terminent avec succès. Always relancerait le conteneur même après un succès, ce qui est incompatible : seules Never et OnFailure sont acceptées."),
    ("single", "Un CronJob a pour calendrier \"30 2 * * *\" et concurrencyPolicy: Forbid. Que se passe-t-il si l'exécution de la veille tourne encore à 2 h 30 ?", None,
     ["Une seconde exécution démarre en parallèle", "L'exécution en cours est arrêtée et remplacée",
      "La nouvelle exécution est sautée", "Le CronJob est supprimé"], [2],
     "Forbid empêche le chevauchement : l'exécution prévue est sautée tant que la précédente n'est pas terminée. Allow (par défaut) lancerait une seconde exécution, Replace remplacerait celle en cours."),
    ("single", "La base de données de l'API est indisponible. Quelle sonde ne doit surtout pas échouer à cause de cela ?", None,
     ["La liveness", "La readiness", "Aucune, toutes doivent tester la base", "La startup, seulement après le démarrage"], [0],
     "Une liveness qui teste la base redémarrerait en boucle tous les Pods de l'API sans rien résoudre. La liveness ne teste que le processus ; la readiness peut retirer les Pods du trafic tant que la base manque."),
    ("multiple", "Que se passe-t-il quand un conteneur dépasse ses limites ?", None,
     ["Au-delà de la limite processeur, il est ralenti",
      "Au-delà de la limite mémoire, il est tué (OOMKilled)",
      "Au-delà de la limite processeur, il est tué immédiatement",
      "Au-delà de la limite mémoire, le nœud lui attribue plus de mémoire"], [0, 1],
     "Le processeur est une ressource compressible : le noyau limite le temps de calcul (throttling). La mémoire ne l'est pas : le conteneur qui dépasse sa limite est tué (code 137) puis redémarré selon restartPolicy."),
    ("single", "Un HPA vise 70 % d'utilisation processeur. Deux Pods tournent à 140 % de leurs requêtes. Combien de copies demande-t-il (sans borne atteinte) ?", None,
     ["2", "3", "6", "4"], [3],
     "Le calcul de base est ceil(copies × utilisation / cible) = ceil(2 × 140 / 70) = 4. Le résultat est ensuite borné par minReplicas et maxReplicas."),
]

QUIZ_M5 = [
    ("single", "Par défaut, deux Pods de namespaces différents peuvent-ils communiquer ?", None,
     ["Oui, le réseau est ouvert tant qu'aucune NetworkPolicy ne le restreint", "Non, les namespaces isolent le réseau", "Seulement s'ils ont le même label", "Seulement via un Ingress"], [0],
     "Le namespace est une frontière de noms, de droits et de quotas, pas de réseau. Sans NetworkPolicy (et sans plugin réseau qui les applique), tous les Pods se joignent."),
    ("single", "Que fait un RoleBinding ?", None,
     ["Il crée un nouvel utilisateur", "Il lie un Pod à un nœud", "Il attribue les permissions d'un Role ou d'un ClusterRole à des sujets, dans un namespace", "Il chiffre les Secrets d'un namespace"], [2],
     "Le Role liste des permissions ; le RoleBinding les accorde à des sujets (utilisateurs, groupes, ServiceAccounts) dans son namespace. Un RoleBinding peut aussi référencer un ClusterRole pour le limiter à ce namespace."),
    ("single", "Quelle commande vérifie si le compte de service lecteur peut supprimer des Pods dans smkcours ?", None,
     ["kubectl get pods --as lecteur", "kubectl rbac check lecteur", "kubectl describe serviceaccount lecteur", "kubectl auth can-i delete pods -n smkcours --as=system:serviceaccount:smkcours:lecteur"], [3],
     "kubectl auth can-i interroge le serveur d'API sur une action précise ; --as permet d'emprunter l'identité d'un compte de service, sous la forme system:serviceaccount:<namespace>:<nom>."),
    ("multiple", "Quelles exigences font partie du profil Pod Security restricted ?", None,
     ["Exécution en non-root", "allowPrivilegeEscalation: false",
      "Suppression de toutes les capabilities", "Au moins trois copies du Pod"], [0, 1, 2],
     "Le profil restricted exige notamment non-root, l'interdiction d'élévation de privilèges, la suppression des capabilities et un profil seccomp. Le nombre de copies n'a rien à voir avec la sécurité des Pods."),
    ("true_false", "Une NetworkPolicy est toujours appliquée dès qu'elle est acceptée par le serveur d'API.", None,
     ["Vrai", "Faux"], [1],
     "C'est le plugin réseau qui applique les NetworkPolicies. S'il ne les prend pas en charge, elles sont enregistrées mais sans effet : il faut tester qu'une connexion interdite est bien refusée."),
    ("single", "Pourquoi désactiver automountServiceAccountToken pour l'API notes ?", None,
     ["Pour accélérer le démarrage du Pod",
      "Parce qu'elle n'appelle pas l'API Kubernetes : un attaquant qui la compromet n'obtiendrait aucun jeton",
      "Parce que le profil baseline l'exige",
      "Pour que le Pod ne puisse plus lire ses ConfigMaps"], [1],
     "Le jeton monté permet d'appeler l'API Kubernetes avec les droits du compte de service. Une application qui n'en a pas besoin ne doit pas le recevoir : c'est le moindre privilège. Les ConfigMaps montées ou en variables restent accessibles."),
    ("single", "Un Pod est en CrashLoopBackOff. Quelle commande montre le plus directement pourquoi l'application s'arrête ?", None,
     ["kubectl get nodes", "kubectl get ingress", "kubectl logs <pod> --previous", "kubectl rollout history deployment/notes"], [2],
     "--previous affiche le journal du conteneur précédent, celui qui vient de s'arrêter : on y lit le dernier message d'erreur. describe donne le code de sortie et les événements, mais pas la raison applicative."),
    ("multiple", "Quelles causes peuvent laisser un Pod en Pending ?", None,
     ["Aucun nœud n'a assez de ressources non réservées pour ses requêtes",
      "Un PVC qu'il utilise n'est pas lié",
      "L'application écrit une erreur dans ses journaux",
      "Une contrainte de placement n'est satisfaite par aucun nœud"], [0, 1, 3],
     "Pending signifie que le Pod n'a pas pu être placé ou démarré : ressources, volume non lié ou contraintes. Une erreur dans les journaux suppose au contraire que le conteneur a démarré."),
    ("single", "Que permet la commande helm rollback notes 1 ?", None,
     ["Revenir à la révision 1 de la release notes", "Supprimer le chart notes", "Afficher la première ligne du fichier values.yaml", "Installer la version 1 de Helm"], [0],
     "Helm conserve l'historique des révisions d'une release (helm history). rollback réapplique les manifestes d'une révision antérieure, ce qui est l'équivalent de rollout undo pour l'ensemble des objets du chart."),
    ("single", "Dans le mini-projet, pourquoi la mise à jour 3.0 → 3.1 se fait-elle sans interruption ?", None,
     ["Parce que le HPA double les copies pendant la mise à jour", "Parce que le PodDisruptionBudget bloque toute mise à jour", "Parce que la stratégie Recreate est utilisée", "Parce que maxUnavailable: 0 et la readiness ne retirent un ancien Pod qu'une fois un nouveau prêt"], [3],
     "Le Deployment ajoute un Pod à la fois (maxSurge: 1) et n'en retire un ancien que lorsque le nouveau passe sa sonde de disponibilité ; l'arrêt gracieux de l'application fait le reste. Recreate provoquerait une coupure, et le PDB ne concerne que les interruptions volontaires comme la vidange d'un nœud."),
]
