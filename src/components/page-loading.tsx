import { Spinner } from "./pending";

/** Écran affiché pendant le chargement d'une page (fichiers loading.tsx). */
export function PageLoading({ label = "Chargement…" }: { label?: string }) {
  return (
    <div className="mx-auto flex min-h-[50vh] w-full max-w-5xl flex-col items-center justify-center gap-4 px-5" role="status" aria-live="polite">
      <Spinner className="spinner-lg text-blue" />
      <p className="text-[17px] text-ink-2">{label}</p>
    </div>
  );
}
