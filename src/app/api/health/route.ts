// Vérification de disponibilité pour l'hébergeur (Render) : ne dépend ni de Supabase ni de la session,
// pour qu'une base en pause ou lente n'empêche pas un déploiement de se terminer.
export const dynamic = "force-dynamic";

export function GET() {
  return Response.json({ status: "ok" }, { headers: { "Cache-Control": "no-store" } });
}
