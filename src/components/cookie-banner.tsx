import Link from "next/link";
import { setConsent } from "@/app/actions/preferences";
import { SubmitButton } from "@/components/pending";
import { getConsent } from "@/lib/consent";

// Règle CNIL : refuser doit être aussi simple et visible qu'accepter → même style, même taille, côte à côte.
function ChoiceButtons({ audience }: { audience: boolean }) {
  return (
    <>
      <div className="mt-4 grid grid-cols-2 gap-3">
        {(["refuse", "accepte"] as const).map((choix) => (
          <form key={choix} action={setConsent} className="contents">
            <input type="hidden" name="choix" value={choix} />
            <SubmitButton className="btn btn-secondary w-full" pendingLabel="Enregistrement…">
              {choix === "refuse" ? "Tout refuser" : "Tout accepter"}
            </SubmitButton>
          </form>
        ))}
      </div>
      <details className="mt-3">
        <summary className="inline-flex min-h-11 cursor-pointer items-center text-[0.95rem] font-medium text-blue">
          Personnaliser mes choix
        </summary>
        <form action={setConsent} className="mt-2 space-y-3">
          <label className="flex items-start gap-3 text-[0.95rem]">
            <input type="checkbox" checked disabled className="mt-0.5 size-6 shrink-0 accent-[var(--smk-blue)]" />
            <span>
              <strong>Cookies nécessaires</strong> (toujours actifs) : connexion à votre compte, thème d&apos;affichage
              et mémorisation de ce choix.
            </span>
          </label>
          <label className="flex items-start gap-3 text-[0.95rem]">
            <input type="checkbox" name="audience" defaultChecked={audience} className="mt-0.5 size-6 shrink-0 accent-[var(--smk-blue)]" />
            <span>
              <strong>Mesure d&apos;audience</strong> : statistiques de visite anonymes pour améliorer le site. Aucune
              publicité, aucune revente.
            </span>
          </label>
          <input type="hidden" name="choix" value="personnalise" />
          <SubmitButton className="btn btn-secondary w-full" pendingLabel="Enregistrement…">
            Enregistrer mes choix
          </SubmitButton>
        </form>
      </details>
    </>
  );
}

/** Bandeau affiché tant que l'utilisateur n'a pas fait de choix. */
export async function CookieBanner() {
  if (await getConsent()) return null;
  return (
    <section
      aria-label="Gestion des cookies"
      className="glass fixed inset-x-3 bottom-[calc(84px+env(safe-area-inset-bottom))] z-[60] mx-auto max-h-[calc(100dvh-120px)] max-w-xl overflow-y-auto rounded-2xl p-5 shadow-lg sm:bottom-5"
    >
      <h2 className="font-semibold">Cookies</h2>
      <p className="mt-1 text-[0.95rem] text-ink-2">
        Les cookies nécessaires (connexion, thème) sont toujours actifs. La mesure d&apos;audience n&apos;est activée
        qu&apos;avec votre accord. Vous pouvez changer d&apos;avis à tout moment via « Gérer les cookies » en bas de
        page.{" "}
        <Link href="/confidentialite#cookies" className="text-blue underline">
          En savoir plus
        </Link>
      </p>
      <ChoiceButtons audience={false} />
    </section>
  );
}

/** Choix actuel et boutons pour le modifier (page Politique de confidentialité). */
export async function ConsentControls() {
  const consent = await getConsent();
  const label = consent === "accepte" ? "acceptée" : consent === "refuse" ? "refusée" : "pas encore choisie";
  return (
    <div>
      <p className="mt-3 text-[0.95rem]">
        Mesure d&apos;audience : <strong>{label}</strong>.
      </p>
      <ChoiceButtons audience={consent === "accepte"} />
    </div>
  );
}
