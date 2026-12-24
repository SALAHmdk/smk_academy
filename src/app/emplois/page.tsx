import type { Metadata } from "next";
import Link from "next/link";
import { CONTRACT_LABEL, coursesForJob, SOURCE_LABEL, type Job, type JobsQuota } from "@/lib/jobs";
import { formatDate } from "@/lib/format";
import { createClient, getCurrentUser } from "@/lib/supabase/server";

export const metadata: Metadata = {
  title: "Offres d'emploi juniors",
  description:
    "Stages, alternances, CDI, CDD et premiers emplois réunis au même endroit, avec les formations SMK Academy qui y préparent.",
};

type Props = { searchParams: Promise<{ q?: string; contrat?: string; teletravail?: string }> };

const PREMIUM_SOON = [
  "Alertes emploi personnalisées",
  "Recommandations d'offres selon votre profil",
  "Analyse de compatibilité profil-offre et compétences manquantes",
  "Aide au CV et aux lettres de motivation",
  "Simulations d'entretien",
  "Suivi de vos candidatures",
];

export default async function JobsPage({ searchParams }: Props) {
  const { q = "", contrat = "", teletravail = "" } = await searchParams;
  const user = await getCurrentUser();
  const supabase = await createClient();
  const [{ data, error }, { data: quotaData }, { data: courses }] = await Promise.all([
    supabase.rpc("jobs_search", {
      p_q: q.trim().slice(0, 80),
      p_contract: contrat in CONTRACT_LABEL ? contrat : "",
      p_remote: teletravail === "1",
    }),
    supabase.rpc("jobs_quota"),
    supabase.from("courses").select("slug, title, topic").eq("status", "published"),
  ]);
  const jobs = (data ?? []) as Job[];
  const quota = (quotaData ?? { limit: 10, used: 0, metered: false, premium: false }) as JobsQuota;
  const left = Math.max(0, quota.limit - quota.used);
  const capped = quota.metered && !quota.premium;

  return (
    <div className="mx-auto max-w-5xl px-5 pt-12">
      <header className="max-w-3xl">
        <p className="eyebrow">Emplois juniors</p>
        <h1 className="t-1 mt-2">Ne perdez plus des heures à chercher un emploi. Nous le faisons pour vous.</h1>
        <p className="mt-4 text-lg text-ink-2">
          SMK Academy rassemble des offres de recrutement issues de sources spécialisées et les actualise plusieurs fois
          par jour. Retrouvez stages, alternances, CDI, CDD et premiers emplois, en Europe et en télétravail, au
          même endroit.
        </p>
        <ul className="mt-5 grid gap-1.5 text-[15px] text-ink-2 sm:grid-cols-2">
          <li>· Une recherche unique sur nos sources</li>
          <li>· Des offres actualisées plusieurs fois par jour</li>
          <li>· Des opportunités ouvertes aux juniors</li>
          <li>· Les formations qui préparent à chaque poste</li>
          {capped ? (
            <>
              <li>· {quota.limit} offres détaillées gratuites par jour</li>
              <li>· Un accès illimité avec SMK Premium</li>
            </>
          ) : (
            <li>· Consultation et liens pour postuler gratuits</li>
          )}
        </ul>
      </header>

      {capped && (
        <p role="status" className="surface mt-8 px-5 py-4 text-[15px]">
          {user ? (
            <>
              <strong>{left}</strong> consultation{left > 1 ? "s" : ""} gratuite{left > 1 ? "s" : ""} restante
              {left > 1 ? "s" : ""} aujourd&apos;hui sur {quota.limit}. Les offres déjà ouvertes aujourd&apos;hui restent
              accessibles.
            </>
          ) : (
            <>
              <Link href="/inscription?suite=/emplois" className="text-blue">
                Créez un compte gratuit
              </Link>{" "}
              pour consulter {quota.limit} offres détaillées par jour.
            </>
          )}
        </p>
      )}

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
          Les offres sont momentanément indisponibles. Réessayez dans quelques minutes.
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
                  {j.unlocked && j.url ? (
                    <a href={j.url} target="_blank" rel="noopener noreferrer nofollow" className="btn btn-primary shrink-0">
                      Postuler
                      <span className="sr-only"> (ouvre l&apos;annonce sur {SOURCE_LABEL[j.source] ?? j.source})</span>
                    </a>
                  ) : (
                    <Link href={`/emplois/${j.id}`} prefetch={false} className="btn btn-secondary shrink-0">
                      Voir l&apos;offre
                    </Link>
                  )}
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
                  {!j.unlocked && (
                    <span className="rounded-full bg-ink px-2.5 py-1 font-semibold text-canvas">
                      Détails : consultation gratuite ou Premium
                    </span>
                  )}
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
          Avec SMK Premium
        </h2>
        <p className="mt-2 text-ink-2">Disponible aujourd&apos;hui : consultation illimitée des offres et toutes les formations.</p>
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
