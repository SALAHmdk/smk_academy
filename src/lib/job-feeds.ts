import "server-only";

/**
 * Offres d'emploi affichées directement, depuis des API officielles uniquement (aucune aspiration de site).
 * - Sans clé : Remotive et Jobicy (télétravail, attribution et lien vers l'annonce obligatoires).
 * - Avec clé gratuite (variables d'environnement Render) : France Travail, Adzuna.
 * Chaque source est mise en cache 1 h par recherche ; une source en panne est simplement ignorée.
 */
export type FeedJob = {
  id: string;
  title: string;
  company: string;
  location: string;
  contract: string;
  salary: string | null;
  url: string;
  published: string;
  source: string;
};

type Json = Record<string, unknown>;
const str = (v: unknown) => (typeof v === "string" ? v.trim() : "");
const https = (u: string) => (/^https:\/\//.test(u) ? u : "");

export function normalizeRemotive(data: Json): FeedJob[] {
  const jobs = Array.isArray(data.jobs) ? (data.jobs as Json[]) : [];
  return jobs.map((j) => ({
    id: `remotive-${j.id}`,
    title: str(j.title),
    company: str(j.company_name),
    location: str(j.candidate_required_location) || "Télétravail",
    contract: str(j.job_type) === "internship" ? "stage" : str(j.job_type) === "freelance" || str(j.job_type) === "contract" ? "freelance" : "cdi",
    salary: str(j.salary) || null,
    url: https(str(j.url)),
    published: str(j.publication_date),
    source: "Remotive",
  }));
}

export function normalizeJobicy(data: Json): FeedJob[] {
  const jobs = Array.isArray(data.jobs) ? (data.jobs as Json[]) : [];
  return jobs.map((j) => {
    const types = (Array.isArray(j.jobType) ? j.jobType : [j.jobType]).map(str).join(" ").toLowerCase();
    return {
      id: `jobicy-${j.id}`,
      title: str(j.jobTitle),
      company: str(j.companyName),
      location: str(j.jobGeo) || "Télétravail",
      contract: types.includes("intern") ? "stage" : types.includes("contract") || types.includes("freelance") ? "freelance" : "cdi",
      salary: Number(j.salaryMin) > 0 ? `${Math.round(Number(j.salaryMin)).toLocaleString("fr-FR")} ${str(j.salaryCurrency) || "USD"} par an minimum` : null,
      url: https(str(j.url)),
      published: str(j.pubDate),
      source: "Jobicy",
    };
  });
}

const FT_CONTRACT: Record<string, string> = { CDI: "cdi", CDD: "cdd", MIS: "cdd", SAI: "cdd", LIB: "freelance" };

export function normalizeFranceTravail(data: Json): FeedJob[] {
  const jobs = Array.isArray(data.resultats) ? (data.resultats as Json[]) : [];
  return jobs.map((j) => {
    const id = str(j.id);
    const text = `${str(j.intitule)} ${str((j as { natureContrat?: string }).natureContrat)}`.toLowerCase();
    return {
      id: `ft-${id}`,
      title: str(j.intitule),
      company: str((j.entreprise as Json | undefined)?.nom),
      location: str((j.lieuTravail as Json | undefined)?.libelle),
      contract: /apprentissage|alternance|professionnalisation/.test(text) ? "alternance" : /stage/.test(text) ? "stage" : FT_CONTRACT[str(j.typeContrat)] ?? "autre",
      salary: str((j.salaire as Json | undefined)?.libelle) || null,
      url: https(str((j.origineOffre as Json | undefined)?.urlOrigine)) || `https://candidat.francetravail.fr/offres/recherche/detail/${encodeURIComponent(id)}`,
      published: str(j.dateCreation),
      source: "France Travail",
    };
  });
}

export function normalizeAdzuna(data: Json): FeedJob[] {
  const jobs = Array.isArray(data.results) ? (data.results as Json[]) : [];
  return jobs.map((j) => {
    const text = `${str(j.title)} ${str(j.contract_type)} ${str(j.contract_time)}`.toLowerCase();
    const min = Number(j.salary_min);
    return {
      id: `adzuna-${j.id}`,
      title: str(j.title).replace(/<[^>]+>/g, ""),
      company: str((j.company as Json | undefined)?.display_name),
      location: str((j.location as Json | undefined)?.display_name),
      contract: /altern|apprenti/.test(text) ? "alternance" : /stage|intern/.test(text) ? "stage" : /contract/.test(text) ? "cdd" : /permanent/.test(text) ? "cdi" : "autre",
      salary: Number.isFinite(min) && min > 0 ? `À partir de ${Math.round(min).toLocaleString("fr-FR")} € par an` : null,
      url: https(str(j.redirect_url)),
      published: str(j.created),
      source: "Adzuna",
    };
  });
}

/** Garde les offres valides, trie par date, retire les doublons (intitulé + entreprise) en gardant la plus récente. */
export function mergeJobs(lists: FeedJob[][], contrat: string, limit = 30): FeedJob[] {
  const seen = new Set<string>();
  return lists
    .flat()
    .filter((j) => j.title && j.url && (!contrat || j.contract === contrat))
    .sort((a, b) => (Date.parse(b.published) || 0) - (Date.parse(a.published) || 0))
    .filter((j) => {
      const k = `${j.title}|${j.company}`.toLowerCase();
      return seen.has(k) ? false : (seen.add(k), true);
    })
    .slice(0, limit);
}

async function getJson(url: string, init?: RequestInit): Promise<Json> {
  const res = await fetch(url, { ...init, signal: AbortSignal.timeout(6000), next: { revalidate: 3600 } });
  if (!res.ok) throw new Error(`${res.status}`);
  return (await res.json()) as Json;
}

async function franceTravail(what: string): Promise<FeedJob[]> {
  const id = process.env.FT_CLIENT_ID;
  const secret = process.env.FT_CLIENT_SECRET;
  if (!id || !secret) return [];
  const token = (await getJson(
    "https://entreprise.francetravail.fr/connexion/oauth2/access_token?realm=%2Fpartenaire",
    {
      method: "POST",
      headers: { "Content-Type": "application/x-www-form-urlencoded" },
      body: new URLSearchParams({ grant_type: "client_credentials", client_id: id, client_secret: secret, scope: "api_offresdemploiv2 o2dsoffre" }),
      next: { revalidate: 1200 },
    } as RequestInit,
  )).access_token as string;
  const qs = new URLSearchParams({ range: "0-29", ...(what ? { motsCles: what } : {}) });
  return normalizeFranceTravail(
    await getJson(`https://api.francetravail.io/partenaire/offresdemploi/v2/offres/search?${qs}`, {
      headers: { Authorization: `Bearer ${token}`, Accept: "application/json" },
    }),
  );
}

async function adzuna(what: string, where: string): Promise<FeedJob[]> {
  const id = process.env.ADZUNA_APP_ID;
  const key = process.env.ADZUNA_APP_KEY;
  if (!id || !key) return [];
  const qs = new URLSearchParams({ app_id: id, app_key: key, results_per_page: "30", what: what || "junior", ...(where ? { where } : {}) });
  return normalizeAdzuna(await getJson(`https://api.adzuna.com/v1/api/jobs/fr/search/1?${qs}`));
}

export async function fetchJobs(q: string, ville: string, contrat: string): Promise<{ jobs: FeedJob[]; sources: string[] }> {
  const word = { stage: "stage", alternance: "alternance" }[contrat] ?? "";
  const what = [q.trim(), word].filter(Boolean).join(" ");
  const tag = q.trim().split(/\s+/)[0]?.toLowerCase() ?? "";
  const tasks: [string, Promise<FeedJob[]>][] = [
    ["France Travail", franceTravail(what)],
    ["Adzuna", adzuna(what, ville)],
    ["Remotive", getJson(`https://remotive.com/api/remote-jobs?limit=30${q ? `&search=${encodeURIComponent(q)}` : ""}`).then(normalizeRemotive)],
    ["Jobicy", getJson(`https://jobicy.com/api/v2/remote-jobs?count=30${tag ? `&tag=${encodeURIComponent(tag)}` : ""}`).then(normalizeJobicy)],
  ];
  const settled = await Promise.allSettled(tasks.map(([, p]) => p));
  const lists = settled.map((s) => (s.status === "fulfilled" ? s.value : []));
  return { jobs: mergeJobs(lists, contrat), sources: tasks.filter((_, i) => lists[i].length > 0).map(([n]) => n) };
}
