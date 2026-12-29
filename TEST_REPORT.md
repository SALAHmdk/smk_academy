# Rapport de tests — jalons 1 et 2 (04/11/2026)

Légende : ✅ exécuté et réussi · 🟡 préparé, pas encore exécuté · ❌ non couvert

## Base de données (exécutés sur `smk-academy-dev`, transaction annulée)

`supabase/tests/security_and_grading.sql` — **24/24 réussis** :

| Vérification | Résultat |
|---|---|
| Profil créé automatiquement avec le rôle `student` | ✅ |
| Corrigés (`private.quiz_answer_keys`) inaccessibles à un étudiant | ✅ |
| Impossible de se donner le rôle `admin` | ✅ |
| Impossible de s'attribuer l'offre Premium | ✅ |
| Modification de son nom autorisée | ✅ |
| Insertion directe d'une note 20/20 refusée | ✅ |
| Options du quiz lisibles (36) | ✅ |
| Toutes bonnes réponses → 20/20, validé | ✅ |
| Moitié juste → 10/20, validé (seuil 10) | ✅ |
| Copie vide → 0/20, non validé | ✅ |
| Cocher toutes les options d'un QCM → 0/20 | ✅ |
| Réponses forgées (identifiants inventés ou d'une autre question) ignorées | ✅ |
| Format de réponses invalide rejeté | ✅ |
| Correction détaillée (10 questions + explications) | ✅ |
| Leçon terminée enregistrée, idempotente | ✅ |
| Inscription + dernière leçon mémorisées | ✅ |
| Historique des tentatives | ✅ |
| Un étudiant B ne voit ni les notes, ni la progression, ni le profil de A | ✅ ✅ ✅ |
| Visiteur : catalogue et plan visibles, leçons et quiz refusés | ✅ ✅ ✅ ✅ |

Intégrité du contenu : empreintes MD5 des **15 leçons** identiques entre le dépôt et la base ✅.
Contenu : 5 modules publiés × 3 leçons, 5 quiz × 10 questions, 50 corrigés en base ✅.
Notation des 5 quiz avec toutes les bonnes réponses : 20/20 pour chacun ✅.
Code pédagogique des modules 3 à 5 : les **75 blocs** (exemples + corrections) exécutés avec Python 3 sans erreur inattendue ✅ (saisies simulées ; les blocs qui illustrent volontairement une erreur la produisent bien).
Advisor sécurité Supabase : seules alertes = les 4 RPC volontairement ouvertes aux connectés + `rls_auto_enable` (déclencheur d'événement Supabase, non appelable via l'API).

## Application

| Vérification | Résultat |
|---|---|
| `tsc --noEmit` (TypeScript strict, client Supabase typé) | ✅ |
| ESLint | ✅ |
| Vitest — 14 tests (formatage, moyenne, ordre des leçons, validation Zod, anti-redirection ouverte, rendu Markdown, blocage du HTML brut) | ✅ |
| `next build` production (17 routes + proxy) | ✅ |
| Redirection vers /connexion : tableau de bord, leçons, résultats | ✅ |
| 404 personnalisée | ✅ |
| En-têtes de sécurité | ✅ |
| Captures Chrome headless 393 px et 1366 px, clair et sombre : accueil, catalogue, formation, inscription, connexion — **aucun débordement horizontal** | ✅ (API Supabase simulée localement avec le vrai contenu) |
| Pages connectées (tableau de bord, formation, leçon, quiz, résultat, compte) en 393 px et 1366 px, clair et sombre, avec une session simulée | ✅ aucun débordement ; barre d'onglets et barre de validation du quiz vérifiées |
| Flou « Liquid Glass » effectivement appliqué (style calculé `backdrop-filter`) | ✅ après correction de l'ordre des déclarations |

## Parcours étudiant complet en production (exécuté le 04/11/2026, 20:55)

Site : https://smk-academy.netlify.app (déploiement `fa4c477`), Supabase `smk-academy-dev`, navigateur Chrome réel.
Compte de test dédié : `e2e@smktech.test` (email confirmé créé directement en base, mot de passe non versionné).

| Scénario | Résultat |
|---|---|
| Accès au tableau de bord sans session → redirection vers /connexion | ✅ |
| Connexion (mot de passe) → tableau de bord vide, profil créé automatiquement | ✅ |
| Page formation : 5 modules ouverts sur 5, durée 11 h | ✅ |
| « Commencer la formation » → inscription + ouverture de la leçon 1 | ✅ |
| Lecture de la leçon, correction d'exercice repliable | ✅ |
| « Terminer et continuer » → leçon 1 cochée, leçon 2 ouverte | ✅ |
| Quiz module 1 : aucun corrigé présent dans le HTML avant soumission | ✅ |
| 9 bonnes réponses sur 10 → **18/20**, « Module validé » | ✅ |
| Correction détaillée : Q9 à 0/2 avec explication, les 9 autres à 2/2 | ✅ |
| Fraude via l'API avec la session de l'étudiant : insérer un 20/20, modifier ou supprimer sa note, devenir admin, passer Premium | ✅ toutes refusées (403) |
| Lecture des corrigés via l'API | ✅ table inexistante côté API (404) |
| Un étudiant ne voit que ses propres tentatives | ✅ |
| Thème sombre puis automatique depuis « Mon compte » | ✅ |
| Déconnexion → espace privé de nouveau inaccessible | ✅ |
| Reconnexion → moyenne 18/20, 1 leçon terminée, 1/15, « Prochaine étape : Variables et types de base », historique daté (heure de Paris) | ✅ |

## Catalogue et administration (04/11/2026, soir)

| Test | Type | Résultat |
|---|---|---|
| `supabase/tests/security_and_grading.sql` après migrations catalogue | exécuté (SQL, transaction annulée) | ✅ 24/24 |
| `supabase/tests/admin_security.sql` : étudiant refusé, admin en aal1 refusé, admin aal2 autorisé, formation/module vides non publiables, question sans corrigé bloquée, validation des corrigés, journal d'audit, brouillons invisibles des étudiants et visiteurs | exécuté (SQL, transaction annulée) | ✅ 18/18 |
| Typecheck, lint, 16 tests unitaires (dont filtres du catalogue), build | exécuté | ✅ |
| Écrans `/admin`, fiche formation, nouvelle formation, éditeur de quiz (desktop, API simulée) | exécuté (captures locales) | ✅ aucun débordement |
| Enrôlement TOTP réel avec Google/Microsoft Authenticator puis accès `/admin` en production | préparé | 🟡 à faire par le propriétaire (rôle admin à attribuer) |

## Offres, codes promo, accès offerts, paiements (04/11/2026, 22 h)

| Test | Type | Résultat |
|---|---|---|
| `supabase/tests/premium_security.sql` : prix en lecture seule hors admin aal2, auto-attribution Premium / faux abonnement / création de code refusés, leçons Premium invisibles en Free, codes personnels réservés, usage unique, cumul des mois, blocage après 10 échecs, accès illimité puis révocation, webhook : faux jeton refusé, idempotence, paiement réel refusé, paiements d'autrui invisibles | exécuté (SQL, transaction annulée) | ✅ 34/34 |
| Non-régression `security_and_grading.sql` après contrôle Premium | exécuté | ✅ 24/24 |
| Bug détecté par les tests : journal d'audit des offres (identifiant texte) → migration `20261104221000_fix_plans_audit.sql` | exécuté | ✅ corrigé |
| Vérification de signature Stripe (valide, contenu modifié, autre clé, rejeu > 5 min, en-tête absent, rotation), refus des clés `sk_live_`, encodage Stripe, formats de prix | exécuté (Vitest) | ✅ 27/27 au total |
| Écrans Tarifs, Abonnement, admin Offres / Codes promo / Accès / Paiements (mobile, desktop, sombre, API simulée) | exécuté (captures) | ✅ aucun débordement |
| Paiement Stripe Checkout réel en mode test (carte 4242…), webhook reçu, Premium activé, résiliation via le portail | préparé | 🟡 après configuration des clés de test |

## Formation « SQL pour débutants » (05/11/2026)

| Test | Type | Résultat |
|---|---|---|
| `scripts/check_sql_course.py` : exécution des 110 blocs SQL des leçons et corrections sur la base d'exemple (SQLite) | exécuté | ✅ 103 exécutés, 7 échecs attendus (exemples d'erreurs, syntaxes propres à un SGBD), 0 inattendu |
| Résultats affichés dans les leçons recalculés par exécution réelle des requêtes | exécuté | ✅ |
| Contenu en base identique à la source : empreintes MD5 des leçons, résumés, questions, options, explications et positions des bonnes réponses, 5 modules | exécuté | ✅ 30/30 |
| Notation des 5 quiz : bonnes réponses → 20/20, copie vide → 0/20 ; 15 leçons lisibles après inscription | exécuté (SQL, transaction annulée) | ✅ |
| Parcours complet dans le navigateur sur le site Netlify | préparé | 🟡 |

