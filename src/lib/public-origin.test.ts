import { describe, expect, it } from "vitest";
import { publicOrigin } from "./public-origin";

const h = (init: Record<string, string> = {}) => new Headers(init);
const internal = "http://localhost:10000";

describe("publicOrigin", () => {
  it("utilise l'URL configurée du site", () => {
    expect(publicOrigin(h(), internal, "https://smk-academy.onrender.com")).toBe("https://smk-academy.onrender.com");
  });
  it("ignore une URL configurée locale et prend l'hôte Render transmis par le proxy", () => {
    expect(publicOrigin(h({ "x-forwarded-host": "smk-academy.onrender.com" }), internal, "http://localhost:3000")).toBe(
      "https://smk-academy.onrender.com",
    );
  });
  it("refuse un hôte transmis arbitraire", () => {
    expect(publicOrigin(h({ "x-forwarded-host": "pirate.example" }), internal, undefined)).toBe(internal);
  });
  it("garde l'origine de la requête en développement", () => {
    expect(publicOrigin(h(), "http://localhost:3000", "http://localhost:3000")).toBe("http://localhost:3000");
  });
});
