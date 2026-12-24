import { describe, expect, it } from "vitest";
import { coursesForJob } from "./jobs";

const courses = [
  { slug: "python-debutant", title: "Python pour débutants", topic: "Python" },
  { slug: "react", title: "React", topic: "React" },
  { slug: "r-debutant", title: "R pour débutants", topic: "R" },
  { slug: "excel", title: "Excel", topic: "Excel" },
  { slug: "machine-learning", title: "Machine Learning", topic: "Machine Learning" },
];

describe("coursesForJob", () => {
  it("relie une offre aux formations utiles", () => {
    const r = coursesForJob({ title: "Junior Python Developer (m/w/d)", tags: ["React", "SQL"] }, courses);
    expect(r.map((c) => c.slug)).toEqual(["python-debutant", "react"]);
  });
  it("n'invente pas de lien sur une lettre isolée", () => {
    expect(coursesForJob({ title: "Werkstudent Marketing", tags: ["Research"] }, courses)).toEqual([]);
  });
  it("reconnaît un sujet en plusieurs mots", () => {
    expect(coursesForJob({ title: "Intern Machine Learning", tags: [] }, courses)[0].slug).toBe("machine-learning");
  });
});