## Formations Anglais professionnel, JavaScript, HTML/CSS et import automatique (05/11/2026)

| Test | Type | Résultat |
|---|---|---|
| `check_js_course.mjs` : 81 exemples JavaScript exécutés avec Node, sortie identique à la leçon ; 26 blocs DOM/réseau vérifiés en syntaxe | exécuté | ✅ (2 erreurs réelles trouvées puis corrigées : identifiants `Date.now()` en double, format d'affichage) |
| `check_web_course.mjs` : 79 blocs HTML (imbrication) et CSS (Lightning CSS + accolades) ; détection d'erreurs vérifiée sur un exemple cassé | exécuté | ✅ |
| Anglais professionnel : relecture des exemples et des corrigés | relu | ✅ |
| RPC `content_import_if_changed` : faux jeton refusé, import sans session (rôle anon) avec publication et corrigés, second import ignoré (« inchangée ») | exécuté (SQL, transaction annulée) | ✅ |
| Import réel au build Netlify | préparé | 🟡 en attente de la variable `CONTENT_IMPORT_TOKEN` |

## Restant à tester

| Scénario | État |
|---|---|
| Inscription par le formulaire + clic sur l'email de confirmation | 🟡 à faire avec une vraie boîte mail (liens désormais construits depuis l'origine du site) |
| Mot de passe oublié (email) | 🟡 idem |
| Affichage téléphone en production | 🟡 vérifié en local (Chrome 393 px) ✅ ; fenêtre du navigateur réel non redimensionnable pendant le test |
| Administration, Premium, paiements | ❌ jalons suivants |

