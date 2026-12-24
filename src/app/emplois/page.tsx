import type { Metadata } from "next";
import Link from "next/link";
import { CONTRACT_LABEL, coursesForJob, SOURCE_LABEL, type Job } from "@/lib/jobs";
import { formatDate } from "@/lib/format";
import { createClient } from "@/lib/supabase/server";

export const metadata: Metadata = {
  title: "Offres d'emploi juniors",
  description:
    "Stages, alternances, premiers emplois et missions pour débutants, gratuits à consulter, avec les formations SMK Academy qui y préparent.",
};

type Props = { searchParams: Promise<{ q?: string; contrat?: string; teletravail?: string }> };

const PREMIUM_SOON = [
  "Recommandations d'offres selon votre profil et vos formations",
  "Alertes pour les nouvelles offres",
  "Analyse de compatibilité entre votre profil et une offre",
  "Suivi de vos candidatures",
];

export default async function JobsPage({ searchParams }: Props) {
  const { q = "", contrat = "", teletravail = "" } = await searchParams;
  const supabase = await createClient();

  let query = supabase
    .from("jobs")
    .select("id, source, title, company, location, contract, remote, salary, tags, url, published_at")
    .order("published_at", { ascending: false })
    .limit(60);
  const term = q.trim().slice(0, 80).replace(/[%,()]/g, " ");
  if (term) query = query.or(`title.ilike.%${term}%,company.ilike.%${term}%,location.ilike.%${term}%`);
  if (contrat in CONTRACT_LABEL) query = query.eq("contract", contrat);
  if (teletravail === "1") query = query.eq("remote", true);

  const [{ data, error }, { data: courses }] = await Promise.all([
    query,
    supabase.from("courses").select("slug, title, topic").eq("status", "published"),
  ]);
  const jobs = (data ?? []) as Job[];

  return (
    <div className="mx-auto max-w-5xl px-5 pt-12">
      <h1 className="t-1">Offres d&apos;emploi juniors</h1>
      <p className="mt-3 max-w-[60ch] text-lg text-ink-2">
        Stages, alternances, premiers emplois et missions accessibles aux débutants. La consultation est gratuite et
        vous postulez directement sur l&apos;annonce d&apos;origine.
      </p>

      <form role="search" action="/emplois" className="mt-8 grid gap-3 sm:grid-cols-[1fr_auto_auto_auto] sm:items-end">
        <label className="grid gap-1 text-sm">
          <span className="text-ink-2">Métier, entreprise ou ville</span>
          <input name="q" defaultValue={q} maxLength={80} className="input" placeholder="Développeur, data, Berlin…" />
        </label>
        <label className="grid gap-1 text-sm">
          <span className="text-ink-2">Contrat</span>
          <select name="contrat" defaultValue={contrat} className="input">
            <option value="">Tous</option>
            {Object.entries(CONTRACT_LABEL).map(([v, l]) => (
              <option key={v} value={v}>
                {l}
              </option>
            ))}
          </select>
        </label>
        <label className="flex min-h-[44px] items-center gap-2 text-sm">
          <input type="checkbox" name="teletravail" value="1" defaultChecked={teletravail === "1"} />
          Télétravail
        </label>
        <button className="btn btn-primary">Rechercher</button>
      </form>

      {error ? (
        <p className="surface mt-8 p-6 text-ink-2">
          L&apos;espace Emplois s&apos;ouvre très bientôt : les premières offres sont en cours d&apos;import.
        </p>
      ) : jobs.length === 0 ? (
        <p className="surface mt-8 p-6 text-ink-2">
          Aucune offre ne correspond à ces critères pour le moment. Élargissez la recherche ou revenez demain : les
          offres sont actualisées plusieurs fois par jour.
        </p>
      ) : (
        <ul className="mt-8 grid gap-4">
          {jobs.map((j) => {
            const related = coursesForJob(j, courses ?? []);
            return (
              <li key={j.id} className="surface p-5">
                <div className="flex flex-wrap items-start justify-between gap-3">
                  <div>
                    <h2 className="t-3">{j.title}</h2>
                    <p className="mt-1 text-ink-2">
                      {j.company || "Entreprise non précisée"}
                      {j.location && ` · ${j.location}`}
                    </p>
                  </div>
                  <a href={j.url} target="_blank" rel="noopener noreferrer nofollow" className="btn btn-primary shrink-0">
                    Postuler
                    <span className="sr-only"> (ouvre l&apos;annonce sur {SOURCE_LABEL[j.source] ?? j.source})</span>
                  </a>
                </div>
                <p className="mt-3 flex flex-wrap gap-2 text-[13px]">
                  <span className="rounded-full bg-blue-soft px-2.5 py-1 font-medium text-blue">
                    {CONTRACT_LABEL[j.contract] ?? j.contract}
                  </span>
                  {j.remote && <span className="rounded-full bg-surface-2 px-2.5 py-1">Télétravail</span>}
                  {j.salary && <span className="rounded-full bg-surface-2 px-2.5 py-1">{j.salary}</span>}
                  {j.tags.slice(0, 5).map((t) => (
                    <span key={t} className="rounded-full bg-surface-2 px-2.5 py-1 text-ink-2">
                      {t}
                    </span>
                  ))}
                </p>
                <p className="mt-3 text-[13px] text-ink-3">
                  Publiée le {formatDate(j.published_at)} · source : {SOURCE_LABEL[j.source] ?? j.source}
                </p>
                {related.length > 0 && (
                  <p className="mt-3 border-t border-line pt-3 text-sm text-ink-2">
                    Pour vous préparer :{" "}
                    {related.map((c, i) => (
                      <span key={c.slug}>
                        {i > 0 && ", "}
                        <Link href={`/formations/${c.slug}`} className="text-blue">
                          {c.title}
                        </Link>
                      </span>
                    ))}
                  </p>
                )}
              </li>
            );
          })}
        </ul>
      )}

      <section aria-labelledby="emplois-premium" className="surface mt-10 p-6">
        <h2 id="emplois-premium" className="t-3">
          Bientôt avec SMK Premium
        </h2>
        <ul className="mt-3 grid gap-1.5 text-ink-2 sm:grid-cols-2">
          {PREMIUM_SOON.map((f) => (
            <li key={f}>· {f}</li>
          ))}
        </ul>
        <p className="mt-3 text-sm text-ink-3">
          La consultation des offres et l&apos;accès aux liens pour postuler resteront toujours gratuits.
        </p>
      </section>
    </div>
  );
}
