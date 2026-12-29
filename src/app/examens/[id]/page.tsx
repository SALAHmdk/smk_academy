import type { Metadata } from "next";
import { pageMetadata } from "@/lib/seo";
import Link from "next/link";
import { notFound, redirect } from "next/navigation";
import { QuizForm, type QuizQuestion } from "@/components/quiz-form";
import { formatScore } from "@/lib/learning";
import { createClient, getCurrentUser } from "@/lib/supabase/server";

export const metadata: Metadata = pageMetadata({ title: "Examen final en cours", description: "Répondez aux questions de l'examen final de la formation.", index: false });

type Props = { params: Promise<{ id: string }> };

export default async function ExamAttemptPage({ params }: Props) {
  const { id } = await params;
  if (!/^[0-9a-f-]{36}$/i.test(id)) notFound();
  if (!(await getCurrentUser())) redirect("/connexion");
  const supabase = await createClient();
  const { data: attempt } = await supabase
    .from("exam_attempts")
    .select("id, started_at, submitted_at, score_20, passed, certificate_code, question_ids, courses(slug, title)")
    .eq("id", id)
    .maybeSingle();
  if (!attempt) notFound();
  const course = attempt.courses as unknown as { slug: string; title: string } | null;

  if (attempt.submitted_at) {
    const score = Number(attempt.score_20);
    return (
      <div className="mx-auto max-w-2xl px-5 pt-10">
        <p className="text-sm text-ink-2">{course?.title}</p>
        <h1 className="t-1 mt-2">{attempt.passed ? "Examen réussi" : "Examen terminé"}</h1>
        <p className="mt-4 text-[44px] font-bold tracking-tight">{formatScore(score)}/20</p>
        <p className="mt-2 text-ink-2">
          {attempt.passed
            ? "Félicitations : votre attestation de réussite est disponible."
            : "Il faut 14/20 pour obtenir l'attestation. Révisez les modules, puis retentez l'examen."}
        </p>
        <div className="mt-6 flex flex-wrap gap-3">
          {attempt.passed && attempt.certificate_code && (
            <Link href={`/attestation/${attempt.certificate_code}`} className="btn btn-primary">
              Voir mon attestation
            </Link>
          )}
          <Link href={`/formations/${course?.slug ?? ""}`} className="btn btn-secondary">
            Retour à la formation
          </Link>
        </div>
      </div>
    );
  }

  const { data } = await supabase.rpc("exam_questions", { p_attempt_id: id });
  type Row = { id: string; kind: QuizQuestion["kind"]; prompt: string; code: string | null; points: number; options: { id: string; label: string }[] };
  const questions: QuizQuestion[] = ((data ?? []) as Row[]).map((q, i) => ({ ...q, position: i + 1, points: Number(q.points) }));
  const deadline = new Date(new Date(attempt.started_at).getTime() + 45 * 60_000);

  return (
    <div className="mx-auto max-w-3xl px-5 pt-8">
      <p className="text-sm text-ink-2">{course?.title}</p>
      <h1 className="t-1 mt-2">Examen final</h1>
      <p className="mt-3 text-lg text-ink-2">
        {questions.length} questions. À envoyer avant {deadline.toLocaleTimeString("fr-FR", { hour: "2-digit", minute: "2-digit", timeZone: "Europe/Paris" })}{" "}
        (heure de Paris) : passé ce délai, les réponses ne comptent plus. Une seule soumission.
      </p>
      <div className="mt-8">
        <QuizForm quizId={id} questions={questions} exam />
      </div>
    </div>
  );
}
