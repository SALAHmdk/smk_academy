/**
 * Origine publique du site pour les redirections construites côté serveur.
 *
 * Derrière le proxy de Render, `request.nextUrl.origin` vaut l'adresse interne du conteneur
 * (http://localhost:10000) : un lien de confirmation d'email y renvoyait l'utilisateur.
 * Ordre de priorité :
 * 1. NEXT_PUBLIC_SITE_URL, si elle est définie et ne désigne pas une machine locale ;
 * 2. l'hôte transmis par le proxy (x-forwarded-host), seulement s'il s'agit d'un domaine Render ;
 * 3. l'origine de la requête (développement local).
 * Un en-tête Host arbitraire n'est jamais utilisé tel quel (redirection ouverte).
 */
const LOCAL = /^(localhost|127\.0\.0\.1|\[::1\])(:\d+)?$/i;

export function publicOrigin(headers: Headers, requestOrigin: string, configured = process.env.NEXT_PUBLIC_SITE_URL): string {
  if (configured) {
    try {
      const url = new URL(configured);
      if (!LOCAL.test(url.host)) return url.origin;
    } catch {
      // valeur invalide : on passe à la suite
    }
  }
  const forwardedHost = headers.get("x-forwarded-host")?.split(",")[0].trim();
  if (forwardedHost && /^[a-z0-9-]+\.onrender\.com$/i.test(forwardedHost)) {
    return `https://${forwardedHost}`;
  }
  return requestOrigin;
}
