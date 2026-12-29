import type { Metadata } from "next";
import { pageMetadata } from "@/lib/seo";
import { AuthShell } from "@/components/auth-shell";
import { NewPasswordForm } from "@/components/auth-forms";

export const metadata: Metadata = pageMetadata({ title: "Nouveau mot de passe", description: "Choisissez un nouveau mot de passe pour votre compte SMK Academy.", index: false });

export default function NewPasswordPage() {
  return (
    <AuthShell title="Choisissez un nouveau mot de passe">
      <NewPasswordForm />
    </AuthShell>
  );
}
