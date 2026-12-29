import type { Metadata } from "next";
import Link from "next/link";

export const metadata: Metadata = { title: "Page introuvable", robots: { index: false } };

const LINKS = [
  { href: "/formations", label: "Formations", text: "Le catalogue complet" },
  { href: "/tarifs", label: "Tarifs", text: "SMK Free et Premium" },
  { href: "/emplois", label: "Emplois juniors", text: "Offres du jour" },
];

export default function NotFound() {
  return (
    <div className="mx-auto max-w-xl px-5 pt-24 text-center">
      <p className="font-semibold text-blue">Erreur 404</p>
      <h1 className="t-1 mt-2">Cette page n&apos;existe pas</h1>
      <p className="mt-4 text-lg text-ink-2">Le lien est peut-être incorrect, ou la page a été déplacée.</p>
      <Link href="/" className="btn btn-primary mt-8">
        Revenir à l&apos;accueil
      </Link>
      <ul className="mt-10 grid gap-3 text-left sm:grid-cols-3">
        {LINKS.map((l) => (
          <li key={l.href}>
            <Link href={l.href} className="block min-h-11 rounded-[var(--radius-lg)] bg-surface p-4 hover:underline">
              <span className="font-semibold text-blue">{l.label}</span>
              <span className="mt-1 block text-[0.95rem] text-ink-2">{l.text}</span>
            </Link>
          </li>
        ))}
      </ul>
    </div>
  );
}
