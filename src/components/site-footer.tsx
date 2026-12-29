import Link from "next/link";
import { setConsent } from "@/app/actions/preferences";

export function SiteFooter() {
  return (
    <footer className="mt-24 bg-canvas">
      <div className="mx-auto max-w-5xl px-5 pb-32 pt-8 text-[13px] leading-relaxed text-ink-2 sm:pb-10">
        <p className="border-b border-line pb-4">
          Les attestations SMK Academy sont des attestations internes de réussite. Elles ne constituent pas des diplômes
          reconnus par l&apos;État.
        </p>
        <div className="flex flex-col gap-3 pt-4 sm:flex-row sm:items-center sm:justify-between">
          <p>Copyright © {new Date().getFullYear()} SMKTECH. Tous droits réservés.</p>
          <nav aria-label="Liens du pied de page" className="flex flex-wrap gap-x-4 gap-y-0">
            <Link href="/formations" className="inline-flex min-h-11 items-center hover:text-ink hover:underline">
              Formations
            </Link>
            <Link href="/emplois" className="inline-flex min-h-11 items-center hover:text-ink hover:underline">
              Emplois juniors
            </Link>
          <Link href="/tarifs" className="inline-flex min-h-11 items-center hover:text-ink hover:underline">
              Tarifs
            </Link>
            <Link href="/inscription" className="inline-flex min-h-11 items-center hover:text-ink hover:underline">
              Créer un compte
            </Link>
            <Link href="/connexion" className="inline-flex min-h-11 items-center hover:text-ink hover:underline">
              Connexion
            </Link>
            <Link href="/conditions" className="inline-flex min-h-11 items-center hover:text-ink hover:underline">
              Conditions générales
            </Link>
            <Link href="/confidentialite" className="inline-flex min-h-11 items-center hover:text-ink hover:underline">
              Confidentialité
            </Link>
            <form action={setConsent}>
              <button type="submit" name="choix" value="reset" className="inline-flex min-h-11 items-center hover:text-ink hover:underline">
                Gérer les cookies
              </button>
            </form>
          </nav>
        </div>
      </div>
    </footer>
  );
}
