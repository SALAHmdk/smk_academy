import type { Metadata } from "next";
import Link from "next/link";
import { CONTRACT_LABEL, coursesForJob, jobSearchLinks } from "@/lib/jobs";
import { createClient } from "@/lib/supabase/server";

export const metadata: Metadata = {
  title: "Offres d'emploi juniors",
  description:
    "Une recherche, tous les grands sites d'emploi français : stages, alternances, CDI, CDD et premiers emplois, avec les formations SMK Academy qui y préparent.",
};

type Props = { searchParams: Promise<{ q?: string; ville?: string; contrat?: string }> };

const PREMIUM_SOON = [
  "Alertes emploi personnalisées",
  "Analyse de compatibilité avec une offre précise",
  "Aide au CV et aux lettres de motivation",
  "Simulations d'entretien",
];

export default async function JobsPage({ searchParams }: Props) {
  const sp = await searchParams;
  const q = (sp.q ?? "").slice(0, 80);
  const ville = (sp.ville ?? "").slice(0, 60);
  const contrat = sp.contrat && sp.contrat in CONTRACT_LABEL ? sp.contrat : "";
  const searched = Boolean(q || ville || contrat);
  const sites = jobSearchLinks(q, ville, contrat);

  const supabase = await createClient();
  const { data: courses } = q
    ? await supabase.from("courses").select("slug, title, topic").eq("status", "published")
    : { data: [] };
  const related = q ? coursesForJob({ title: q, tags: [] }, courses ?? []) : [];

  return (
    <div className="mx-auto max-w-5xl px-5 pt-12">
      <header className="max-w-3xl">
        <p className="eyebrow">Emplois juniors</p>
        <h1 className="t-1 mt-2">Ne perdez plus des heures à chercher un emploi. Nous le faisons pour vous.</h1>
        <p className="mt-4 text-lg text-ink-2">
          Une seule recherche, et SMK Academy vous ouvre directement les résultats des principaux sites d&apos;emploi
          français : stages, alternances, CDI, CDD et premiers emplois. Vous consultez et postulez sur le site
          d&apos;origine, gratuitement.
        </p>
      </header>

      <form role="search" action="/emplois" className="mt-8 grid gap-3 sm:grid-cols-[1fr_1fr_auto_auto] sm:items-end">
        <label className="grid gap-1 text-sm">
          <span className="text-ink-2">Métier ou compétence</span>
          <input name="q" defaultValue={q} maxLength={80} className="input" placeholder="Développeur, data analyst…" />
        </label>
        <label className="grid gap-1 text-sm">
          <span className="text-ink-2">Ville ou région</span>
          <input name="ville" defaultValue={ville} maxLength={60} className="input" placeholder="Paris, Lyon, télétravail…" />
        </label>
        <label className="grid gap-1 text-sm">
          <span className="text-ink-2">Contrat</span>
          <select name="contrat" defaultValue={contrat} className="input">
            <option value="">Tous</option>
            {Object.entries(CONTRACT_LABEL)
              .filter(([v]) => v !== "autre")
              .map(([v, l]) => (
                <option key={v} value={v}>
                  {l}
                </option>
              ))}
          </select>
        </label>
        <button className="btn btn-primary">Rechercher</button>
      </form>

      <section aria-labelledby="sites" className="mt-10">
        <h2 id="sites" className="t-3">
          {searched ? "Vos résultats sur les sites d'emploi" : "Les sites d'emploi en France"}
        </h2>
        <ul className="mt-4 grid gap-3 sm:grid-cols-2 lg:grid-cols-3">
          {sites.map((s) => (
            <li key={s.name}>
              <a
                href={s.url}
                target="_blank"
                rel="noopener noreferrer nofollow"
                className="surface flex min-h-[88px] flex-col justify-center p-5 transition-colors hover:bg-surface-2"
              >
                <span className="font-semibold">
                  {s.name} <span aria-hidden="true">↗</span>
                  <span className="sr-only"> (nouvel onglet)</span>
                </span>
                <span className="mt-1 text-[14px] text-ink-2">{s.note}</span>
              </a>
            </li>
          ))}
        </ul>
        <p className="mt-3 text-[13px] text-ink-3">
          Liens vers les moteurs de recherche de chaque site, sans copie de leurs annonces. Certains sites demandent un
          compte pour postuler.
        </p>
      </section>

      {related.length > 0 && (
        <section aria-labelledby="preparer" className="surface mt-10 p-6">
          <h2 id="preparer" className="t-3">
            Pour vous préparer à ces postes
          </h2>
          <ul className="mt-3 flex flex-wrap gap-2">
            {related.map((c) => (
              <li key={c.slug}>
                <Link href={`/formations/${c.slug}`} className="btn btn-secondary">
                  {c.title}
                </Link>
              </li>
            ))}
          </ul>
        </section>
      )}

      <section aria-labelledby="emplois-premium" className="surface mt-10 p-6">
        <h2 id="emplois-premium" className="t-3">
          Avec SMK Premium
        </h2>
        <p className="mt-2 text-ink-2">
          Disponible : toutes les formations, l&apos;examen final avec attestation de réussite et le{" "}
          <Link href="/emplois/candidatures" className="text-blue">
            suivi de vos candidatures
          </Link>
          , ainsi que l&apos;
          <Link href="/emplois/competences" className="text-blue">
            analyse des compétences manquantes pour votre métier
          </Link>
          .
        </p>
        <p className="mt-4 text-sm font-medium text-ink-2">En préparation, pas encore disponible :</p>
        <ul className="mt-2 grid gap-1.5 text-ink-2 sm:grid-cols-2">
          {PREMIUM_SOON.map((f) => (
            <li key={f}>· {f}</li>
          ))}
        </ul>
      </section>
    </div>
  );
}
