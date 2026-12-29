import type { NextConfig } from "next";

const securityHeaders = [
  { key: "X-Content-Type-Options", value: "nosniff" },
  { key: "X-Frame-Options", value: "DENY" },
  { key: "Referrer-Policy", value: "strict-origin-when-cross-origin" },
  { key: "Permissions-Policy", value: "camera=(), microphone=(), geolocation=()" },
  // HTTPS obligatoire : le navigateur refuse ensuite toute connexion en http pendant 2 ans (ignoré sur http://localhost).
  { key: "Strict-Transport-Security", value: "max-age=63072000; includeSubDomains" },
];

const nextConfig: NextConfig = {
  // Rendu dynamique classique : les pages dépendent de la session (cookies).
  cacheComponents: false,
  poweredByHeader: false,
  // CSS intégrée à la page : supprime la requête qui bloquait le premier affichage (PageSpeed mobile).
  experimental: { inlineCss: true },
  async headers() {
    return [{ source: "/:path*", headers: securityHeaders }];
  },
};

export default nextConfig;
