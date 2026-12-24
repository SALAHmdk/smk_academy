/**
 * Métiers juniors et formations SMK qui couvrent leurs compétences clés, dans l'ordre conseillé.
 * Sert à l'analyse des compétences manquantes (SMK Premium) : rien n'est deviné par une IA,
 * le résultat découle uniquement de la progression réelle de l'apprenant.
 */
export const CAREERS = [
  { slug: "data-analyst", title: "Data analyst", courses: ["excel", "sql-debutant", "python-debutant", "pandas", "statistiques", "power-bi"] },
  { slug: "data-scientist", title: "Data scientist", courses: ["python-debutant", "numpy", "pandas", "statistiques", "machine-learning", "deep-learning"] },
  { slug: "ingenieur-ia", title: "Développeur IA / LLM", courses: ["python-debutant", "machine-learning", "nlp", "llm", "rag", "agents-ia"] },
  { slug: "dev-front", title: "Développeur front-end", courses: ["html-css", "javascript-debutant", "typescript", "react", "nextjs", "git"] },
  { slug: "dev-back", title: "Développeur back-end", courses: ["javascript-debutant", "nodejs", "sql-debutant", "postgresql", "docker", "git"] },
  { slug: "dev-fullstack", title: "Développeur full-stack", courses: ["html-css", "javascript-debutant", "react", "nodejs", "postgresql", "git"] },
  { slug: "dev-mobile", title: "Développeur mobile", courses: ["git", "kotlin", "swift", "flutter"] },
  { slug: "devops", title: "Ingénieur DevOps / cloud", courses: ["linux", "git", "docker", "kubernetes", "aws", "reseaux"] },
  { slug: "cybersecurite", title: "Analyste cybersécurité", courses: ["linux", "reseaux", "securite-web", "python-debutant"] },
  { slug: "analyste-bi", title: "Analyste BI", courses: ["excel", "sql-debutant", "power-bi", "tableau", "statistiques"] },
  { slug: "dev-java", title: "Développeur Java", courses: ["java-debutant", "sql-debutant", "git", "docker"] },
] as const;

export type CourseProgress = "acquise" | "en_cours" | "a_acquerir";

export type ProgressInput = {
  examPassed: Set<string>; // course_id
  quizzesByCourse: Map<string, string[]>; // course_id -> quiz ids
  passedQuizzes: Set<string>;
  started: Set<string>; // course_id inscrites ou commencées
};

/** Acquise : examen final réussi ou tous les quiz validés ; en cours : inscrite ou un quiz validé. */
export function courseProgress(courseId: string, p: ProgressInput): CourseProgress {
  if (p.examPassed.has(courseId)) return "acquise";
  const quizzes = p.quizzesByCourse.get(courseId) ?? [];
  const passed = quizzes.filter((q) => p.passedQuizzes.has(q)).length;
  if (quizzes.length > 0 && passed === quizzes.length) return "acquise";
  return passed > 0 || p.started.has(courseId) ? "en_cours" : "a_acquerir";
}
