"use server";

import { revalidatePath } from "next/cache";
import { redirect } from "next/navigation";
import { z } from "zod";
import { APPLICATION_STATUS } from "@/lib/jobs";
import { createClient, getCurrentUser } from "@/lib/supabase/server";


const schema = z.object({
  id: z.uuid().nullable(),
  title: z.string().trim().min(1, "Indiquez l'intitulé du poste.").max(200),
  company: z.string().trim().max(200),
  url: z.union([z.literal(""), z.url({ protocol: /^https?$/ }).max(500)]),
  status: z.enum(Object.keys(APPLICATION_STATUS) as [keyof typeof APPLICATION_STATUS]),
  notes: z.string().max(2000),
});

export type ApplicationState = { error?: string; message?: string };

export async function saveApplication(_prev: ApplicationState, form: FormData): Promise<ApplicationState> {
  if (!(await getCurrentUser())) redirect("/connexion?suite=/emplois/candidatures");
  const parsed = schema.safeParse({
    id: form.get("id") || null,
    title: form.get("title") ?? "",
    company: form.get("company") ?? "",
    url: form.get("url") ?? "",
    status: form.get("status") ?? "a_postuler",
    notes: form.get("notes") ?? "",
  });
  if (!parsed.success) return { error: parsed.error.issues[0]?.message ?? "Formulaire invalide." };
  const d = parsed.data;
  const supabase = await createClient();
  // Premium et limite vérifiés par la base (save_job_application).
  const { error } = await supabase.rpc("save_job_application", {
    p_id: d.id as string, p_title: d.title, p_company: d.company, p_url: d.url, p_status: d.status, p_notes: d.notes,
  });
  if (error) {
    if (error.code === "42501") return { error: "Le suivi des candidatures est inclus dans SMK Premium." };
    if (error.code === "54000") return { error: "Vous avez atteint 300 candidatures enregistrées." };
    return { error: "L'enregistrement a échoué. Réessayez." };
  }
  revalidatePath("/emplois/candidatures");
  return { message: "Candidature enregistrée." };
}

export async function deleteApplication(form: FormData): Promise<void> {
  const id = z.uuid().safeParse(form.get("id"));
  if (!id.success || !(await getCurrentUser())) return;
  const supabase = await createClient();
  await supabase.rpc("delete_job_application", { p_id: id.data });
  revalidatePath("/emplois/candidatures");
}
