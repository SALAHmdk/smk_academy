# Audit de sécurité SMK Academy — 29 décembre 2026

Périmètre : code du dépôt `SALAHmdk/smk_academy` (commit a97bf29), base Supabase `smk-academy-dev`, configuration Render.
Aucun test de charge ni scan intrusif n'a été lancé contre le site public.

Légende : **Testé** = vérifié par un test exécuté ; **Vérifié** = constaté en lisant le code ou la configuration ; **À faire** = action du propriétaire.

| # | Point | Constat | Modification | À faire |
|---|---|---|---|---|
| 1 | Connexion et hachage des mots de passe | La connexion passe par Supabase Auth, qui stocke les mots de passe hachés en **bcrypt** (jamais en clair, jamais dans les tables de l'application). Mot de passe de 8 à 72 caractères, vérifié côté serveur. Double authentification (TOTP) disponible, obligatoire pour l'administration. | Aucune. | Supabase > Authentication > Sign In / Providers > Email : activer « Leaked password protection » (refuse les mots de passe déjà fuités) et fixer la longueur minimale à 8. |
| 2 | Clés API côté serveur | Seule la clé **publishable** Supabase est envoyée au navigateur (publique par conception). Stripe, jetons d'import et de webhook, clés France Travail et Adzuna ne sont lus que dans des fichiers serveur (`server-only`). Aucune clé secrète dans le JavaScript compilé (`.next/static`). | Aucune (déjà corrigé le 27/12). | Rien. |
| 3 | Chacun ne voit que ses données | Les 22 tables ont la sécurité ligne par ligne (RLS) activée. Progression, notes, candidatures, paiements, abonnements, profils : lecture limitée à `auth.uid() = user_id` (ou administrateur). Aucune écriture directe des étudiants : tout passe par des fonctions contrôlées. Un étudiant ne peut modifier que son nom (le rôle n'est pas modifiable). | Aucune. | Facultatif : retirer le droit d'exécution public de la fonction `rls_auto_enable` (fonction Supabase qui active la RLS sur les nouvelles tables ; inoffensive car non appelable directement). Je peux le faire avec votre accord. |
| 4 | HTTPS partout | Render sert le site en HTTPS et redirige http vers https. En-tête HSTS (2 ans) : le navigateur refuse ensuite le http. | Aucune. | Rien. |
| 5 | Formulaires vérifiés sur le serveur | Toutes les actions serveur qui reçoivent des données (40 au total) les valident avec Zod (types, longueurs, formats, listes de valeurs). Les limites métier (Premium, nombre de candidatures, notes) sont revérifiées en base. | Aucune. | Rien. |
| 6 | Failles XSS | React échappe tout le texte affiché. Le Markdown des leçons ignore le HTML brut et neutralise les liens `javascript:`. Aucun `dangerouslySetInnerHTML`. Nouvelle CSP (point 20) en deuxième barrière. | Test ajouté : liens `javascript:` et attributs `onerror` supprimés (**testé**). | Rien. |
| 7 | Injection SQL | Aucune requête SQL écrite à la main dans l'application : uniquement le client Supabase (paramètres échappés) et des fonctions Postgres à paramètres typés. Seule fonction avec SQL dynamique (`jobs_refresh`) : aucune donnée saisie par un utilisateur, non appelable depuis l'API. | Aucune. | Rien. |
| 8 | Limite des tentatives de connexion | Supabase limite par adresse IP, mais ici toutes les connexions viennent de l'IP du serveur Render : un attaquant n'était donc pas limité individuellement. | **Ajout d'un limiteur côté serveur** : 5 essais par email et 20 par IP en 15 min pour la connexion ; 3 par email / 5 par IP par heure pour l'inscription ; 3 / 10 par heure pour « mot de passe oublié ». **Testé** : le 6e essai est refusé, même avec le bon mot de passe. Limite connue : compteurs en mémoire, remis à zéro au redémarrage du service. | Rien. |
| 9 | Protection CSRF | Les formulaires sont des actions serveur Next.js : Next.js refuse toute requête dont l'origine diffère du site. Cookies `SameSite=Lax`. Le webhook Stripe est protégé par signature HMAC. | Aucune. | Rien. |
| 10 | Cookies de session | Les cookies de session étaient lisibles par JavaScript (réglage par défaut de Supabase). | **Cookies de session `HttpOnly`, `Secure` (production) et `SameSite=Lax`** ; cookie de thème passé en `Secure`. **Testé** dans Chrome : `HttpOnly=true Secure=true SameSite=Lax`, `document.cookie` ne voit pas la session. | Rien. |
| 11 | Expiration des liens de réinitialisation | Liens à usage unique, valables 1 heure par défaut chez Supabase. Réponse identique que le compte existe ou non. | Limite d'envois ajoutée (point 8). | Vérifier dans Supabase > Authentication > Sign In / Providers > Email que « Email OTP expiration » vaut 3600 secondes ou moins (je ne peux pas lire ce réglage). |
| 12 | Fichiers envoyés | Le site n'accepte **aucun envoi de fichier** (aucun champ fichier, aucun stockage). | Aucune. | Rien tant que cette fonction n'existe pas. |
| 13 | Pages d'administration | Les 11 pages et 17 actions d'administration appellent `requireAdmin` : non connecté → connexion ; non administrateur → page 404 ; administrateur sans double authentification → code exigé. La base exige aussi rôle admin + session vérifiée par 2FA. **Testé** : connecté sans droit admin, `/admin` affiche « Cette page n'existe pas » ; déconnecté, redirection vers la connexion. | Aucune. | Rien. |
| 14 | Prix revérifiés sur le serveur | Le formulaire n'envoie que l'identifiant de l'offre ; le prix est relu en base au moment du paiement, puis transmis à Stripe. Le webhook refuse les paiements réels et relit l'abonnement chez Stripe. Les prix ne sont modifiables que par un administrateur avec 2FA. | Aucune. | Rien. |
| 15 | Mode debug en production | `next start` tourne en mode production ; la page d'erreur n'affiche aucun détail technique ; pas de source maps publiées. L'en-tête `X-Powered-By: Next.js` révélait la technologie. | **En-tête `X-Powered-By` supprimé** (testé). | Rien. |
| 16 | Paquets à risque | `npm audit` : 0 vulnérabilité, avant comme après. | **Mises à jour** : Next.js 16.4.6 → 16.5.3, React 19.3.0 → 19.3.1 (versions publiées depuis plus d'une semaine, lockfile complet). | Rien. |
| 17 | Paquets inutilisés | Les 21 paquets sont tous utilisés (application, tests, build). Un import inutile retiré. | Import inutile supprimé. | Rien. |
| 18 | Clés fuitées dans l'historique Git | Analyse des 115 commits (clés Stripe, Supabase `service_role`/`sb_secret`, JWT, AWS, GitHub, Google, clés privées, URL de base avec mot de passe, jetons du projet, fichiers `.env`). Seules trouvailles : des exemples fictifs dans les cours (`sk_test_51abcdefghijklmnop`, `motdepasse`) et des fichiers `.env.example` vides. **Aucune vraie clé n'a fuité.** | Aucune. | Rien. |
| 19 | Clés à remplacer | **Aucune clé n'est à remplacer.** Pour mémoire, si une clé fuitait un jour : voir le tableau ci-dessous. | — | — |
| 20 | En-têtes de sécurité | Déjà présents : X-Frame-Options DENY, X-Content-Type-Options, Referrer-Policy, Permissions-Policy, HSTS. Il manquait la Content-Security-Policy. | **CSP stricte avec nonce par requête** : seuls les scripts du site s'exécutent, pas d'intégration dans un cadre (`frame-ancestors 'none'`), formulaires vers le site et Stripe uniquement. **Testé** : aucune violation dans Chrome, scripts Next.js bien signés, connexion fonctionnelle. | Si vous ajoutez un service externe (mesure d'audience, vidéo, chat), la CSP devra l'autoriser : demandez-moi. |

## Où remplacer chaque clé en cas de fuite

| Clé | Où la régénérer | Où la mettre à jour |
|---|---|---|
| `STRIPE_SECRET_KEY` | Stripe > Développeurs > Clés API > « Renouveler la clé » | Render > smk-academy > Environment |
| `STRIPE_WEBHOOK_SECRET` | Stripe > Développeurs > Webhooks > votre endpoint > « Renouveler le secret » | Render > Environment |
| `PAYMENTS_WEBHOOK_TOKEN`, `CONTENT_IMPORT_TOKEN` | Nouvelle valeur aléatoire de 64 caractères | Render > Environment, **et** la valeur correspondante dans la base (je m'en charge sur demande) |
| `FT_CLIENT_SECRET` | francetravail.io > votre application | Render > Environment |
| `ADZUNA_APP_KEY` | developer.adzuna.com > votre application | Render > Environment |
| Clé publishable Supabase | Publique par conception ; protégée par la RLS | — |

## Tests exécutés le 29/12

- Vérifications : typecheck, lint, 59 tests unitaires (3 nouveaux : limiteur, XSS), build de production.
- Navigateur Chrome (largeur 375 px) sur un serveur de production local relié à une API Supabase simulée : limite au 6e essai, cookies de session, absence de violation CSP, garde d'administration.
- Base Supabase : RLS et politiques des 22 tables, droits par colonne, conseiller sécurité Supabase.

## Non testé

- Le comportement sur le site Render lui-même (le bac à sable n'y a pas accès) : après le déploiement, ouvrez la connexion et une leçon, puis vérifiez que tout s'affiche.
