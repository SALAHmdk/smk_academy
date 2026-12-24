export const CONTRACT_LABEL: Record<string, string> = {
  cdi: "CDI",
  cdd: "CDD",
  stage: "Stage",
  alternance: "Alternance",
  freelance: "Freelance",
  autre: "Autre contrat",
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
export function coursesForJob(job: { title: string; tags: string[] }, courses: CourseRef[], limit = 3): CourseRef[] {
  const haystack = ` ${norm([job.title, ...job.tags].join(" ")).replace(/[^a-z0-9#+.]+/g, " ")} `;
  return courses
    .filter((c) => {
      const topic = norm(c.topic).trim();
      // Mot ou expression entière seulement : « R » ne correspond pas à « Research ».
      return topic.length > 0 && haystack.includes(` ${topic} `);
    })
    .slice(0, limit);
}

export type JobSite = { name: string; note: string; url: string };

const SEARCH_WORD: Record<string, string> = { stage: "stage", alternance: "alternance", cdd: "CDD", cdi: "CDI", freelance: "freelance" };

/**
 * Liens directs vers les moteurs de recherche des sites d'emploi français, pré-remplis.
 * Aucune annonce n'est copiée : l'apprenant consulte et postule sur le site d'origine.
 */
export function jobSearchLinks(q: string, ville: string, contrat: string): JobSite[] {
  const what = [q.trim(), SEARCH_WORD[contrat] ?? ""].filter(Boolean).join(" ").slice(0, 100);
  const where = ville.trim().slice(0, 60);
  const e = encodeURIComponent;
  const youth = contrat === "stage" ? "stages" : contrat === "alternance" ? "apprentissage" : "emplois";
  return [
    { name: "France Travail", note: "Service public, toutes les offres", url: `https://candidat.francetravail.fr/offres/recherche?motsCles=${e(what)}&offresPartenaires=true` },
    { name: "1jeune1solution", note: "Site de l'État pour les moins de 30 ans", url: `https://www.1jeune1solution.gouv.fr/${youth}?motCle=${e(q.trim())}` },
    { name: "Indeed", note: "Le plus grand agrégateur", url: `https://fr.indeed.com/jobs?q=${e(what)}&l=${e(where)}` },
    { name: "LinkedIn", note: "Réseau professionnel", url: `https://www.linkedin.com/jobs/search/?keywords=${e(what)}&location=${e(where || "France")}` },
    { name: "Welcome to the Jungle", note: "Startups et entreprises tech", url: `https://www.welcometothejungle.com/fr/jobs?query=${e(what)}&aroundQuery=${e(where)}` },
    { name: "HelloWork", note: "Offres en régions", url: `https://www.hellowork.com/fr-fr/emploi/recherche.html?k=${e(what)}&l=${e(where)}` },
    { name: "Apec", note: "Cadres et jeunes diplômés", url: `https://www.apec.fr/candidat/recherche-emploi.html/emploi?motsCles=${e(what)}` },
    { name: "JobTeaser", note: "Stages et premiers emplois étudiants", url: `https://www.jobteaser.com/fr/job-offers?q=${e(what)}` },
    { name: "Glassdoor", note: "Offres et avis d'employés", url: `https://www.glassdoor.fr/Emploi/emplois.htm?sc.keyword=${e(what)}` },
    { name: "La bonne alternance", note: "Service public de l'alternance", url: "https://labonnealternance.apprentissage.beta.gouv.fr/recherche" },
    { name: "Jobijoba", note: "Agrégateur d'offres françaises", url: `https://www.jobijoba.com/fr/query/?what=${e(what)}&where=${e(where)}` },
    { name: "Meteojob", note: "Offres et alertes par métier", url: `https://www.meteojob.com/jobs?what=${e(what)}&where=${e(where)}` },
    { name: "Monster", note: "Offres en France et à l'étranger", url: `https://www.monster.fr/emploi/recherche?q=${e(what)}&where=${e(where)}` },
    { name: "Cadremploi", note: "Postes de cadres et d'ingénieurs", url: `https://www.cadremploi.fr/emploi/liste_offres?motscles=${e(what)}` },
    { name: "Free-Work", note: "Missions et emplois tech et IT", url: `https://www.free-work.com/fr/tech-it/jobs?query=${e(what)}` },
  ];
}

export const APPLICATION_STATUS = {
  a_postuler: "À postuler",
  postule: "Candidature envoyée",
  entretien: "Entretien",
  offre: "Offre reçue",
  refuse: "Refusée",
} as const;
