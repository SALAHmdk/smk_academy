/**
 * Informations légales de l'éditeur, utilisées par /confidentialite et /conditions.
 * Les champs vides s'affichent « [à compléter : …] » sur le site : remplissez-les ici, à un seul endroit.
 */
const OWNER = {
  name: "SMKTECH",
  legalForm: "entreprise individuelle de Salah MOHAND KACI (EI)",
  address: "130 avenue de la Dhuys, 93170 Bagnolet",
  registration: "130 529 571 R.C.S. Bobigny", // Kbis du 19/11/2026
  vatNumber: "", // n° de TVA intracommunautaire, ou « non applicable »
  publicationDirector: "Salah MOHAND KACI",
  contactEmail: "", // adresse qui reçoit les demandes RGPD et de support
  mediator: "", // médiateur de la consommation : nom et site web
  minimumAge: "15 ans", // âge de la majorité numérique en France ; à ajuster si besoin
};

export const LEGAL_UPDATED = "29 décembre 2026";

/** Valeur à afficher, ou un marqueur visible tant que le champ n'est pas rempli. */
export function legal(field: keyof typeof OWNER, label: string): string {
  return OWNER[field] || `**[à compléter : ${label}]**`;
}
