import { describe, expect, it } from "vitest";
import { mergeJobs, normalizeAdzuna, normalizeFranceTravail, normalizeJobicy, normalizeRemotive } from "./job-feeds";

describe("normalisation des flux d'offres", () => {
  it("France Travail : alternance détectée, lien d'origine ou fiche publique", () => {
    const [j] = normalizeFranceTravail({
      resultats: [{ id: "123ABC", intitule: "Développeur web en alternance", entreprise: { nom: "ACME" },
        lieuTravail: { libelle: "75 - Paris" }, typeContrat: "CDD", dateCreation: "2026-12-20T10:00:00Z", salaire: {} }],
    });
    expect(j).toMatchObject({ contract: "alternance", company: "ACME", source: "France Travail" });
    expect(j.url).toBe("https://candidat.francetravail.fr/offres/recherche/detail/123ABC");
  });
  it("Remotive et Jobicy : stage et liens non https rejetés", () => {
    expect(normalizeRemotive({ jobs: [{ id: 1, title: "Data intern", job_type: "internship", url: "https://remotive.com/x" }] })[0].contract).toBe("stage");
    expect(normalizeJobicy({ jobs: [{ id: 2, jobTitle: "Dev", jobType: ["Full-Time"], url: "javascript:alert(1)" }] })[0].url).toBe("");
  });
  it("Adzuna : balises retirées, salaire lisible", () => {
    const [j] = normalizeAdzuna({ results: [{ id: 9, title: "<strong>Data</strong> analyst", salary_min: 32000, redirect_url: "https://www.adzuna.fr/x" }] });
    expect(j.title).toBe("Data analyst");
    expect(j.salary).toContain("32");
  });
  it("fusion : doublons retirés, filtre contrat, tri par date, offres sans lien écartées", () => {
    const a = { id: "1", title: "Dev", company: "A", location: "", contract: "cdi", salary: null, url: "https://a", published: "2026-12-01", source: "X" };
    const out = mergeJobs([[a, { ...a, id: "2", published: "2026-12-20" }, { ...a, id: "3", title: "Ops", published: "2026-12-10" }, { ...a, id: "4", title: "Z", url: "" }]], "cdi");
    expect(out.map((j) => j.id)).toEqual(["2", "3"]);
    expect(mergeJobs([[a]], "stage")).toEqual([]);
  });
});
