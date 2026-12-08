"use server";

import { z } from "zod";
import { matchFaq, plainExcerpt, type FaqEntry } from "@/lib/assistant";
import { createClient } from "@/lib/supabase/server";

export type AssistantCourse = { slug: string; title: string; subtitle: string; is_premium: boolean };
export type AssistantLesson = {
  course_slug: string;
  course_title: string;
  module: number;
  lesson_slug: string;
  lesson_title: string;
  summary: string;
  accessible: boolean;
  excerpt: string | null;
};
export type AssistantAnswer = {
  question: string;
  faq: FaqEntry[];
  courses: AssistantCourse[];
  lessons: AssistantLesson[];
  loggedIn: boolean;
  error?: string;
};

const question = z.string().trim().min(2, "Posez une question d'au moins 2 caractères.").max(200, "Question trop longue (200 caractères au plus).");

/** Recherche dans les formations (base) et dans les réponses sur le site. Aucun modèle d'IA. */
export async function askAssistant(raw: string): Promise<AssistantAnswer> {
  const parsed = question.safeParse(raw);
  if (!parsed.success) {
    return { question: String(raw ?? ""), faq: [], courses: [], lessons: [], loggedIn: false, error: parsed.error.issues[0].message };
  }
  const q = parsed.data;
  const supabase = await createClient();
  const [{ data: claims }, { data, error }] = await Promise.all([
    supabase.auth.getClaims(),
    supabase.rpc("assistant_search", { p_query: q }),
  ]);
  const loggedIn = Boolean(claims?.claims?.sub);
  if (error) {
    return { question: q, faq: matchFaq(q), courses: [], lessons: [], loggedIn, error: "La recherche dans les formations est momentanément indisponible." };
  }
  const result = (data ?? {}) as { courses?: AssistantCourse[]; lessons?: AssistantLesson[] };
  return {
    question: q,
    faq: matchFaq(q),
    courses: (result.courses ?? []).map(({ slug, title, subtitle, is_premium }) => ({ slug, title, subtitle, is_premium })),
    lessons: (result.lessons ?? []).map((l) => ({ ...l, excerpt: l.excerpt ? plainExcerpt(l.excerpt) : null })),
    loggedIn,
  };
}
