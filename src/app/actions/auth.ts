"use server";

import { headers } from "next/headers";
import { redirect } from "next/navigation";
import { z } from "zod";
import { env } from "@/lib/env";
import { authAllowed, clientIp } from "@/lib/rate-limit";
import { safeNextPath } from "@/lib/learning";
import { createClient } from "@/lib/supabase/server";

export type FormState = { error?: string; message?: string; fields?: Record<string, string>; fieldErrors?: Record<string, string> };

/** Première erreur de chaque champ, affichée sous le champ concerné. */
function fieldErrors(error: z.ZodError): Record<string, string> {
  const out: Record<string, string> = {};
  for (const issue of error.issues) out[String(issue.path[0] ?? "form")] ??= issue.message;
  return out;
}

/** Champ piège rempli : envoi d'un robot. */
const isBot = (form: FormData) => Boolean(String(form.get("site_web") ?? "").trim());

const email = z.email("Saisissez une adresse e-mail valide, par exemple nom@exemple.fr.").max(254).transform((v) => v.trim().toLowerCase());
const password = z
  .string()
  .min(8, "Le mot de passe doit contenir au moins 8 caractères")
  .max(72, "Le mot de passe est trop long (72 caractères maximum)");

const signUpSchema = z.object({
  fullName: z.string().trim().min(2, "Indiquez votre nom (2 caractères minimum)").max(120),
  email,
  password,
  terms: z.literal("on", { error: "Cochez cette case pour accepter les conditions générales." }),
});

/**
 * Origine publique du site pour les liens envoyés par email.
 * Priorité à l'en-tête Origin de la requête (fonctionne aussi sur les aperçus de pull request) ;
 * Supabase n'accepte de toute façon que les URL déclarées dans « Redirect URLs ».
 */
async function siteOrigin(): Promise<string> {
  const origin = (await headers()).get("origin");
  if (origin && /^https?:\/\/[a-z0-9.-]+(:\d+)?$/i.test(origin)) return origin;
  return env.siteUrl;
}

const TOO_MANY = "Trop de tentatives. Patientez quelques minutes avant de réessayer.";

async function allowed(action: Parameters<typeof authAllowed>[0], email: string): Promise<boolean> {
  return authAllowed(action, email, clientIp(await headers()));
}

function translateAuthError(message: string): string {
  const m = message.toLowerCase();
  if (m.includes("invalid login credentials")) return "Email ou mot de passe incorrect.";
  if (m.includes("email not confirmed"))
    return "Confirmez d'abord votre adresse : ouvrez le lien reçu par email.";
  if (m.includes("already registered") || m.includes("already exists"))
    return "Un compte existe déjà avec cette adresse. Connectez-vous ou réinitialisez votre mot de passe.";
  if (m.includes("rate limit") || m.includes("too many"))
    return "Trop de tentatives. Patientez quelques minutes avant de réessayer.";
  if (m.includes("weak") || m.includes("pwned"))
    return "Ce mot de passe est trop faible ou a déjà fuité. Choisissez-en un autre.";
  return "L'opération n'a pas abouti. Réessayez dans un instant.";
}

export async function signUp(_prev: FormState, form: FormData): Promise<FormState> {
  const parsed = signUpSchema.safeParse({
    fullName: form.get("fullName"),
    email: form.get("email"),
    password: form.get("password"),
    terms: form.get("terms"),
  });
  const fields = { fullName: String(form.get("fullName") ?? ""), email: String(form.get("email") ?? "") };
  if (isBot(form)) return { message: "Compte créé. Un email de confirmation vous a été envoyé." };
  if (!parsed.success) return { error: "Corrigez les champs signalés.", fields, fieldErrors: fieldErrors(parsed.error) };
  if (!(await allowed("inscription", parsed.data.email))) return { error: TOO_MANY, fields };

  const next = safeNextPath(form.get("suite"));
  const supabase = await createClient();
  const { data, error } = await supabase.auth.signUp({
    email: parsed.data.email,
    password: parsed.data.password,
    options: {
      data: { full_name: parsed.data.fullName },
      emailRedirectTo: `${await siteOrigin()}/auth/confirm?suite=${encodeURIComponent(next)}`,
    },
  });
  if (error) return { error: translateAuthError(error.message), fields };

  // Confirmation d'email désactivée côté Supabase : la session existe déjà.
  if (data.session) redirect(next);

  return {
    message: `Compte créé. Un email de confirmation a été envoyé à ${parsed.data.email} : cliquez sur le lien pour activer votre compte.`,
  };
}

const signInSchema = z.object({ email, password: z.string().min(1, "Saisissez votre mot de passe").max(72) });

export async function signIn(_prev: FormState, form: FormData): Promise<FormState> {
  const parsed = signInSchema.safeParse({ email: form.get("email"), password: form.get("password") });
  const fields = { email: String(form.get("email") ?? "") };
  if (isBot(form)) return { error: "Email ou mot de passe incorrect.", fields };
  if (!parsed.success) return { error: "Corrigez les champs signalés.", fields, fieldErrors: fieldErrors(parsed.error) };
  if (!(await allowed("connexion", parsed.data.email))) return { error: TOO_MANY, fields };

  const supabase = await createClient();
  const { error } = await supabase.auth.signInWithPassword(parsed.data);
  if (error) return { error: translateAuthError(error.message), fields };

  const next = safeNextPath(form.get("suite"));
  // Compte protégé par la double authentification : code TOTP obligatoire avant d'aller plus loin.
  const { data: aal } = await supabase.auth.mfa.getAuthenticatorAssuranceLevel();
  if (aal?.nextLevel === "aal2" && aal.currentLevel !== "aal2") {
    redirect(`/connexion/verification?suite=${encodeURIComponent(next)}`);
  }
  redirect(next);
}

export async function signOut(): Promise<void> {
  const supabase = await createClient();
  await supabase.auth.signOut();
  redirect("/");
}

export async function requestPasswordReset(_prev: FormState, form: FormData): Promise<FormState> {
  const ok = { message: "Si un compte existe pour cette adresse, un lien de réinitialisation vient d'être envoyé." };
  if (isBot(form)) return ok;
  const parsed = email.safeParse(form.get("email"));
  if (!parsed.success) return { fieldErrors: { email: "Saisissez une adresse e-mail valide, par exemple nom@exemple.fr." } };
  if (!(await allowed("reinitialisation", parsed.data))) return { error: TOO_MANY };

  const supabase = await createClient();
  await supabase.auth.resetPasswordForEmail(parsed.data, {
    redirectTo: `${await siteOrigin()}/auth/confirm?suite=/compte/nouveau-mot-de-passe`,
  });
  // Réponse identique que le compte existe ou non (pas d'énumération des comptes).
  return ok;
}

export async function updatePassword(_prev: FormState, form: FormData): Promise<FormState> {
  const parsed = z
    .object({ password, confirm: z.string() })
    .refine((v) => v.password === v.confirm, { message: "Les deux mots de passe ne correspondent pas.", path: ["confirm"] })
    .safeParse({ password: form.get("password"), confirm: form.get("confirm") });
  if (!parsed.success) return { fieldErrors: fieldErrors(parsed.error) };

  const supabase = await createClient();
  const { error } = await supabase.auth.updateUser({ password: parsed.data.password });
  if (error) return { error: translateAuthError(error.message) };
  redirect("/tableau-de-bord?mdp=ok");
}
