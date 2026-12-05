import { PageLoading } from "@/components/page-loading";

export default function Loading() {
  return (
    <div className="mx-auto max-w-6xl px-5 pt-12" role="status">
      <span className="sr-only">Chargement des formations…</span>

      <div aria-hidden="true" className="motion-safe:animate-pulse">
        <div className="h-10 w-48 rounded-lg bg-surface-2" />
        <div className="mt-4 h-5 w-full max-w-xl rounded bg-surface-2" />
        <div className="mt-8 h-[52px] rounded-full border border-line bg-surface" />

        <div className="mt-8 grid gap-5 sm:grid-cols-2 lg:grid-cols-3">
          {Array.from({ length: 6 }, (_, index) => (
            <div key={index} className="rounded-[var(--radius-xl)] bg-surface p-3">
              <div className="aspect-[16/9] rounded-[var(--radius-lg)] bg-surface-2" />
              <div className="mt-4 h-3 w-1/3 rounded bg-surface-2" />
              <div className="mt-3 h-5 w-3/4 rounded bg-surface-2" />
              <div className="mt-2 h-4 w-5/6 rounded bg-surface-2" />
              <div className="mb-1 mt-4 h-3 w-1/2 rounded bg-surface-2" />
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}
