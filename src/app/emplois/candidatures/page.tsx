import type { Metadata } from "next";
import { pageMetadata } from "@/lib/seo";
import Link from "next/link";
import { redirect } from "next/navigation";
import { deleteApplication, saveApplication } from "@/app/actions/applications";
import { ActionForm, Field, TextArea } from "@/components/admin/action-form";
import { SubmitButton } from "@/components/pending";
import { formatDate } from "@/lib/format";
import { APPLICATION_STATUS } from "@/lib/jobs";
import { createClient, getCurrentUser } from "@/lib/supabase/server";

export const metadata: Metadata = pageMetadata({ title: "Suivi de vos candidatures", description: "Notez les offres auxquelles vous postulez, leur statut et vos relances, au même endroit.", index: false });

type Status = keyof typeof APPLICATION_STATUS;

function StatusSelect({ value }: { value: Status }) {
  return (
    <label className="grid gap-1.5 text-sm">
      <span className="font-medium">Statut</span>
      <select name="status" defaultValue={value} className="input">
        {Object.entries(APPLICATION_STATUS).map(([v, l]) => (
          <option key={v} value={v}>
            {l}
          </option>
        ))}
      </select>
    </label>
  );
}

export default async function ApplicationsPage() {
  if (!(await getCurrentUser())) redirect("/connexion?suite=/emplois/candidatures");
  const supabase = await createClient();
  const [{ data: access }, { data: apps }] = await Promise.all([
    supabase.rpc("my_access"),
    supabase
      .from("job_applications")
      .select("id, title, company, url, status, notes, updated_at")
      .order("updated_at", { ascending: false }),
  ]);
  const premium = Boolean((access as { premium?: boolean } | null)?.premium);
  const list = apps ?? [];
  const counts = Object.keys(APPLICATION_STATUS).map((s) => [s, list.filter((a) => a.status === s).length] as const);

  return (
    <div className="mx-auto max-w-3xl px-5 pt-10">
      <Link href="/emplois" className="inline-flex min-h-11 items-center text-sm text-blue">
        ← Rechercher des offres
      </Link>
      <h1 className="t-1 mt-2">Suivi des candidatures</h1>
      <p className="mt-3 text-lg text-ink-2">
        Notez chaque offre repérée et suivez où vous en êtes, de la candidature à l&apos;offre d&apos;embauche.
      </p>

      {!premium ? (
        <div className="surface mt-8 p-6">
          <p className="text-ink-2">Le suivi des candidatures est inclus dans SMK Premium.</p>
          <Link href="/tarifs" className="btn btn-primary mt-4">
            Découvrir SMK Premium
          </Link>
        </div>
      ) : (
        <>
          {list.length > 0 && (
            <p className="mt-6 flex flex-wrap gap-2 text-[13px]">
              {counts.map(([s, n]) => (
                <span key={s} className="rounded-full bg-surface px-3 py-1">
                  {APPLICATION_STATUS[s as Status]} : <strong>{n}</strong>
                </span>
              ))}
            </p>
          )}

          <section aria-labelledby="ajout" className="surface mt-6 p-6">
            <h2 id="ajout" className="t-3">
              Ajouter une candidature
            </h2>
            <div className="mt-4">
              <ActionForm action={saveApplication} submitLabel="Ajouter">
                <Field label="Poste" name="title" required />
                <Field label="Entreprise" name="company" />
                <Field label="Lien de l'annonce" name="url" type="url" hint="Facultatif, commence par https://" />
                <StatusSelect value="a_postuler" />
                <TextArea label="Notes" name="notes" rows={2} />
              </ActionForm>
            </div>
          </section>

          <ul className="mt-6 grid gap-4">
            {list.map((a) => (
              <li key={a.id} className="surface p-5">
                <details>
                  <summary className="cursor-pointer list-none">
                    <span className="flex flex-wrap items-baseline justify-between gap-2">
                      <span className="font-semibold">
                        {a.title}
                        {a.company && <span className="font-normal text-ink-2"> · {a.company}</span>}
                      </span>
                      <span className="rounded-full bg-blue-soft px-2.5 py-0.5 text-[13px] font-medium text-blue">
                        {APPLICATION_STATUS[a.status as Status]}
                      </span>
                    </span>
                    <span className="mt-1 block text-[13px] text-ink-3">Mise à jour le {formatDate(a.updated_at)} · modifier</span>
                  </summary>
                  <div className="mt-4">
                    <ActionForm action={saveApplication} submitLabel="Enregistrer">
                      <input type="hidden" name="id" value={a.id} />
                      <Field label="Poste" name="title" defaultValue={a.title} required />
                      <Field label="Entreprise" name="company" defaultValue={a.company} />
                      <Field label="Lien de l'annonce" name="url" type="url" defaultValue={a.url ?? ""} />
                      <StatusSelect value={a.status as Status} />
                      <TextArea label="Notes" name="notes" rows={3} defaultValue={a.notes} />
                    </ActionForm>
                    <div className="mt-3 flex flex-wrap gap-4">
                      {a.url && (
                        <a href={a.url} target="_blank" rel="noopener noreferrer nofollow" className="text-sm text-blue">
                          Ouvrir l&apos;annonce ↗
                        </a>
                      )}
                      <form action={deleteApplication}>
                        <input type="hidden" name="id" value={a.id} />
                        <SubmitButton className="text-sm text-ink-2 underline" pendingLabel="Suppression…">
                          Supprimer
                        </SubmitButton>
                      </form>
                    </div>
                  </div>
                </details>
              </li>
            ))}
          </ul>
        </>
      )}
    </div>
  );
}
