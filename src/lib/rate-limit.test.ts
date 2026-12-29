import { describe, expect, it } from "vitest";
import { authAllowed, clientIp, hit } from "./rate-limit";

describe("limiteur de tentatives", () => {
  it("bloque au-delà de la limite puis rouvre après la fenêtre", () => {
    const t = 1_000_000;
    for (let i = 0; i < 3; i++) expect(hit("k", 3, 1000, t)).toBe(true);
    expect(hit("k", 3, 1000, t + 10)).toBe(false);
    expect(hit("k", 3, 1000, t + 1001)).toBe(true);
  });

  it("limite 5 connexions par email en 15 minutes", () => {
    const results = Array.from({ length: 6 }, (_, i) => authAllowed("connexion", "a@b.fr", `10.0.0.${i}`));
    expect(results).toEqual([true, true, true, true, true, false]);
  });

  it("prend la dernière adresse de X-Forwarded-For", () => {
    expect(clientIp(new Headers({ "x-forwarded-for": "1.1.1.1, 2.2.2.2" }))).toBe("2.2.2.2");
  });
});
