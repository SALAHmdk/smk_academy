import Link from "next/link";
import { setConsent } from "@/app/actions/preferences";
import { getConsent } from "@/lib/consent";

// Règle CNIL : refuser doit être aussi simple et visible qu'accepter → même style, même taille, côte à côte.
function ChoiceButtons() {
  return (
    <form action={setConsent} className="mt-4 grid grid-cols-2 gap-3">
      <button type="submit" name="choix" value="refuse" className="btn btn-secondary">
        Tout refuser
      </button>
      <button type="submit" name="choix" value="accepte" className="btn btn-secondary">
        Tout accepter
      </button>
    </form>
  );
}

/** Bandeau affiché tant que l'utilisateur n'a pas fait de choix. */
export async function CookieBanner() {
  if (await getConsent()) return null;
  return (
    <section
      aria-label="Gestion des cookies"
      className="glass fixed inset-x-3 bottom-[calc(84px+env(safe-area-inset-bottom))] z-50 mx-auto max-w-xl rounded-2xl p-5 shadow-lg sm:bottom-5"
    >
      <h2 className="font-semibold">Cookies</h2>
      <p className="mt-1 text-[0.95rem] text-ink-2">
        Nous utilisons uniquement les cookies nécessaires au fonctionnement du site (connexion, thème). Aucun cookie de
        mesure d&apos;audience ou de publicité n&apos;est déposé sans votre accord. Vous pouvez changer d&apos;avis à
        tout moment via « Gérer les cookies » en bas de page.{" "}
        <Link href="/confidentialite#cookies" className="text-blue underline">
          En savoir plus
        </Link>
      </p>
      <ChoiceButtons />
    </section>
  );
}

/** Choix actuel et boutons pour le modifier (page Politique de confidentialité). */
export async function ConsentControls() {
  const consent = await getConsent();
  const label = consent === "accepte" ? "acceptés" : consent === "refuse" ? "refusés" : "pas encore choisis";
  return (
    <div>
      <p className="mt-3 text-[0.95rem]">
        Cookies facultatifs : <strong>{label}</strong>.
      </p>
      <ChoiceButtons />
    </div>
  );
}
