import { describe, expect, it } from "vitest";
import { CAREERS, courseProgress } from "./careers";

const base = () => ({
  examPassed: new Set<string>(),
  quizzesByCourse: new Map([["c1", ["q1", "q2"]]]),
  passedQuizzes: new Set<string>(),
  started: new Set<string>(),
});

describe("courseProgress", () => {
  it("à acquérir sans activité", () => expect(courseProgress("c1", base())).toBe("a_acquerir"));
  it("en cours après inscription ou un quiz validé", () => {
    expect(courseProgress("c1", { ...base(), started: new Set(["c1"]) })).toBe("en_cours");
    expect(courseProgress("c1", { ...base(), passedQuizzes: new Set(["q1"]) })).toBe("en_cours");
  });
  it("acquise avec tous les quiz ou l'examen final", () => {
    expect(courseProgress("c1", { ...base(), passedQuizzes: new Set(["q1", "q2"]) })).toBe("acquise");
    expect(courseProgress("c1", { ...base(), examPassed: new Set(["c1"]) })).toBe("acquise");
  });
  it("métiers sans doublon de formation", () => {
    for (const c of CAREERS) expect(new Set(c.courses).size).toBe(c.courses.length);
  });
});
