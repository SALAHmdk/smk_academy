import type { Metadata } from "next";
import { pageMetadata } from "@/lib/seo";
import { notFound } from "next/navigation";
import { formatDate } from "@/lib/format";
import { formatDuration, formatScore, LEVEL_LABEL, type Level } from "@/lib/learning";
import { createClient } from "@/lib/supabase/server";

export const metadata: Metadata = pageMetadata({ title: "Vérifier une attestation", description: "Vérifiez l'authenticité d'une attestation de réussite SMK Academy grâce à son code unique.", index: false });

type Props = { params: Promise<{ code: string }> };
type Cert = { name: string; course: string; level: Level; duration_minutes: number; date: string; score_20: number; code: string };

export default async function CertificatePage({ params }: Props) {
  const { code } = await params;
  if (!/^[A-Za-z0-9]{10}$/.test(code)) notFound();
  const supabase = await createClient();
  const { data } = await supabase.rpc("verify_certificate", { p_code: code });
  const c = data as Cert | null;
  if (!c) notFound();

  return (
    <div className="mx-auto max-w-3xl px-5 pt-10">
      <article className="surface p-8 text-center sm:p-14">
        <p className="eyebrow">SMK Academy · SMKTECH</p>
        <h1 className="t-1 mt-3">Attestation de réussite</h1>
        <p className="mt-8 text-ink-2">Décernée à</p>
        <p className="mt-1 text-[32px] font-bold tracking-tight">{c.name}</p>
        <p className="mt-6 text-ink-2">pour la réussite de l&apos;examen final de la formation</p>
        <p className="mt-1 text-2xl font-semibold">{c.course}</p>
        <p className="mt-4 text-ink-2">
          Niveau {LEVEL_LABEL[c.level]?.toLowerCase()}, environ {formatDuration(c.duration_minutes)} de formation · note{" "}
          {formatScore(Number(c.score_20))}/20 · le {formatDate(c.date)}
        </p>
        <p className="mt-10 text-[13px] text-ink-3">
          Code de vérification : <strong>{c.code}</strong>. Cette page fait foi : toute personne disposant de ce lien
          peut vérifier l&apos;attestation. Attestation de suivi délivrée par SMK Academy ; elle ne constitue pas un
          diplôme ni une certification reconnue par l&apos;État.
        </p>
      </article>
    </div>
  );
}
