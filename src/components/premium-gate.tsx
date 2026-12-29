import Link from "next/link";

/** Encadré affiché à la place d'un module réservé à SMK Premium (les modules de découverte restent offerts). */
export function PremiumGate({ courseSlug, compact = false }: { courseSlug: string; compact?: boolean }) {
  if (compact) {
    return (
      <p className="border-t border-line px-6 py-4 text-sm text-ink-2">
        <span aria-hidden="true">🔒 </span>3 leçons, des exercices corrigés et un quiz noté sur 20, inclus dans SMK
        Premium.{" "}
        <Link href="/tarifs" className="font-medium text-blue">
          Débloquer pour 14,99 € par an
        </Link>
      </p>
    );
  }
  return (
    <div className="mx-auto max-w-xl px-5 py-20 text-center">
      <p aria-hidden="true" className="text-4xl">
        🔒
      </p>
      <h1 className="t-2 mt-4">La suite est réservée à SMK Premium</h1>
      <p className="mt-3 text-lg text-ink-2">
        Chaque formation Premium commence par un module de découverte offert. Pour continuer, passez à Premium : les 55 formations en entier, dès
        14,99 € par an ou 2,99 € par mois, sans engagement.
      </p>
      <div className="mt-8 flex flex-col items-center gap-3 sm:flex-row sm:justify-center">
        <Link href="/tarifs" className="btn btn-primary">
          Voir les offres
        </Link>
        <Link href="/compte/abonnement" className="btn btn-secondary">
          J&apos;ai un code promo
        </Link>
      </div>
      <p className="mt-6 text-sm">
        <Link href={`/formations/${courseSlug}`} className="text-blue underline underline-offset-2">
          Retour au programme
        </Link>
      </p>
    </div>
  );
}
