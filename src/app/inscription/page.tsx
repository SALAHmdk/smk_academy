import type { Metadata } from "next";
import { pageMetadata } from "@/lib/seo";
import Link from "next/link";
import { redirect } from "next/navigation";
import { AuthShell } from "@/components/auth-shell";
import { SignUpForm } from "@/components/auth-forms";
import { safeNextPath } from "@/lib/learning";
import { getCurrentUser } from "@/lib/supabase/server";

export const metadata: Metadata = pageMetadata({ title: "Créer un compte gratuit", description: "Créez votre compte SMK Academy gratuitement en une minute et suivez les premiers modules de chaque formation, sans carte bancaire.", path: "/inscription" });

type Props = { searchParams: Promise<{ suite?: string }> };

export default async function SignUpPage({ searchParams }: Props) {
  const next = safeNextPath((await searchParams).suite);
  if (await getCurrentUser()) redirect(next);

  return (
    <AuthShell
      title="Créer votre compte"
      subtitle="Gratuit, sans carte bancaire. Votre progression est enregistrée sur tous vos appareils."
      footer={
        <>
          Déjà inscrit ?{" "}
          <Link href={`/connexion?suite=${encodeURIComponent(next)}`} className="font-medium text-blue">
            Se connecter
          </Link>
        </>
      }
    >
      <SignUpForm next={next} />
    </AuthShell>
  );
}
