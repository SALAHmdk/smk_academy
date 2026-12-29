import type { Metadata } from "next";
import { pageMetadata } from "@/lib/seo";
import Link from "next/link";
import { notFound, redirect } from "next/navigation";
import { startFinalExam } from "@/app/actions/learning";
import { SubmitButton } from "@/components/pending";
import { formatDate } from "@/lib/format";
import { formatScore } from "@/lib/learning";
import { getCourseOutline } from "@/lib/queries";
import { createClient, getCurrentUser } from "@/lib/supabase/server";

export const metadata: Metadata = pageMetadata({ title: "Examen final", description: "Conditions et lancement de l'examen final de la formation.", index: false });

type Props = { params: Promise<{ slug: string }>; searchParams: Promise<{ erreur?: string }> };

const ERRORS: Record<string, string> = {
  limite: "Vous avez atteint trois tentatives sur les dernières 24 heures. Réessayez demain.",
  premium: "L'examen final et l'attestation sont inclus dans SMK Premium.",
  indisponible: "L'examen de cette formation n'est pas encore disponible.",
};

export default async function ExamPage({ params, searchParams }: Props) {
  const { slug } = await params;
  const { erreur } = await searchParams;
  const user = await getCurrentUser();
  if (!user) redirect(`/connexion?suite=/formations/${slug}/examen`);
  const outline = await getCourseOutline(slug);
  if (!outline || outline.course.status !== "published") notFound();
  const supabase = await createClient();
  const [{ data: access }, { data: attempts }] = await Promise.all([
    supabase.rpc("my_access"),
    supabase
      .from("exam_attempts")
      .select("id, submitted_at, score_20, passed, certificate_code")
      .eq("course_id", outline.course.id)
      .order("started_at", { ascending: false })
      .limit(5),
  ]);
  const premium = Boolean((access as { premium?: boolean } | null)?.premium);
  const cert = attempts?.find((a) => a.passed && a.certificate_code);

  return (
    <div className="mx-auto max-w-2xl px-5 pt-10">
      <Link href={`/formations/${slug}`} className="inline-flex min-h-11 items-center text-sm text-blue">
        ← {outline.course.title}
      </Link>
      <h1 className="t-1 mt-2">Examen final</h1>
      <p className="mt-3 text-lg text-ink-2">
        20 questions tirées au hasard dans toute la formation, 45 minutes, une seule soumission. Réussite à partir de
        14/20 : vous obtenez une attestation de réussite vérifiable en ligne. Trois tentatives par 24 heures.
      </p>

      {erreur && ERRORS[erreur] && (
        <p role="alert" className="mt-6 rounded-[var(--radius-md)] bg-surface px-4 py-3">
          {ERRORS[erreur]}
        </p>
      )}

      {cert && (
        <p className="surface mt-6 p-5">
          Formation validée avec {formatScore(Number(cert.score_20))}/20.{" "}
          <Link href={`/attestation/${cert.certificate_code}`} className="text-blue underline underline-offset-2">
            Voir mon attestation
          </Link>
        </p>
      )}

      {premium ? (
        <form action={startFinalExam} className="mt-8">
          <input type="hidden" name="courseId" value={outline.course.id} />
          <input type="hidden" name="slug" value={slug} />
          <SubmitButton className="btn btn-primary" pendingLabel="Préparation de l'examen…">
            Commencer l&apos;examen
          </SubmitButton>
        </form>
      ) : (
        <div className="surface mt-8 p-6">
          <p className="text-ink-2">L&apos;examen final et l&apos;attestation de réussite sont inclus dans SMK Premium.</p>
          <Link href="/tarifs" className="btn btn-primary mt-4">
            Découvrir SMK Premium
          </Link>
        </div>
      )}

      {(attempts ?? []).some((a) => a.submitted_at) && (
        <section className="mt-10">
          <h2 className="t-3">Vos dernières tentatives</h2>
          <ul className="mt-3 grid gap-2 text-ink-2">
            {(attempts ?? [])
              .filter((a) => a.submitted_at)
              .map((a) => (
                <li key={a.id}>
                  {formatDate(a.submitted_at!)} : {formatScore(Number(a.score_20))}/20 {a.passed ? "· réussi" : ""}
                </li>
              ))}
          </ul>
        </section>
      )}
    </div>
  );
}
