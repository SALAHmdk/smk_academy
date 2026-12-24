// Import des formations du dépôt (content/build/*.json) dans Supabase, exécuté à la fin du build Render.
// Protégé par CONTENT_IMPORT_TOKEN (variable d'environnement du service, jamais exposée au navigateur).
// Sans jeton (build local) ou sur un aperçu de pull request, l'import est simplement ignoré.
import { readdir, readFile, writeFile } from "node:fs/promises";
import { existsSync } from "node:fs";
import path from "node:path";

const url = process.env.NEXT_PUBLIC_SUPABASE_URL;
const key = process.env.NEXT_PUBLIC_SUPABASE_PUBLISHABLE_KEY;
const token = process.env.CONTENT_IMPORT_TOKEN;
const dir = path.join(process.cwd(), "content", "build");

if (!token || !url || !key) {
  console.log("[contenu] CONTENT_IMPORT_TOKEN absent : import des formations ignoré.");
  process.exit(0);
}
// Aperçus : IS_PULL_REQUEST (Render) ou CONTEXT ≠ production (Netlify, ancien hébergeur).
const preview =
  process.env.IS_PULL_REQUEST === "true" || (process.env.CONTEXT && process.env.CONTEXT !== "production");
if (preview) {
  console.log("[contenu] aperçu de pull request : import réservé à la production.");
  process.exit(0);
}

// Un seul import par build, même si le script est appelé deux fois (postbuild + commande de build Render).
const marker = path.join(process.cwd(), ".next", ".content-imported");
if (existsSync(marker)) {
  console.log("[contenu] déjà importé pendant ce build : second lancement ignoré.");
  process.exit(0);
}

const files = (await readdir(dir)).filter((f) => f.endsWith(".json")).sort();
let failed = 0;
for (const file of files) {
  const payload = JSON.parse(await readFile(path.join(dir, file), "utf8"));
  const res = await fetch(`${url}/rest/v1/rpc/content_import_if_changed`, {
    method: "POST",
    headers: { apikey: key, Authorization: `Bearer ${key}`, "Content-Type": "application/json" },
    body: JSON.stringify({ p_token: token, p_payload: payload }),
  });
  const body = await res.text();
  if (res.ok) {
    console.log(`[contenu] ${JSON.parse(body)}`);
  } else {
    failed++;
    console.error(`[contenu] ÉCHEC ${file} (${res.status}) : ${body.slice(0, 500)}`);
  }
}
if (failed) {
  console.error(`[contenu] ${failed} formation(s) non importée(s).`);
  process.exit(1);
}
// .next est vidé par chaque « next build » : le marqueur ne vaut que pour ce build.
if (existsSync(path.dirname(marker))) await writeFile(marker, new Date().toISOString());