## 24/12/2026 — Résiliation Stripe, emplois, dépendances

**Exécutés**
- Cause confirmée sur l'abonnement de test Stripe : facturation `flexible`, `cancel_at` = 24/01/2027, `cancel_at_period_end` = false.
- `supabase/tests/subscription_sync.sql` (transaction annulée) : 9/9 — résiliation programmée détectée, Premium conservé jusqu'à la fin, doublon ignoré, événement en retard ignoré, réactivation, renouvellement, `past_due` garde l'accès, fin effective → Free, faux jeton refusé.
- Ligne réelle corrigée d'après Stripe : résiliation programmée, Premium actif jusqu'au 24/01/2027.
- `private.jobs_refresh()` : 99 offres juniors importées (78 stages), dates Arbeitnow correctement lues.
- `npm audit` : 0 vulnérabilité (avant : 2 critiques, 8 modérées ; outils de développement uniquement).
- Second lancement de `import_content.mjs` ignoré (marqueur de build).
- typecheck, lint (1 avertissement ancien), 44 tests, build : OK. Advisor sécurité : avertissements attendus inchangés.

**Préparés, non exécutés**
- Parcours complet sur Render après redéploiement (résilier → réactiver depuis le portail) : à refaire une fois le nouveau jeton webhook saisi dans Render.
- `premium_security.sql` non relancé (la RPC garde les mêmes réponses ; couverte par subscription_sync.sql).

