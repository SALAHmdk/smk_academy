"use client";

import { usePathname, useSearchParams } from "next/navigation";
import { useEffect, useState } from "react";

/**
 * Barre de progression en haut de l'écran pendant un changement de page : elle apparaît dès le clic
 * sur un lien interne ou l'envoi d'un formulaire GET (recherche), et disparaît quand la nouvelle page
 * est affichée.
 */
export function NavigationProgress() {
  const pathname = usePathname();
  const searchParams = useSearchParams();
  const currentKey = `${pathname}?${searchParams.toString()}`;
  // Adresse affichée au moment du clic : la barre reste visible tant que cette adresse est affichée,
  // et disparaît d'elle-même dès que la nouvelle page la remplace.
  const [startedFrom, setStartedFrom] = useState<string | null>(null);
  const active = startedFrom === currentKey;
  const setActive = (on: boolean) =>
    setStartedFrom(on ? `${window.location.pathname}?${new URLSearchParams(window.location.search).toString()}` : null);

  useEffect(() => {
    const start = () =>
      setStartedFrom(`${window.location.pathname}?${new URLSearchParams(window.location.search).toString()}`);
    const sameDestination = (url: URL) =>
      url.pathname === window.location.pathname && url.search === window.location.search;

    const onClick = (event: MouseEvent) => {
      if (event.defaultPrevented || event.button !== 0 || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
      const link = (event.target as Element | null)?.closest?.("a");
      if (!link || link.target === "_blank" || link.hasAttribute("download")) return;
      const url = new URL(link.href, window.location.href);
      if (url.origin !== window.location.origin || sameDestination(url)) return;
      start();
    };
    const onSubmit = (event: SubmitEvent) => {
      const form = event.target as HTMLFormElement;
      if (event.defaultPrevented || form.method.toLowerCase() !== "get") return;
      start();
    };
    document.addEventListener("click", onClick);
    document.addEventListener("submit", onSubmit);
    return () => {
      document.removeEventListener("click", onClick);
      document.removeEventListener("submit", onSubmit);
    };
  }, []);

  // Garde-fou : ne jamais laisser la barre affichée indéfiniment.
  useEffect(() => {
    if (!active) return;
    const timer = window.setTimeout(() => setActive(false), 15000);
    return () => window.clearTimeout(timer);
  }, [active]);

  return (
    <div className="nav-progress" data-active={active} role="progressbar" aria-hidden={!active} aria-label="Chargement de la page">
      <span />
    </div>
  );
}
