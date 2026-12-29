import type { Metadata } from "next";

const SITE = "SMK Academy";

/** Image d'aperçu des partages (1200 × 630). */
export const OG_IMAGE = {
  url: "/og-image.png",
  width: 1200,
  height: 630,
  alt: "SMK Academy : formations en informatique, exercices corrigés et quiz notés sur 20",
};

/**
 * Métadonnées d'une page : titre (< 60 caractères avec « · SMK Academy »), description (< 155),
 * Open Graph et Twitter Card avec l'image d'aperçu 1200 × 630 (public/og-image.png).
 */
export function pageMetadata({
  title,
  description,
  path,
  index = true,
  absoluteTitle = false,
}: {
  title: string;
  description: string;
  path?: string;
  index?: boolean;
  absoluteTitle?: boolean;
}): Metadata {
  const fullTitle = absoluteTitle ? title : `${title} · ${SITE}`;
  return {
    title: absoluteTitle ? { absolute: title } : title,
    description,
    ...(path ? { alternates: { canonical: path } } : {}),
    openGraph: { type: "website", locale: "fr_FR", siteName: SITE, title: fullTitle, description, images: [OG_IMAGE], ...(path ? { url: path } : {}) },
    twitter: { card: "summary_large_image", title: fullTitle, description, images: [OG_IMAGE] },
    ...(index ? {} : { robots: { index: false, follow: false } }),
  };
}

/** Coupe un texte à `max` caractères sur une limite de mot, avec « … ». */
export function clip(text: string, max: number): string {
  const t = text.replace(/\s+/g, " ").trim();
  if (t.length <= max) return t;
  return `${t.slice(0, max - 1).replace(/\s+\S*$/, "")}…`;
}
