import { describe, expect, it } from "vitest";
import { highlightSegments, keywords, matchFaq, normalize, plainExcerpt } from "./assistant";

describe("assistant", () => {
  it("normalise accents et ponctuation", () => {
    expect(normalize("Résilier l'abonnement ?")).toBe("resilier l abonnement");
  });
  it("retire les mots vides", () => {
    expect(keywords("Comment je peux résilier mon abonnement")).toEqual(["resilier", "abonnement"]);
  });
  it("trouve la bonne réponse du site", () => {
    expect(matchFaq("combien ça coûte premium ?")[0].id).toBe("prix");
    expect(matchFaq("j'ai un code promo")[0].id).toBe("code-promo");
    expect(matchFaq("comment résilier")[0].id).toBe("resiliation");
    expect(matchFaq("mot de passe oublié")[0].id).toBe("mot-de-passe");
  });
  it("ne répond rien quand rien ne correspond", () => {
    expect(matchFaq("photosynthèse des plantes")).toEqual([]);
  });
  it("découpe les passages surlignés sans HTML", () => {
    expect(highlightSegments("une [[boucle]] for <b>")).toEqual([
      { text: "une ", strong: false },
      { text: "boucle", strong: true },
      { text: " for <b>", strong: false },
    ]);
  });
  it("nettoie le Markdown d'un extrait", () => {
    expect(plainExcerpt("## Titre\n```python\nprint(1)\n```")).toBe("Titre print(1)");
  });
});
