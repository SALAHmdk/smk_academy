import type { MetadataRoute } from "next";
import { env } from "@/lib/env";

/** Espaces personnels, administration et liens techniques exclus ; catalogue, tarifs, emplois et pages légales ouverts. */
export default function robots(): MetadataRoute.Robots {
  return {
    rules: {
      userAgent: "*",
      allow: "/",
      disallow: ["/admin", "/tableau-de-bord", "/compte", "/resultats/", "/examens/", "/auth/", "/api/", "/connexion/verification", "/emplois/candidatures", "/attestation/"],
    },
    sitemap: `${env.siteUrl}/sitemap.xml`,
  };
}