## 24/12/2026 (après-midi) — Freemium renforcé et quota Emplois

**Exécutés**
- Migration `freemium_jobs_quota` appliquée (accord du propriétaire).
- `supabase/tests/jobs_quota.sql` (rollback) : 14/14 PASS — visiteur sans URL ni lecture directe, connexion demandée ;
  compte gratuit limité (quota de test 3) avec réouverture sans coût, 4e offre refusée sans détails, consultations et
  quota non modifiables ; 1 module de découverte PostgreSQL ; LLM gratuit en entier ; Premium actif et Premium résilié
  (fin dans 3 jours) illimités avec 5 modules ; source non soumise au quota entièrement gratuite.
- typecheck, lint, 45 tests, build : OK. Advisor : seules les nouvelles fonctions SECURITY DEFINER attendues.

**Non exécutés**
- Parcours sur le site Render (/formations filtres, /emplois, /emplois/[id], /admin/emplois) : site injoignable depuis
  le bac à sable et Chrome non connecté. À vérifier manuellement.

## 24/12/2026 — Examen final et attestation (SMK Premium)

**Exécutés** : migration `final_exam_certificates` appliquée (accord du propriétaire) ; `supabase/tests/final_exam.sql`
13/13 PASS (refus hors Premium et visiteur, 20 questions sans corrigés, isolation entre comptes, 20/20 avec code,
double soumission refusée, copie blanche 0/20 sans attestation, 4e tentative en 24 h refusée, code vérifiable, faux code
rejeté) ; typecheck, lint, 45 tests, build OK.
**Non exécutés** : parcours sur le site Render (pages /formations/[slug]/examen, /examens/[id], /attestation/[code]).

## 24/12/2026 (soir) — Emplois : liens directs et suivi des candidatures

**Exécutés** : migration `job_applications` appliquée (accord du propriétaire) ; test en base (rollback) 7/7 PASS —
import Arbeitnow arrêté, enregistrement réservé à Premium, ajout puis changement de statut, lien `javascript:` refusé,
candidature invisible et non supprimable par un autre compte, suppression par le titulaire ; 2 tests unitaires des liens
de recherche ; typecheck, lint, 47 tests, build OK.
**Non exécutés** : ouverture réelle des 9 liens de recherche sur chaque site et parcours /emplois/candidatures sur Render.

## 24/12/2026 (soir) — Compétences manquantes par métier (SMK Premium)

**Exécutés** : 4 tests unitaires (`src/lib/careers.test.ts` : à acquérir, en cours, acquise par quiz ou examen, métiers
sans doublon) ; typecheck, lint, 51 tests, build OK. Aucune migration : lecture des données existantes sous RLS.
**Non exécutés** : parcours /emplois/competences sur Render avec un compte Premium ayant une progression.

## 24/12/2026 (soir) — Offres affichées directement et 15 sites

