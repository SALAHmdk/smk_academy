"use server";

import { cookies } from "next/headers";
import { revalidatePath } from "next/cache";
import { z } from "zod";
import { createClient, getCurrentUser } from "@/lib/supabase/server";
import type { FormState } from "@/app/actions/auth";
import { CONSENT_COOKIE } from "@/lib/consent";

const THEME_COOKIE = "smk-theme";

export async function setTheme(form: FormData): Promise<void> {
  const theme = z.enum(["auto", "light", "dark"]).catch("auto").parse(form.get("theme"));
  const store = await cookies();
  if (theme === "auto") store.delete(THEME_COOKIE);
  else store.set(THEME_COOKIE, theme, { path: "/", maxAge: 60 * 60 * 24 * 365, sameSite: "lax", secure: process.env.NODE_ENV === "production" });
  revalidatePath("/", "layout");
}

/**
 * Bandeau cookies, mémorisé 6 mois (durée recommandée par la CNIL) ; « reset » rouvre le bandeau.
 * « personnalise » : la seule catégorie facultative (mesure d'audience) est acceptée si sa case est cochée.
 */
export async function setConsent(form: FormData): Promise<void> {
  const raw = z.enum(["accepte", "refuse", "reset", "personnalise"]).catch("reset").parse(form.get("choix"));
  const choice = raw === "personnalise" ? (form.get("audience") === "on" ? "accepte" : "refuse") : raw;
  const store = await cookies();
  if (choice === "reset") store.delete(CONSENT_COOKIE);
  else store.set(CONSENT_COOKIE, choice, { path: "/", maxAge: 60 * 60 * 24 * 182, sameSite: "lax", secure: process.env.NODE_ENV === "production" });
  revalidatePath("/", "layout");
}

export async function updateProfile(_prev: FormState, form: FormData): Promise<FormState> {
  const user = await getCurrentUser();
  if (!user) return { error: "Session expirée : reconnectez-vous." };
  const parsed = z.string().trim().min(2, "Indiquez votre nom (2 caractères minimum)").max(120).safeParse(form.get("fullName"));
  if (!parsed.success) return { error: parsed.error.issues[0].message };

  const supabase = await createClient();
  // Seule la colonne full_name est modifiable par l'étudiant (privilège de colonne en base).
  const { error } = await supabase.from("profiles").update({ full_name: parsed.data }).eq("id", user.id);
  if (error) return { error: "Le nom n'a pas pu être enregistré. Réessayez." };
  revalidatePath("/", "layout");
  return { message: "Nom enregistré." };
}
