import type { Metadata } from "next";
import Link from "next/link";
import { notFound } from "next/navigation";
import { CONTRACT_LABEL, SOURCE_LABEL } from "@/lib/jobs";
import { formatDate } from "@/lib/format";
import { createClient } from "@/lib/supabase/server";

export const metadata: Metadata = { title: "Offre d'emploi", robots: { index: false } };

type Props = { params: Promise<{ id: string }> };
type FullJob = {
  title: string; company: string; location: string; contract: string; remote: boolean;
  salary: string | null; tags: string[]; url: string; source: string; published_at: string;
};
type Opened =
  | { status: "ok"; job: FullJob }
  | { status: "login" | "limit"; title: string; company: string; used?: number; limit?: number }
  | { status: "not_found" };

const UUID = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i;

export default async function JobPage({ params }: Props) {
  const { id } = await params;
  if (!UUID.test(id)) notFound();
  const supabase = await createClient();
  // Le quota est décompté par la base (job_open) : actualiser la page ne consomme rien de plus.
  const { data, error } = await supabase.rpc("job_open", { p_job_id: id });
  if (error) throw new Error("Offre indisponible");
  const res = data as Opened;
  if (res.status === "not_found") notFound();

  return (
    <div className="mx-auto max-w-2xl px-5 pt-10">
      <Link href="/emplois" className="text-sm text-blue">
        ← Toutes les offres
      </Link>

      {res.status === "ok" ? (
        <article className="surface mt-4 p-6">
          <h1 className="t-2">{res.job.title}</h1>
          <p className="mt-2 text-ink-2">
            {res.job.company || "Entreprise non précisée"}
            {res.job.location && ` · ${res.job.location}`}
          </p>
          <p className="mt-4 flex flex-wrap gap-2 text-[13px]">
            <span className="rounded-full bg-blue-soft px-2.5 py-1 font-medium text-blue">
              {CONTRACT_LABEL[res.job.contract] ?? res.job.contract}
            </span>
            {res.job.remote && <span className="rounded-full bg-surface-2 px-2.5 py-1">Télétravail</span>}
            {res.job.salary && <span className="rounded-full bg-surface-2 px-2.5 py-1">{res.job.salary}</span>}
            {res.job.tags.map((t) => (
              <span key={t} className="rounded-full bg-surface-2 px-2.5 py-1 text-ink-2">
                {t}
              </span>
            ))}
          </p>
          <p className="mt-4 text-[13px] text-ink-3">
            Publiée le {formatDate(res.job.published_at)} · source : {SOURCE_LABEL[res.job.source] ?? res.job.source}
          </p>
          <a href={res.job.url} target="_blank" rel="noopener noreferrer nofollow" className="btn btn-primary mt-6">
            Postuler sur l&apos;annonce d&apos;origine
          </a>
        </article>
      ) : res.status === "login" ? (
        <section className="surface mt-4 p-6">
          <h1 className="t-2">{res.title}</h1>
          <p className="mt-2 text-ink-2">{res.company}</p>
          <p className="mt-4 text-ink-2">Connectez-vous ou créez un compte gratuit pour consulter cette offre.</p>
          <div className="mt-6 flex flex-wrap gap-3">
            <Link href={`/inscription?suite=/emplois/${id}`} className="btn btn-primary">
              Créer un compte gratuit
            </Link>
            <Link href={`/connexion?suite=/emplois/${id}`} className="btn btn-secondary">
              Se connecter
            </Link>
          </div>
        </section>
      ) : (
        <section className="surface mt-4 p-6">
          <p className="text-[13px] font-semibold text-ink-3">
            {res.title}
            {res.company && ` · ${res.company}`}
          </p>
          <h1 className="t-2 mt-3">Votre prochaine opportunité vous attend.</h1>
          <p className="mt-3 text-lg text-ink-2">
            Vous avez consulté vos {res.limit} offres gratuites du jour. Passez à SMK Premium pour continuer vos
            recherches et accéder à toutes nos opportunités, formations et outils d&apos;accompagnement professionnel.
          </p>
          <div className="mt-6 flex flex-wrap gap-3">
            <Link href="/tarifs" className="btn btn-primary">
              Découvrir SMK Premium
            </Link>
            <Link href="/emplois" className="btn btn-secondary">
              Revenir demain pour de nouvelles offres gratuites
            </Link>
          </div>
        </section>
      )}
    </div>
  );
}
