import type { Metadata } from "next";
import { Markdown } from "@/components/markdown";
import { ConsentControls } from "@/components/cookie-banner";
import { legal, LEGAL_UPDATED } from "@/lib/legal";

export const metadata: Metadata = {
  title: "Politique de confidentialité",
  description: "Les données collectées par SMK Academy, pourquoi, combien de temps, et comment exercer vos droits.",
};

const contact = legal("contactEmail", "adresse e-mail de contact");

// Inventaire fidèle au code et à la base au 27/12/2026 : à mettre à jour si un formulaire, un cookie ou un outil est ajouté.
const POLICY = `
Dernière mise à jour : ${LEGAL_UPDATED}.

SMK Academy est éditée par ${legal("name", "nom de l'éditeur")} (${legal("legalForm", "forme juridique")}), ${legal("address", "adresse du siège")}, responsable du traitement de vos données. Pour toute question ou demande : ${contact}.

## En bref

- Nous ne collectons que ce qui sert à faire fonctionner votre compte, vos formations et votre abonnement.
- **Aucun outil de mesure d'audience, aucune publicité, aucun traceur de réseau social** n'est utilisé sur le site.
- Nous ne vendons ni ne louons vos données.
- Vos données de carte bancaire sont saisies chez notre prestataire de paiement (Stripe) : elles ne transitent jamais par nos serveurs.

## Les données que nous collectons

| Données (et où elles sont saisies) | Pourquoi | Base légale |
|---|---|---|
| Nom complet, adresse e-mail, mot de passe (stocké chiffré, jamais lisible) — *Formulaire d'inscription, page « Mon compte »* | Créer et sécuriser votre compte, vous écrire au sujet de votre compte | Exécution du contrat (conditions générales) |
| Double authentification (facteur associé à votre application) — *Page « Sécurité » du compte, si vous l'activez* | Protéger votre compte | Exécution du contrat |
| Formations suivies, leçons terminées, dernière activité, réponses et notes aux quiz et examens — *Votre utilisation des formations* | Afficher votre progression, corriger les quiz, délivrer les attestations | Exécution du contrat |
| Attestations de réussite (nom, formation, date, note, code) — *Réussite d'un examen final* | Délivrer l'attestation et permettre à un tiers de la vérifier avec son code | Exécution du contrat |
| Offres d'emploi consultées (identifiant de l'offre et jour) — *Page « Emplois »* | Appliquer la limite quotidienne de consultation de l'offre gratuite | Exécution du contrat |
| Candidatures que vous suivez (intitulé, entreprise, lien, statut, notes) — *Outil « Mes candidatures » (Premium)* | Vous permettre de suivre vos démarches | Exécution du contrat |
| Abonnement et paiements (identifiants client et abonnement chez Stripe, formule, montant, statut, échéance) — *Paiement par Stripe* | Gérer votre abonnement Premium et la facturation | Exécution du contrat, obligations comptables |
| Codes promotionnels utilisés et tentatives de saisie — *Page « Abonnement »* | Appliquer les codes et empêcher les abus | Exécution du contrat, intérêt légitime (prévention de la fraude) |
| Questions posées à l'assistant de recherche — *Assistant du site* | Chercher la réponse dans les leçons : **les questions ne sont pas enregistrées** | — |
| Données techniques de connexion (adresse IP, date, page demandée, navigateur) — *Journaux de nos hébergeurs* | Sécurité, diagnostic des pannes | Intérêt légitime (sécurité du service) |

Les champs obligatoires sont signalés dans les formulaires : sans eux, nous ne pouvons pas créer votre compte.

## Cookies et traceurs

Le site dépose uniquement des cookies **nécessaires** à son fonctionnement ou au choix que vous avez fait. Ils sont exemptés de consentement selon les règles de la CNIL.

| Cookie | Rôle | Durée |
|---|---|---|
| \`sb-…-auth-token\` | Vous garder connecté(e) de façon sécurisée | Durée de la session de connexion, renouvelée tant que vous utilisez le site |
| \`smk-theme\` | Mémoriser le thème clair ou sombre, si vous en choisissez un | 1 an |
| \`smk-consent\` | Mémoriser votre choix dans le bandeau cookies | 6 mois |

Nous n'utilisons aucun cookie de mesure d'audience, de publicité ou de réseau social. Si nous en ajoutions un jour, il ne serait déposé qu'avec votre accord, recueilli par le bandeau, et cette page serait mise à jour.

Lorsque vous payez, vous êtes redirigé(e) vers la page de paiement de Stripe, qui dépose ses propres cookies, nécessaires au paiement et à la lutte contre la fraude, selon sa politique de confidentialité.

Les liens vers des sites d'offres d'emploi ou d'autres sites ouvrent des services tiers, soumis à leur propre politique.

## Combien de temps nous conservons vos données

| Données | Durée |
|---|---|
| Compte, progression, notes, candidatures suivies | Tant que votre compte existe ; supprimées dans un délai d'un mois après votre demande de suppression |
| Comptes inactifs | Pas de suppression automatique à ce jour. **[à compléter : durée après laquelle un compte inactif est supprimé, par exemple 3 ans sans connexion, après un e-mail de prévenance]** |
| Attestations de réussite | Tant que votre compte existe, pour permettre leur vérification |
| Offres consultées (limite quotidienne) | Utilisées pour le jour en cours, conservées tant que le compte existe. **[à compléter : durée de conservation, par exemple 30 jours]** |
| Paiements et factures | 10 ans, durée imposée par les obligations comptables (article L123-22 du Code de commerce) |
| Données techniques de connexion | Selon la durée de conservation des journaux de nos hébergeurs (quelques jours à quelques semaines) |
| Cookies | Voir le tableau des cookies ci-dessus |

## Qui reçoit vos données

Vos données sont accessibles uniquement à l'équipe de SMK Academy habilitée et à nos prestataires techniques, qui les traitent pour notre compte :

| Prestataire | Rôle | Localisation des données |
|---|---|---|
| Supabase | Base de données, comptes et e-mails de connexion | Londres (Royaume-Uni) |
| Render | Hébergement du site | Francfort (Allemagne) |
| Stripe | Paiement et gestion des abonnements | Union européenne et États-Unis |

Certains de ces prestataires sont établis hors de l'Union européenne. Les transferts sont encadrés par les garanties prévues par le RGPD (décision d'adéquation de la Commission européenne ou clauses contractuelles types). **[à vérifier : garanties de transfert indiquées dans les contrats de traitement de chaque prestataire]**

Les offres d'emploi affichées sont récupérées par nos serveurs auprès de services publics d'offres : aucune donnée vous concernant ne leur est transmise.

## Vos droits

Vous pouvez à tout moment :

- **accéder** à vos données et en obtenir une copie ;
- les **rectifier** (votre nom est modifiable directement dans « Mon compte ») ;
- demander leur **suppression**, ainsi que celle de votre compte ;
- vous **opposer** à un traitement ou en demander la **limitation** ;
- recevoir les données que vous nous avez fournies dans un format réutilisable (**portabilité**) ;
- définir des directives sur le sort de vos données après votre décès.

**Pour supprimer vos données ou exercer un autre droit**, écrivez-nous à ${contact} depuis l'adresse e-mail de votre compte, en précisant votre demande. Nous répondons dans un délai d'un mois. Si vous avez un abonnement Premium, pensez à le résilier depuis « Mon compte → Abonnement » avant la suppression.

Si vous estimez, après nous avoir contactés, que vos droits ne sont pas respectés, vous pouvez adresser une réclamation à la CNIL : [www.cnil.fr](https://www.cnil.fr).

## Sécurité

Le site est servi uniquement en HTTPS. Les mots de passe sont stockés chiffrés, l'accès aux données est limité par des règles d'autorisation au niveau de la base, et vous pouvez activer la double authentification.

## Modification de cette politique

Nous mettrons cette page à jour si nos pratiques changent, en indiquant la date de dernière mise à jour. En cas de changement important, nous vous préviendrons par e-mail ou sur le site.
`;

export default function PrivacyPage() {
  return (
    <div className="legal mx-auto max-w-3xl px-5 pt-12">
      <h1 className="t-1 mb-6">Politique de confidentialité</h1>
      <Markdown source={POLICY} />
      <section id="cookies" className="mt-10 rounded-2xl border border-line p-5">
        <h2 className="t-3">Vos choix en matière de cookies</h2>
        <p className="mt-2 text-ink-2">Vous pouvez modifier votre choix à tout moment.</p>
        <ConsentControls />
      </section>
    </div>
  );
}
