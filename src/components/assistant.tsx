"use client";

import Link from "next/link";
import { useEffect, useRef, useState, useTransition } from "react";
import { askAssistant, type AssistantAnswer } from "@/app/actions/assistant";
import { highlightSegments } from "@/lib/assistant";
import { Spinner } from "./pending";

const SUGGESTIONS = ["Comment fonctionne une boucle for ?", "Combien coûte Premium ?", "Par quelle formation commencer ?"];

type Message = { role: "user"; text: string } | { role: "assistant"; answer: AssistantAnswer };

function AnswerView({ answer, onNavigate }: { answer: AssistantAnswer; onNavigate: () => void }) {
  const empty = !answer.faq.length && !answer.courses.length && !answer.lessons.length;
  return (
    <div className="grid gap-3 text-[15px]">
      {answer.error && <p className="text-red">{answer.error}</p>}
      {empty && !answer.error && (
        <p>
          Je n&apos;ai rien trouvé dans les formations pour « {answer.question} ». Essayez avec un mot-clé plus simple
          (par exemple « boucle », « jointure », « Docker »), ou parcourez le{" "}
          <Link href="/formations" onClick={onNavigate} className="text-blue underline underline-offset-2">
            catalogue
          </Link>
          .
        </p>
      )}

      {answer.faq.map((f) => (
        <div key={f.id} className="rounded-2xl bg-surface-2 p-3">
          <p className="font-semibold">{f.question}</p>
          <p className="mt-1 text-ink-2">{f.answer}</p>
          {f.href && (
            <Link href={f.href} onClick={onNavigate} className="mt-1 inline-block font-medium text-blue">
              {f.linkLabel ?? "En savoir plus"} →
            </Link>
          )}
        </div>
      ))}

      {answer.lessons.length > 0 && (
        <div>
          <p className="font-semibold">Dans les leçons</p>
          <ul className="mt-1 grid gap-2">
            {answer.lessons.map((l) => (
              <li key={`${l.course_slug}/${l.module}/${l.lesson_slug}`} className="rounded-2xl border border-line p-3">
                <Link
                  href={`/formations/${l.course_slug}/${l.module}/${l.lesson_slug}`}
                  onClick={onNavigate}
                  className="font-medium text-blue"
                >
                  {l.lesson_title}
                </Link>
                <p className="text-[13px] text-ink-3">
                  {l.course_title} · module {l.module}
                </p>
                {l.excerpt ? (
                  <p className="mt-1 text-ink-2">
                    …
                    {highlightSegments(l.excerpt).map((s, i) =>
                      s.strong ? (
                        <mark key={i} className="rounded bg-blue-soft px-0.5 text-ink">
                          {s.text}
                        </mark>
                      ) : (
                        <span key={i}>{s.text}</span>
                      ),
                    )}
                    …
                  </p>
                ) : (
                  <p className="mt-1 text-ink-2">
                    {l.summary}{" "}
                    <span className="text-[13px] text-ink-3">
                      {answer.loggedIn ? "(leçon Premium)" : "(connectez-vous pour lire l'extrait)"}
                    </span>
                  </p>
                )}
              </li>
            ))}
          </ul>
        </div>
      )}

      {answer.courses.length > 0 && (
        <div>
          <p className="font-semibold">Formations liées</p>
          <ul className="mt-1 grid gap-1">
            {answer.courses.map((c) => (
              <li key={c.slug}>
                <Link href={`/formations/${c.slug}`} onClick={onNavigate} className="text-blue underline underline-offset-2">
                  {c.title}
                </Link>{" "}
                <span className="text-[13px] text-ink-3">{c.is_premium ? "· découverte offerte" : "· gratuite"}</span>
              </li>
            ))}
          </ul>
        </div>
      )}
    </div>
  );
}

/**
 * Assistant de recherche flottant : cherche dans les 55 formations et dans les réponses sur le site.
 * Il ne génère aucun texte : il montre des passages existants et des liens.
 */
