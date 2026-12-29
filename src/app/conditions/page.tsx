import type { Metadata } from "next";
import { pageMetadata } from "@/lib/seo";
import { Markdown } from "@/components/markdown";
import { legal, LEGAL_UPDATED } from "@/lib/legal";

export const metadata: Metadata = pageMetadata({ title: "Conditions générales et mentions légales", description: "Conditions d'utilisation et de vente de SMK Academy : compte, abonnement Premium, rétractation, responsabilité et mentions légales.", path: "/conditions" });

const contact = legal("contactEmail", "adresse e-mail de contact");

const TERMS = `
Dernière mise à jour : ${LEGAL_UPDATED}.

Les présentes conditions encadrent l'utilisation de la plateforme de formation en ligne SMK Academy (le « Service ») et la souscription de l'abonnement SMK Premium. En créant un compte, vous les acceptez.

## 1. Éditeur du Service

${legal("name", "nom de l'éditeur")}, ${legal("legalForm", "forme juridique")}, établie à ${legal("address", "adresse de l'établissement")}, immatriculée au registre du commerce et des sociétés sous le numéro ${legal("registration", "SIREN / RCS")}. TVA intracommunautaire : ${legal("vatNumber", "numéro de TVA ou « non applicable »")}.

Directeur ou directrice de la publication : ${legal("publicationDirector", "nom du responsable de la publication")}.

Contact : ${contact}.

Hébergement : Render Services, Inc., 525 Brannan Street, Suite 300, San Francisco, CA 94107, États-Unis (serveurs à Francfort, Allemagne). Base de données : Supabase Pte. Ltd., 65 Chulia Street #38-02/03, OCBC Centre, Singapour 049513 (serveurs à Londres, Royaume-Uni).

## 2. Le Service

SMK Academy propose des formations en ligne (leçons, exercices corrigés, quiz notés sur 20, examens finaux), un assistant de recherche dans les leçons et une rubrique d'offres d'emploi.

Deux formules existent :

- **SMK Free**, gratuite : accès aux formations gratuites et aux premiers modules des autres formations, consultation limitée des offres d'emploi par jour ;
- **SMK Premium**, payante : accès à toutes les formations, examens finaux et attestations, outils emploi (suivi des candidatures, compétences par métier) et consultation illimitée des offres.

Le détail et le prix en vigueur de chaque formule sont présentés sur la page [Tarifs](/tarifs).

Les **attestations** délivrées après la réussite d'un examen final sont des attestations internes de réussite. Elles ne constituent pas des diplômes ni des certifications reconnus par l'État.

## 3. Votre compte

- La création d'un compte est gratuite et réservée aux personnes âgées d'au moins ${legal("minimumAge", "âge minimum")}.
- Vous vous engagez à fournir des informations exactes et à les tenir à jour.
- Votre compte est personnel : vous ne devez pas partager vos identifiants. Vous êtes responsable de leur confidentialité ; prévenez-nous à ${contact} en cas d'utilisation non autorisée.
- Vous pouvez demander la suppression de votre compte à tout moment, selon les modalités de la [politique de confidentialité](/confidentialite).

## 4. Utilisation acceptable

Il est interdit notamment :

- de copier, extraire, revendre ou diffuser publiquement les contenus des formations, les questions et corrigés des quiz et examens ;
- de contourner les limites d'accès, les mesures de sécurité ou les limites d'usage du Service ;
- de publier ou transmettre des contenus illicites, ou d'usurper l'identité d'une autre personne ;
- d'utiliser des robots ou des programmes automatisés pour accéder au Service.

En cas de manquement, nous pouvons suspendre ou fermer le compte concerné, après vous en avoir informé(e) sauf urgence ou obligation légale.

## 5. Abonnement SMK Premium

**Commande.** L'abonnement se souscrit depuis la page Tarifs. Le prix affiché est indiqué toutes taxes comprises. Le paiement est réalisé par carte bancaire auprès de notre prestataire Stripe ; la commande est confirmée par e-mail.

**Durée et renouvellement.** L'abonnement est mensuel ou annuel selon la formule choisie. Il se renouvelle automatiquement à chaque échéance pour la même durée et au même prix, jusqu'à résiliation.

**Résiliation.** Vous pouvez résilier à tout moment depuis « Mon compte → Abonnement ». La résiliation prend effet à la fin de la période déjà payée : vous gardez l'accès Premium jusqu'à cette date, puis votre compte repasse automatiquement en SMK Free. Votre progression et vos notes sont conservées. La période en cours n'est pas remboursée, sauf exercice du droit de rétractation.

**Évolution des prix.** Un changement des prix affichés s'applique aux nouvelles souscriptions. Si nous devions modifier le prix d'un abonnement en cours, vous seriez prévenu(e) par e-mail au moins 30 jours avant l'échéance concernée et pourriez résilier avant qu'il ne s'applique.

**Codes promotionnels.** Un code promotionnel offre une période d'accès Premium selon les conditions indiquées lors de sa diffusion. Il est personnel, non cumulable sauf mention contraire, et ne peut pas être échangé contre de l'argent.

**Incident de paiement.** Si un renouvellement ne peut pas être payé, l'accès Premium est maintenu pendant la période de relance de notre prestataire, puis suspendu jusqu'à régularisation.

## 6. Droit de rétractation

Si vous êtes un consommateur, vous disposez d'un délai de **14 jours** à compter de la souscription de l'abonnement pour vous rétracter, sans avoir à donner de motif. Pour l'exercer, écrivez-nous à ${contact} en indiquant votre nom, l'adresse e-mail de votre compte et la date de souscription (vous pouvez utiliser le modèle ci-dessous). Nous vous rembourserons au plus tard 14 jours après réception de votre demande, par le même moyen de paiement.

> Modèle : « Je vous notifie par la présente ma rétractation du contrat portant sur l'abonnement SMK Premium souscrit le [date], au nom de [nom], adresse e-mail du compte [e-mail]. »

## 7. Disponibilité du Service

Nous faisons notre possible pour que le Service soit accessible en permanence, sans pouvoir le garantir : maintenance, mises à jour ou pannes de nos prestataires peuvent l'interrompre temporairement. Les contenus des formations peuvent évoluer pour être améliorés ou mis à jour.

## 8. Offres d'emploi

Les offres affichées proviennent de services tiers (services publics et plateformes d'offres) ou de liens vers des sites d'emploi. Nous ne sommes ni l'employeur ni un intermédiaire de recrutement : nous ne garantissons pas l'exactitude, la disponibilité des offres ni l'issue d'une candidature. Les sites tiers sont soumis à leurs propres conditions.

## 9. Propriété intellectuelle

Les contenus du Service (textes, exercices, quiz, examens, illustrations, logo, marque SMK Academy) sont protégés par le droit d'auteur et le droit des marques. Votre abonnement vous donne un droit d'utilisation personnel et non commercial, pour votre propre formation, pendant sa durée. Toute autre reproduction ou diffusion nécessite notre autorisation écrite.

## 10. Responsabilité

Les formations ont un objectif pédagogique. Les informations juridiques, fiscales, comptables ou réglementaires qu'elles contiennent sont générales, peuvent évoluer et ne remplacent pas le conseil d'un professionnel ni la consultation des sources officielles.

Notre responsabilité ne peut être engagée qu'en cas de faute de notre part, pour les dommages directs et prévisibles. Rien dans les présentes ne limite les droits que vous tenez de la loi en tant que consommateur, notamment la garantie légale de conformité des contenus et services numériques.

## 11. Données personnelles

Le traitement de vos données est décrit dans la [politique de confidentialité](/confidentialite).

## 12. Modification des conditions

Nous pouvons modifier ces conditions pour tenir compte de l'évolution du Service ou de la loi. Vous serez informé(e) des modifications importantes par e-mail ou sur le site au moins 30 jours avant leur entrée en vigueur ; si vous les refusez, vous pouvez résilier votre abonnement et supprimer votre compte.

## 13. Réclamations, médiation et droit applicable

Pour toute réclamation, contactez-nous à ${contact} : nous répondons dans les meilleurs délais.

Si votre réclamation n'a pas abouti, vous pouvez recourir gratuitement au médiateur de la consommation : ${legal("mediator", "nom et site web du médiateur de la consommation")}.

Les présentes conditions sont soumises au droit français. En cas de litige, et à défaut de solution amiable, les tribunaux français sont compétents ; si vous êtes consommateur, vous pouvez saisir le tribunal du lieu de votre domicile.
`;

export default function TermsPage() {
  return (
    <div className="legal mx-auto max-w-3xl px-5 pt-12">
      <h1 className="t-1 mb-6">Conditions générales d&apos;utilisation et de vente</h1>
      <Markdown source={TERMS} />
    </div>
  );
}
