# Déploiement — SMK Academy

Hébergeur officiel : **Render** depuis le 04/12/2026 (Netlify abandonné ; pas de Vercel). Base de données : **Supabase**, projet `smk-academy-dev` (réf. `xebdrfqotzfitbtxeohp`, région eu-west-2).

## 1. Supabase

Migrations (déjà appliquées sur `smk-academy-dev` le 04/11/2026) :

| Fichier | Contenu |
|---|---|
| `20261104090000_init_schema.sql` | tables, RLS, fonctions RPC |
| `20261104091000_seed_python_debutant.sql` | catalogue + formation Python (appliqué en deux parties : catalogue/quiz puis leçons) |
| `20261104092000_harden_grants.sql` | révocation des privilèges par défaut |

Pour régénérer le contenu après modification de `content/python_debutant.py` :

```bash
python3 scripts/build_seed.py > supabase/migrations/<horodatage>_seed_python_debutant.sql
```

Le script est idempotent (UUID déterministes) : il met à jour le contenu sans effacer la progression.

### Réglages Auth à faire dans le tableau de bord Supabase

Authentication > URL Configuration :

- **Site URL** : l'URL Render définitive (ex. `https://smk-academy.onrender.com`, ou votre domaine)
- **Redirect URLs** : `https://smk-academy.onrender.com/**` et `http://localhost:3000/**`. Retirer les anciennes URL Netlify une fois Render validé.

Authentication > Emails : le service d'email intégré de Supabase est limité (quelques emails par heure) et réservé aux tests. Avant l'ouverture au public, configurer un SMTP (Resend, Brevo, Postmark…) dans Authentication > SMTP Settings.

## 2. Render

Le fichier `render.yaml` (Blueprint) décrit le service web : Node 22, région Frankfurt, build
`npm ci --include=dev && npm run build` (le script `postbuild` importe ensuite les formations), démarrage `npm start` (`next start`
écoute sur le port fourni par Render), redéploiement automatique à chaque commit sur `main`.

1. Render > New > Blueprint > connecter GitHub > `SALAHmdk/smk_academy`, branche `main`.
2. Render demande la valeur des variables marquées `sync: false` :
   - `NEXT_PUBLIC_SITE_URL` = URL publique du service (ex. `https://smk-academy.onrender.com`). Si elle n'est pas
     encore connue, mettre cette valeur, puis la corriger après création et relancer un déploiement
     (les variables `NEXT_PUBLIC_*` sont figées au moment du build).
   - `CONTENT_IMPORT_TOKEN` = jeton d'import des formations (secret, jamais dans le dépôt).
   - `STRIPE_SECRET_KEY`, `STRIPE_WEBHOOK_SECRET`, `PAYMENTS_WEBHOOK_TOKEN` : laisser vides jusqu'à la configuration
     des paiements (section 3).
   `NEXT_PUBLIC_SUPABASE_URL` et `NEXT_PUBLIC_SUPABASE_PUBLISHABLE_KEY` (publique par conception) sont déjà dans le Blueprint.
3. Après le premier déploiement, reporter l'URL dans la configuration Auth de Supabase (section 1).
4. Le journal du build doit afficher une ligne `[contenu] …` par formation (`importée` ou `inchangée`).

Offre `free` : le service se met en veille après une période sans visite ; le premier chargement suivant prend
plusieurs dizaines de secondes. Passer à `starter` (payant) pour un service toujours actif.
HTTPS est fourni automatiquement par Render. Domaine personnalisé : Settings > Custom Domains, puis mettre à jour
`NEXT_PUBLIC_SITE_URL`, Supabase Auth et l'endpoint Stripe.

L'ancien site Netlify (`smk-academy.netlify.app`) et `netlify.toml` restent en place tant que Render n'est pas
validé ; leur suppression se fera avec l'accord du propriétaire.

## 3. Paiements Stripe (mode test)

Tant que ces trois variables manquent, la page Tarifs affiche « Paiement en ligne bientôt disponible » ; les codes promo et les accès offerts fonctionnent déjà.

1. **Stripe (mode test)** : Développeurs → Clés API → copier la clé secrète `sk_test_…`.
2. **Webhook Stripe** : Développeurs → Webhooks → Ajouter un endpoint `https://smk-academy.onrender.com/api/webhooks/stripe` avec les événements
   `checkout.session.completed`, `customer.subscription.created`, `customer.subscription.updated`, `customer.subscription.deleted`, `invoice.paid`, `invoice.payment_failed` → copier le secret `whsec_…`.
3. **Jeton base de données** : générer un jeton aléatoire (`openssl rand -hex 32`), puis enregistrer son empreinte dans Supabase (SQL Editor) :
   `insert into private.app_secrets (name, sha256_hex) values ('payments_webhook', encode(extensions.digest('<jeton>', 'sha256'), 'hex')) on conflict (name) do update set sha256_hex = excluded.sha256_hex, updated_at = now();`
4. **Render** → service `smk-academy` → Environment : `STRIPE_SECRET_KEY`, `STRIPE_WEBHOOK_SECRET`, `PAYMENTS_WEBHOOK_TOKEN`, puis « Save, rebuild, and deploy ».
5. **Portail client Stripe** : Paramètres → Billing → Portail client → activer (résiliation, moyens de paiement, factures).
6. Moyens de paiement : Paramètres → Moyens de paiement (carte, Apple Pay, Google Pay, Link ; PayPal selon l'éligibilité du compte).

Sécurité : signature Stripe vérifiée (HMAC-SHA256, 5 min), événements réels (`livemode`) refusés par l'application ET par la base, idempotence par identifiant d'événement, prix lus en base uniquement.

## 4. Vérification après déploiement

```bash
E2E_BASE_URL=https://smk-academy.onrender.com E2E_EMAIL=... E2E_PASSWORD=... npm run e2e
```

Puis exécuter `supabase/tests/security_and_grading.sql` dans l'éditeur SQL Supabase : le rapport s'affiche dans le message d'erreur final (toutes les données de test sont annulées).