export function Assistant() {
  const [open, setOpen] = useState(false);
  const [messages, setMessages] = useState<Message[]>([]);
  const [input, setInput] = useState("");
  const [pending, startTransition] = useTransition();
  const listRef = useRef<HTMLDivElement>(null);
  const inputRef = useRef<HTMLInputElement>(null);

  useEffect(() => {
    if (open) inputRef.current?.focus();
  }, [open]);
  useEffect(() => {
    listRef.current?.scrollTo({ top: listRef.current.scrollHeight, behavior: "smooth" });
  }, [messages, pending]);
  useEffect(() => {
    if (!open) return;
    const onKey = (e: KeyboardEvent) => e.key === "Escape" && setOpen(false);
    window.addEventListener("keydown", onKey);
    return () => window.removeEventListener("keydown", onKey);
  }, [open]);

  const ask = (text: string) => {
    const q = text.trim();
    if (!q || pending) return;
    setInput("");
    setMessages((m) => [...m, { role: "user", text: q }]);
    startTransition(async () => {
      const answer = await askAssistant(q);
      setMessages((m) => [...m, { role: "assistant", answer }]);
    });
  };

  return (
    <>
      <button
        type="button"
        onClick={() => setOpen((o) => !o)}
        aria-expanded={open}
        aria-controls="assistant-panel"
        className="assistant-fab"
        aria-label={open ? "Fermer l'assistant" : "Ouvrir l'assistant SMK"}
      >
        {open ? (
          <span aria-hidden="true" className="text-2xl leading-none">
            ×
          </span>
        ) : (
          <svg aria-hidden="true" viewBox="0 0 24 24" className="h-6 w-6" fill="none" stroke="currentColor" strokeWidth="2">
            <path d="M21 12a8 8 0 0 1-11.6 7.1L4 20l1-4.6A8 8 0 1 1 21 12Z" strokeLinejoin="round" />
            <path d="M8.5 11h7M8.5 14h4" strokeLinecap="round" />
          </svg>
        )}
      </button>

      {open && (
        <section id="assistant-panel" role="dialog" aria-label="Assistant SMK Academy" className="assistant-panel glass">
          <header className="flex items-center justify-between border-b border-line px-4 py-3">
            <div>
              <p className="font-semibold">Assistant SMK</p>
              <p className="text-[12px] text-ink-3">Cherche dans les 55 formations et le site</p>
            </div>
            <button type="button" onClick={() => setOpen(false)} className="btn btn-plain min-h-[36px] px-2" aria-label="Fermer">
              ×
            </button>
          </header>

          <div ref={listRef} className="flex-1 space-y-3 overflow-y-auto px-4 py-3" aria-live="polite">
            {messages.length === 0 && (
              <div className="text-[15px] text-ink-2">
                <p>Bonjour ! Posez une question sur un cours ou sur la plateforme, je vous montre où trouver la réponse.</p>
                <div className="mt-3 flex flex-wrap gap-2">
                  {SUGGESTIONS.map((s) => (
                    <button key={s} type="button" onClick={() => ask(s)} className="rounded-full bg-blue-soft px-3 py-1.5 text-[13px] text-blue">
                      {s}
                    </button>
                  ))}
                </div>
              </div>
            )}
            {messages.map((m, i) =>
              m.role === "user" ? (
                <p key={i} className="ml-auto w-fit max-w-[85%] rounded-2xl bg-blue-solid px-3 py-2 text-[15px] text-white">
                  {m.text}
                </p>
              ) : (
                <AnswerView key={i} answer={m.answer} onNavigate={() => setOpen(false)} />
              ),
            )}
            {pending && (
              <p className="flex items-center gap-2 text-[14px] text-ink-2">
                <Spinner /> Recherche dans les formations…
              </p>
            )}
          </div>

          <form
            className="flex gap-2 border-t border-line p-3"
            onSubmit={(e) => {
              e.preventDefault();
              ask(input);
            }}
          >
            <label htmlFor="assistant-input" className="sr-only">
              Votre question
            </label>
            <input
              id="assistant-input"
              ref={inputRef}
              value={input}
              onChange={(e) => setInput(e.target.value)}
              maxLength={200}
              placeholder="Ex. : qu'est-ce qu'une jointure ?"
              className="input min-h-[44px] flex-1"
              autoComplete="off"
            />
            <button type="submit" className="btn btn-primary min-h-[44px] px-4" disabled={pending || input.trim().length < 2} aria-busy={pending}>
              Chercher
            </button>
          </form>
        </section>
      )}
    </>
  );
}
