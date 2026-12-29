/**
 * Limiteur de tentatives en mémoire (fenêtre fixe), en complément des limites de Supabase Auth :
 * vu de Supabase, toutes les connexions viennent de l'adresse IP du serveur Render.
 * shortcut: compteurs propres à une instance et remis à zéro au redémarrage ; passer à un stockage partagé (Redis, table Postgres) si le service tourne sur plusieurs instances.
 */
const buckets = new Map<string, { count: number; resetAt: number }>();

/** Enregistre une tentative ; renvoie false si la limite est déjà atteinte pour cette clé. */
export function hit(key: string, limit: number, windowMs: number, now = Date.now()): boolean {
  const b = buckets.get(key);
  if (!b || b.resetAt <= now) {
    if (buckets.size > 10_000) for (const [k, v] of buckets) if (v.resetAt <= now) buckets.delete(k);
    buckets.set(key, { count: 1, resetAt: now + windowMs });
    return true;
  }
  b.count += 1;
  return b.count <= limit;
}

/** Adresse IP du client : dernière valeur de X-Forwarded-For (celle ajoutée par le proxy de l'hébergeur, non falsifiable). */
export function clientIp(h: Headers): string {
  const xff = h.get("x-forwarded-for");
  return xff?.split(",").pop()?.trim() || h.get("x-real-ip") || "inconnue";
}

const MINUTE = 60_000;

/** Contrôles des formulaires d'authentification : par adresse email et par adresse IP. */
export function authAllowed(action: "connexion" | "inscription" | "reinitialisation", email: string, ip: string): boolean {
  const rules = {
    connexion: { email: 5, ip: 20, window: 15 * MINUTE },
    inscription: { email: 3, ip: 5, window: 60 * MINUTE },
    reinitialisation: { email: 3, ip: 10, window: 60 * MINUTE },
  }[action];
  const byEmail = hit(`${action}:email:${email}`, rules.email, rules.window);
  const byIp = hit(`${action}:ip:${ip}`, rules.ip, rules.window);
  return byEmail && byIp;
}
