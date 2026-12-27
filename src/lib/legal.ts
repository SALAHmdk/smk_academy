/**
 * Informations légales de l'éditeur, utilisées par /confidentialite et /conditions.
 * Les champs vides s'affichent « [à compléter : …] » sur le site : remplissez-les ici, à un seul endroit.
 */
const OWNER = {
  name: "SMKTECH",
  legalForm: "", // ex. « SAS au capital de 1 000 € » ou « entrepreneur individuel »
  address: "", // adresse du siège
  registration: "", // SIREN / RCS (ex. « RCS Paris 123 456 789 »)
  vatNumber: "", // n° de TVA intracommunautaire, ou « non applicable »
  publicationDirector: "", // nom de la personne responsable de la publication
  contactEmail: "", // adresse qui reçoit les demandes RGPD et de support
  mediator: "", // médiateur de la consommation : nom et site web
  minimumAge: "", // âge minimum pour créer un compte, ex. « 15 ans »
};

export const LEGAL_UPDATED = "27 décembre 2026";

/** Valeur à afficher, ou un marqueur visible tant que le champ n'est pas rempli. */
export function legal(field: keyof typeof OWNER, label: string): string {
  return OWNER[field] || `**[à compléter : ${label}]**`;
}
