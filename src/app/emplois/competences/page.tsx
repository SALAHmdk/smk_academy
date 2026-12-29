import type { Metadata } from "next";
import { pageMetadata } from "@/lib/seo";
import Link from "next/link";
import { redirect } from "next/navigation";
import { CAREERS, courseProgress, type CourseProgress } from "@/lib/careers";
import { createClient, getCurrentUser } from "@/lib/supabase/server";

export const metadata: Metadata = pageMetadata({ title: "Compétences par métier", description: "Les compétences attendues pour chaque métier de l'informatique et les formations SMK Academy qui permettent de les acquérir.", path: "/emplois/competences" });

type Props = { searchParams: Promise<{ metier?: string }> };

const LABEL: Record<CourseProgress, string> = { acquise: "Acquise", en_cours: "En cours", a_acquerir: "À acquérir" };
const STYLE: Record<CourseProgress, string> = {
  acquise: "bg-green-soft text-green",
  en_cours: "bg-blue-soft text-blue",
  a_acquerir: "bg-surface-2 text-ink-2",
};

export default async function SkillsPage({ searchParams }: Props) {
  const { metier } = await searchParams;
  if (!(await getCurrentUser())) redirect("/connexion?suite=/emplois/competences");
  const career = CAREERS.find((c) => c.slug === metier);
  const supabase = await createClient();
  const { data: access } = await supabase.rpc("my_access");
  const premium = Boolean((access as { premium?: boolean } | null)?.premium);

  let rows: { slug: string; title: string; status: CourseProgress }[] = [];
  if (career && premium) {
    const { data: courses } = await supabase
      .from("courses")
      .select("id, slug, title, modules(quizzes(id))")
      .in("slug", [...career.courses]);
    const ids = (courses ?? []).map((c) => c.id);
    const [{ data: passed }, { data: exams }, { data: enrolled }] = await Promise.all([
      supabase.from("quiz_attempts").select("quiz_id").eq("passed", true),
      supabase.from("exam_attempts").select("course_id").eq("passed", true).in("course_id", ids),
      supabase.from("enrollments").select("course_id").in("course_id", ids),
    ]);
    const input = {
      examPassed: new Set((exams ?? []).map((e) => e.course_id)),
      passedQuizzes: new Set((passed ?? []).map((p) => p.quiz_id)),
      started: new Set((enrolled ?? []).map((e) => e.course_id)),
      quizzesByCourse: new Map(
        (courses ?? []).map((c) => [c.id, (c.modules ?? []).flatMap((m) => (m.quizzes ? [m.quizzes].flat() : [])).map((q) => q.id)]),
      ),
    };
    rows = career.courses.flatMap((slug) => {
      const c = courses?.find((x) => x.slug === slug);
      return c ? [{ slug, title: c.title, status: courseProgress(c.id, input) }] : [];
    });
  }
  const done = rows.filter((r) => r.status === "acquise").length;
  const next = rows.find((r) => r.status !== "acquise");

  return (
    <div className="mx-auto max-w-3xl px-5 pt-10">
      <Link href="/emplois" className="inline-flex min-h-11 items-center text-sm text-blue">
        ← Rechercher des offres
      </Link>
      <h1 className="t-1 mt-2">Compétences pour votre métier</h1>
      <p className="mt-3 text-lg text-ink-2">
        Choisissez le métier visé : nous comparons ses compétences clés avec votre progression réelle dans les
        formations SMK et vous indiquez quoi apprendre ensuite.
      </p>

      <form action="/emplois/competences" className="mt-6 flex flex-wrap items-end gap-3">
        <label className="grid flex-1 gap-1 text-sm">
          <span className="text-ink-2">Métier visé</span>
          <select name="metier" defaultValue={career?.slug ?? ""} className="input">
            <option value="" disabled>
              Choisir un métier
            </option>
            {CAREERS.map((c) => (
              <option key={c.slug} value={c.slug}>
                {c.title}
              </option>
            ))}
          </select>
        </label>
        <button className="btn btn-primary">Analyser</button>
      </form>

      {!premium ? (
        <div className="surface mt-8 p-6">
          <p className="text-ink-2">L&apos;analyse des compétences manquantes est incluse dans SMK Premium.</p>
          <Link href="/tarifs" className="btn btn-primary mt-4">
            Découvrir SMK Premium
          </Link>
        </div>
      ) : career ? (
        <section aria-labelledby="bilan" className="mt-8">
          <h2 id="bilan" className="t-3">
            {career.title} : {done} compétence{done > 1 ? "s" : ""} acquise{done > 1 ? "s" : ""} sur {rows.length}
          </h2>
          <div className="mt-3 h-2 overflow-hidden rounded-full bg-surface-2" aria-hidden="true">
            <div className="h-full bg-green" style={{ width: `${rows.length ? (done / rows.length) * 100 : 0}%` }} />
          </div>
          {next && (
            <p className="mt-4 text-ink-2">
              Prochaine étape conseillée :{" "}
              <Link href={`/formations/${next.slug}`} className="text-blue underline underline-offset-2">
                {next.title}
              </Link>
            </p>
          )}
          <ol className="mt-6 grid gap-3">
            {rows.map((r, i) => (
              <li key={r.slug} className="surface flex items-center justify-between gap-3 p-4">
                <Link href={`/formations/${r.slug}`} className="font-medium hover:text-blue">
                  {i + 1}. {r.title}
                </Link>
                <span className={`rounded-full px-2.5 py-0.5 text-[13px] font-semibold ${STYLE[r.status]}`}>
                  {LABEL[r.status]}
                </span>
              </li>
            ))}
          </ol>
          <p className="mt-4 text-[13px] text-ink-3">
            « Acquise » : examen final réussi ou tous les quiz de la formation validés.
          </p>
          <Link href={`/emplois?q=${encodeURIComponent(career.title)}`} className="btn btn-secondary mt-6">
            Voir les offres de {career.title.toLowerCase()}
          </Link>
        </section>
      ) : null}
    </div>
  );
}