**Exécutés** : 4 tests de normalisation et de fusion des flux (France Travail, Adzuna, Remotive, Jobicy : contrats,
liens https uniquement, doublons, tri) ; format réel de l'API Jobicy vérifié ; typecheck, lint, 55 tests, build OK.
**Non exécutés** : appels réels depuis Render (le bac à sable n'a pas accès à ces API) ; France Travail et Adzuna
inactifs tant que leurs clés ne sont pas dans Render ; format Remotive non vérifié (robots.txt bloque la lecture).

## 24-25/12/2026 — Tarifs et rédaction des 22 nouvelles formations

**Exécutés** : tarifs Premium en mode test (2,99 €/mois, 14,99 €/an, annuel « Recommandé ») ; pour chacune des
22 formations des nouveaux domaines (ia-au-travail, bureautique, automatisation-no-code, prompt-engineering,
marketing-digital, reseaux-sociaux, seo, e-commerce, entrepreneuriat, freelancing, vente-negociation, comptabilite,
commerce-international, management, ressources-humaines, prise-de-parole, gestion-projet-agile, logistique,
design-graphique, video-courte, accueil-tourisme, fle-debutant) : `scripts/validate_course.py` OK (5 modules ×
3 leçons de 2 500 à 16 000 caractères, sections « À retenir » et « Exercices », 10 questions par module dont au
moins une à choix multiples, explications ≥ 30 caractères, aucun marqueur de brouillon), 55 tests Vitest OK ;
import automatique confirmé en base pour les 22 formations (status published, 5 modules, 15 leçons
chacune) ; plus aucune formation « Bientôt disponible » (77 formations publiées).
**Non exécutés** : relecture humaine des contenus (droit, fiscalité, santé : les leçons renvoient vers les sites
officiels car les taux et seuils évoluent) ; parcours complet sur le site Render pour ces formations (le bac à
sable ne joint pas onrender.com).

## 27/12/2026 — Pages légales, cookies, HTTPS, secrets

**Exécutés** : `/confidentialite` et `/conditions` servies en 200 (build de production local), liens dans le pied de
page et le formulaire d'inscription ; bandeau cookies affiché sans choix, masqué avec `smk-consent=refuse` ou
`accepte`, choix affiché sur `/confidentialite` ; captures mobile et ordinateur (boutons Refuser/Accepter identiques,
bandeau au-dessus de la barre d'onglets) ; en-tête `Strict-Transport-Security` présent ; recherche de secrets dans
`.next/static`, les fichiers suivis et l'historique Git : aucun (seul un exemple factice de cours) ; typecheck, lint,
55 tests, build OK.
**Non exécutés** : clic réel sur les boutons du bandeau dans un navigateur (action serveur vérifiée par le code) ;
redirection http → https sur Render (assurée par Render, non testable depuis le bac à sable).

## 29/12/2026 — Mentions légales complétées depuis le Kbis

Exécuté : `src/lib/legal.ts` rempli (EI, 130 529 571 R.C.S. Bobigny, adresse de l'établissement, directeur de la publication, âge minimum 15 ans) ; adresses des hébergeurs vérifiées sur leurs sites (Render : 525 Brannan St, Suite 300, San Francisco ; Supabase Pte. Ltd., Singapour) ; typecheck, lint, 55 tests, build OK ; rendu local de /conditions et /confidentialite contrôlé. Date de naissance, lieu de naissance et nationalité volontairement non publiés.
Restent à fournir par le propriétaire : e-mail de contact, numéro de TVA (ou franchise en base), médiateur de la consommation.

## 29/12/2026 — Sécurité, SEO, accessibilité, mobile

Exécuté (serveur de production local + API Supabase simulée, Chrome 375 px) :
- sécurité : voir SECURITE.md (limite au 6e essai, cookies HttpOnly/Secure/SameSite, CSP sans violation, garde admin) ;
- bandeau cookies : « Tout refuser », « Tout accepter » et « Personnaliser » enregistrent le choix et masquent le bandeau sur mobile, ordinateur et sans JavaScript ; « Tout refuser » vérifié aussi sur le site Render ;
- 17 pages : titre unique < 60 caractères, description < 155, og:image 1200 × 630, aucun défilement horizontal, aucune image sans alt ;
- 32 liens internes : aucun en erreur ; sitemap (pages publiques + formations publiées) et robots.txt servis ;
- validation : messages sous chaque champ (inscription, connexion, mot de passe oublié, nouveau mot de passe), champ piège.
Préparé, non vérifié : liens externes (sites d'emploi, inaccessibles depuis le bac à sable), animations au défilement sur Safari, mesures PageSpeed.
