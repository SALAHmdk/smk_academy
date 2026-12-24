export type Job = {
  id: string;
  source: string;
  title: string;
  company: string;
  location: string;
  contract: string;
  remote: boolean;
  salary: string | null;
  tags: string[];
  url: string | null;
  published_at: string;
  unlocked: boolean;
};

/** Quota d'offres détaillées par jour (calculé dans la base, voir jobs_quota). */
export type JobsQuota = { limit: number; used: number; metered: boolean; premium: boolean };

export const CONTRACT_LABEL: Record<string, string> = {
  cdi: "CDI",
  cdd: "CDD",
  stage: "Stage",
  alternance: "Alternance",
  freelance: "Freelance",
  autre: "Autre contrat",
};

export const SOURCE_LABEL: Record<string, string> = {
  arbeitnow: "Arbeitnow",
  france_travail: "France Travail",
  adzuna: "Adzuna",
};

type CourseRef = { slug: string; title: string; topic: string };

const norm = (s: string) =>
  s
    .normalize("NFD")
    .replace(/[\u0300-\u036f]/g, "")
    .toLowerCase();

/**
 * Formations du catalogue qui préparent à une offre : le sujet de la formation (Python, React,
 * Excel…) apparaît comme mot entier dans l'intitulé ou les compétences de l'offre.
 */
export function coursesForJob(job: Pick<Job, "title" | "tags">, courses: CourseRef[], limit = 3): CourseRef[] {
  const haystack = ` ${norm([job.title, ...job.tags].join(" ")).replace(/[^a-z0-9#+.]+/g, " ")} `;
  return courses
    .filter((c) => {
      const topic = norm(c.topic).trim();
      // Mot ou expression entière seulement : « R » ne correspond pas à « Research ».
      return topic.length > 0 && haystack.includes(` ${topic} `);
    })
    .slice(0, limit);
}
