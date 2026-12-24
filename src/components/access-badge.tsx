/** Badge Gratuit / Premium : cartes du catalogue, page formation, modules. */
export function AccessBadge({ premium }: { premium: boolean }) {
  return premium ? (
    <span className="rounded-full bg-ink px-2.5 py-0.5 font-semibold text-canvas">Premium</span>
  ) : (
    <span className="rounded-full bg-blue-soft px-2.5 py-0.5 font-semibold text-blue">Gratuit</span>
  );
}
