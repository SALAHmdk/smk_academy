import type { Metadata } from "next";
import { pageMetadata } from "@/lib/seo";
import Link from "next/link";
import { formatDate } from "@/lib/format";
import { fetchJobs } from "@/lib/job-feeds";
import { CONTRACT_LABEL, coursesForJob, jobSearchLinks } from "@/lib/jobs";
import { createClient } from "@/lib/supabase/server";

export const metadata: Metadata = pageMetadata({ title: "Offres d'emploi juniors en informatique", description: "Offres d'emploi et de stage pour débutants en développement, data et réseaux, mises à jour chaque jour depuis des sources publiques.", path: "/emplois" });

type Props = { searchParams: Promise<{ q?: string; ville?: string; contrat?: string }> };

const SOURCE_HOME: Record<string, string> = {
  "France Travail": "https://candidat.francetravail.fr",
  Adzuna: "https://www.adzuna.fr",
  Remotive: "https://remotive.com",
  Jobicy: "https://jobicy.com",
};

const TOOLS = [
  { href: "/emplois/candidatures", title: "Suivi des candidatures", text: "Notez vos candidatures et suivez chaque étape." },
  { href: "/emplois/competences", title: "Compétences manquantes", text: "Comparez votre progression aux compétences d'un métier." },
];
const SOON = ["Alertes emploi", "Aide au CV et aux lettres", "Simulations d'entretien", "Compatibilité avec une offre"];

export default async function JobsPage({ searchParams }: Props) {
  const sp = await searchParams;
  const q = (sp.q ?? "").slice(0, 80);
  const ville = (sp.ville ?? "").slice(0, 60);
  const contrat = sp.contrat && sp.contrat in CONTRACT_LABEL ? sp.contrat : "";
  const sites = jobSearchLinks(q, ville, contrat);

  const supabase = await createClient();
  const [{ jobs, sources }, { data: courses }] = await Promise.all([
    fetchJobs(q, ville, contrat),
    supabase.from("courses").select("slug, title, topic").eq("status", "published"),
  ]);
  const related = q ? coursesForJob({ title: q, tags: [] }, courses ?? []) : [];

  return (
    <div className="mx-auto max-w-5xl px-5 pt-12">
      <header className="max-w-3xl">
        <p className="eyebrow">Emplois juniors</p>
        <h1 className="t-1 mt-2">Ne perdez plus des heures à chercher un emploi. Nous le faisons pour vous.</h1>
        <p className="mt-4 text-lg text-ink-2">
          Des offres actualisées en continu, affichées ici, et une recherche lancée en un clic sur les principaux sites
          d&apos;emploi français. Stages, alternances, CDI, CDD et premiers emplois.
        </p>
      </header>

      <form role="search" action="/emplois" className="surface mt-8 grid gap-3 p-4 sm:grid-cols-[1fr_1fr_auto_auto] sm:items-end">
        <label className="grid gap-1 text-sm">
          <span className="text-ink-2">Métier ou compétence</span>
          <input name="q" defaultValue={q} maxLength={80} className="input" placeholder="Développeur, data, marketing…" />
        </label>
        <label className="grid gap-1 text-sm">
          <span className="text-ink-2">Ville ou région</span>
          <input name="ville" defaultValue={ville} maxLength={60} className="input" placeholder="Paris, Lyon…" />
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

      <section aria-labelledby="offres" className="mt-10">
        <div className="flex flex-wrap items-baseline justify-between gap-2">
          <h2 id="offres" className="t-2">
            {jobs.length > 0 ? `${jobs.length} offres ${q ? `pour « ${q} »` : "du moment"}` : "Offres du moment"}
          </h2>
          {sources.length > 0 && (
            <p className="text-[13px] text-ink-3">
              Sources :{" "}
              {sources.map((s, i) => (
                <span key={s}>
                  {i > 0 && ", "}
                  <a href={SOURCE_HOME[s]} target="_blank" rel="noopener noreferrer" className="underline">
                    {s}
                  </a>
                </span>
              ))}
            </p>
          )}
        </div>

        {jobs.length === 0 ? (
          <p className="surface mt-4 p-6 text-ink-2">
            Aucune offre affichable pour cette recherche pour le moment. Essayez un autre mot-clé, ou lancez la recherche
            sur les sites ci-dessous.
          </p>
        ) : (
          <ul className="mt-4 grid gap-3 md:grid-cols-2">
            {jobs.map((j) => (
              <li key={j.id} className="surface flex flex-col p-5">
                <p className="flex flex-wrap gap-1.5 text-[12px]">
                  <span className="rounded-full bg-blue-soft px-2.5 py-0.5 font-semibold text-blue">
                    {CONTRACT_LABEL[j.contract] ?? "Emploi"}
                  </span>
                  <span className="rounded-full bg-surface-2 px-2.5 py-0.5 text-ink-2">via {j.source}</span>
                </p>
                <h3 className="mt-3 text-[17px] font-semibold leading-snug">{j.title}</h3>
                <p className="mt-1 text-[15px] text-ink-2">
                  {j.company || "Entreprise non précisée"}
                  {j.location && ` · ${j.location}`}
                </p>
                {j.salary && <p className="mt-1 text-[14px] text-ink-2">{j.salary}</p>}
                <div className="mt-auto flex items-center justify-between gap-3 pt-4">
                  <span className="text-[13px] text-ink-3">{j.published ? `Publiée le ${formatDate(j.published)}` : ""}</span>
                  <a href={j.url} target="_blank" rel="noopener noreferrer nofollow" className="btn btn-primary">
                    Postuler
                    <span className="sr-only"> : {j.title}, sur {j.source} (nouvel onglet)</span>
                  </a>
                </div>
              </li>
            ))}
          </ul>
        )}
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

      <section aria-labelledby="sites" className="mt-12">
        <h2 id="sites" className="t-3">
          Lancer la recherche sur {sites.length} sites d&apos;emploi
        </h2>
        <ul className="mt-4 grid grid-cols-2 gap-2 sm:grid-cols-3 lg:grid-cols-5">
          {sites.map((s) => (
            <li key={s.name}>
              <a
                href={s.url}
                target="_blank"
                rel="noopener noreferrer nofollow"
                title={s.note}
                className="surface flex min-h-[56px] items-center justify-between gap-2 px-4 py-3 text-[14px] font-medium transition-colors hover:bg-surface-2"
              >
                {s.name}
                <span aria-hidden="true" className="text-ink-3">↗</span>
                <span className="sr-only"> ({s.note}, nouvel onglet)</span>
              </a>
            </li>
          ))}
        </ul>
      </section>

      <section aria-labelledby="outils" className="mt-12">
        <h2 id="outils" className="t-3">
          Vos outils SMK Premium
        </h2>
        <ul className="mt-4 grid gap-3 sm:grid-cols-2">
          {TOOLS.map((t) => (
            <li key={t.href}>
              <Link href={t.href} className="surface block p-5 transition-colors hover:bg-surface-2">
                <span className="font-semibold">{t.title}</span>
                <span className="mt-1 block text-[14px] text-ink-2">{t.text}</span>
              </Link>
            </li>
          ))}
        </ul>
        <p className="mt-3 text-[13px] text-ink-3">En préparation, pas encore disponible : {SOON.join(", ")}.</p>
      </section>
    </div>
  );
}
