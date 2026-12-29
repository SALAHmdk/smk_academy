import type { Metadata } from "next";
import { pageMetadata } from "@/lib/seo";
import { requireAdmin } from "@/lib/admin";

export const metadata: Metadata = pageMetadata({ title: "Conversion et emplois", description: "Administration de la rubrique emplois.", index: false });

type Stats = {
  users: number; premium_users: number; subs_active: number; subs_ending: number; subs_past_due: number;
  top_courses: { title: string; enrollments: number }[];
};

export default async function AdminConversion() {
  const { supabase } = await requireAdmin("/admin/emplois");
  const { data } = await supabase.rpc("admin_conversion_stats");
  const s = data as Stats | null;
  const rate = s && s.users > 0 ? Math.round((s.premium_users / s.users) * 1000) / 10 : 0;
  const tiles: [string, string | number][] = s
    ? [
        ["Comptes", s.users],
        ["Premium actifs", `${s.premium_users} (${rate} %)`],
        ["Abonnements payants", s.subs_active],
        ["Résiliations programmées", s.subs_ending],
        ["Paiements en retard", s.subs_past_due],
      ]
    : [];

  return (
    <>
      <h1 className="t-1">Conversion</h1>
      <dl className="mt-8 grid grid-cols-2 gap-3 sm:grid-cols-3">
        {tiles.map(([label, value]) => (
          <div key={label} className="surface p-4">
            <dt className="text-[13px] text-ink-3">{label}</dt>
            <dd className="mt-1 text-2xl font-bold">{value}</dd>
          </div>
        ))}
      </dl>
      <div className="surface mt-6 p-5">
        <h2 className="font-semibold">Formations les plus suivies</h2>
        <ol className="mt-3 grid gap-1 text-[15px] text-ink-2">
          {(s?.top_courses ?? []).map((c) => (
            <li key={c.title}>
              {c.title} — {c.enrollments} inscription{c.enrollments > 1 ? "s" : ""}
            </li>
          ))}
        </ol>
      </div>
    </>
  );
}
