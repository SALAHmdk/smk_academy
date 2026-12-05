"use client";

import { useFormStatus } from "react-dom";
import type { ReactNode } from "react";

/** Petit cercle animé, hérite de la couleur du texte. */
export function Spinner({ className = "" }: { className?: string }) {
  return <span aria-hidden="true" className={`spinner ${className}`} />;
}

/** Contenu d'un bouton pendant une action : cercle animé + libellé explicite. */
export function PendingLabel({ pending, idle, busy }: { pending: boolean; idle: ReactNode; busy: ReactNode }) {
  return pending ? (
    <>
      <Spinner />
      <span>{busy}</span>
    </>
  ) : (
    <>{idle}</>
  );
}

/**
 * Bouton d'envoi pour les formulaires à action serveur sans état (inscription à une formation,
 * leçon terminée, déconnexion, admin…) : il se désactive, affiche un cercle animé et un libellé
 * « en cours » dès le clic, jusqu'à la réponse du serveur.
 */
export function SubmitButton({
  children,
  pendingLabel = "Un instant…",
  className = "btn btn-primary",
}: {
  children: ReactNode;
  pendingLabel?: ReactNode;
  className?: string;
}) {
  const { pending } = useFormStatus();
  return (
    <button type="submit" className={className} disabled={pending} aria-busy={pending}>
      <PendingLabel pending={pending} idle={children} busy={pendingLabel} />
    </button>
  );
}
