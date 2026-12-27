import "server-only";
import { cookies } from "next/headers";

export const CONSENT_COOKIE = "smk-consent";
export type Consent = "accepte" | "refuse";

/**
 * Choix de l'utilisateur dans le bandeau cookies (null tant qu'il n'a pas répondu).
 * Règle CNIL : tout futur traceur non nécessaire (mesure d'audience, publicité…) ne doit être chargé
 * que si getConsent() === "accepte". Aujourd'hui, le site n'en charge aucun.
 */
export async function getConsent(): Promise<Consent | null> {
  const value = (await cookies()).get(CONSENT_COOKIE)?.value;
  return value === "accepte" || value === "refuse" ? value : null;
}
