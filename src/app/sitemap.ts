import { createClient } from "@supabase/supabase-js";
import type { MetadataRoute } from "next";
import { env } from "@/lib/env";

export const revalidate = 3600; // nouvelles formations publiées visibles dans l'heure

/** Pages publiques et formations publiées (les leçons, réservées aux inscrits, n'y figurent pas). */
export default async function sitemap(): Promise<MetadataRoute.Sitemap> {
  const site = env.siteUrl;
  const pages: MetadataRoute.Sitemap = [
    { url: `${site}/`, changeFrequency: "weekly", priority: 1 },
    { url: `${site}/formations`, changeFrequency: "weekly", priority: 0.9 },
    { url: `${site}/tarifs`, changeFrequency: "monthly", priority: 0.8 },
    { url: `${site}/emplois`, changeFrequency: "daily", priority: 0.7 },
    { url: `${site}/inscription`, changeFrequency: "yearly", priority: 0.5 },
    { url: `${site}/conditions`, changeFrequency: "yearly", priority: 0.2 },
    { url: `${site}/confidentialite`, changeFrequency: "yearly", priority: 0.2 },
  ];
  try {
    const db = createClient(env.supabaseUrl, env.supabaseKey, { auth: { persistSession: false } });
    const { data } = await db.from("courses").select("slug, updated_at").eq("status", "published").order("slug");
    for (const c of data ?? [])
      pages.push({ url: `${site}/formations/${c.slug}`, lastModified: c.updated_at, changeFrequency: "monthly", priority: 0.8 });
  } catch {
    // base injoignable au moment du build : le sitemap sera régénéré dans l'heure
  }
  return pages;
}
