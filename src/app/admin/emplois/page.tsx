import { ActionForm, Field } from "@/components/admin/action-form";
import { updateJobsSettings } from "@/app/admin/premium-actions";
import { requireAdmin } from "@/lib/admin";

type Stats = {
  users: number; premium_users: number; subs_active: number; subs_ending: number; subs_past_due: number;
  job_views_today: number; job_views_7d: number; job_viewers_today: number; job_limit_reached_today: number;
  top_courses: { title: string; enrollments: number }[];
  top_jobs: { title: string; company: string; views: number }[];
};

export default async function AdminJobs() {
  const { supabase } = await requireAdmin("/admin/emplois");
  const [{ data: setting }, { data: sources }, { data: statsData }] = await Promise.all([
    supabase.from("app_settings").select("value").eq("key", "jobs_free_daily_limit").maybeSingle(),
    supabase.from("job_sources").select("*").order("label"),
    supabase.rpc("admin_conversion_stats"),
  ]);
  const limit = Number(setting?.value ?? 10);
  const s = statsData as Stats | null;
  const rate = s && s.users > 0 ? Math.round((s.premium_users / s.users) * 1000) / 10 : 0;
  const tiles: [string, string | number][] = s
    ? [
        ["Comptes", s.users],
        ["Premium actifs", `${s.premium_users} (${rate} %)`],
        ["Abonnements payants", s.subs_active],
        ["Résiliations programmées", s.subs_ending],
        ["Paiements en retard", s.subs_past_due],
        ["Offres ouvertes aujourd'hui", s.job_views_today],
        ["Offres ouvertes sur 7 jours", s.job_views_7d],
        ["Visiteurs Emplois aujourd'hui", s.job_viewers_today],
        ["Quota atteint aujourd'hui", s.job_limit_reached_today],
      ]
    : [];

  return (
    <>
      <h1 className="t-1">Emplois et conversion</h1>

      <section aria-labelledby="stats" className="mt-8">
        <h2 id="stats" className="t-3">
          Statistiques
        </h2>
        <dl className="mt-4 grid grid-cols-2 gap-3 sm:grid-cols-3">
          {tiles.map(([label, value]) => (
            <div key={label} className="surface p-4">
              <dt className="text-[13px] text-ink-3">{label}</dt>
              <dd className="mt-1 text-2xl font-bold">{value}</dd>
            </div>
          ))}
        </dl>
        <div className="mt-6 grid gap-6 sm:grid-cols-2">
          <div className="surface p-5">
            <h3 className="font-semibold">Formations les plus suivies</h3>
            <ol className="mt-3 grid gap-1 text-[15px] text-ink-2">
              {(s?.top_courses ?? []).map((c) => (
                <li key={c.title}>
                  {c.title} — {c.enrollments} inscription{c.enrollments > 1 ? "s" : ""}
                </li>
              ))}
            </ol>
          </div>
          <div className="surface p-5">
            <h3 className="font-semibold">Offres les plus ouvertes (7 jours)</h3>
            <ol className="mt-3 grid gap-1 text-[15px] text-ink-2">
              {(s?.top_jobs ?? []).length === 0 && <li>Aucune consultation pour l&apos;instant.</li>}
              {(s?.top_jobs ?? []).map((j) => (
                <li key={`${j.title}-${j.company}`}>
                  {j.title} ({j.company}) — {j.views}
                </li>
              ))}
            </ol>
          </div>
        </div>
      </section>

      <section aria-labelledby="quota" className="surface mt-10 p-6">
        <h2 id="quota" className="t-3">
          Quota gratuit des offres d&apos;emploi
        </h2>
        <p className="mt-2 max-w-2xl text-ink-2">
          Un compte gratuit peut ouvrir ce nombre d&apos;offres distinctes par jour (heure de Paris) parmi les sources
          cochées. Les autres sources restent entièrement gratuites. Ne cochez une source que si ses conditions
          d&apos;utilisation le permettent.
        </p>
        <ActionForm action={updateJobsSettings} submitLabel="Enregistrer">
          <div className="max-w-[220px]">
            <Field label="Offres détaillées par jour" name="limit" type="number" inputMode="numeric" defaultValue={limit} required />
          </div>
          <fieldset className="grid gap-3">
            <legend className="mb-2 text-sm font-medium">Sources soumises au quota</legend>
            {(sources ?? []).map((src) => (
              <label key={src.source} className="flex items-start gap-3">
                <input
                  type="checkbox"
                  name="metered"
                  value={src.source}
                  defaultChecked={src.metered}
                  className="mt-1 h-5 w-5 accent-[var(--smk-blue)]"
                />
                <span>
                  <span className="font-medium">{src.label}</span>
                  <span className="block text-[13px] text-ink-3">{src.note}</span>
                </span>
              </label>
            ))}
          </fieldset>
        </ActionForm>
      </section>
    </>
  );
}
