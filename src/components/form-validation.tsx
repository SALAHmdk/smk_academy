"use client";

import { useState, type FormEvent } from "react";

/** Message en français pour un champ invalide (contrôles HTML : required, type, minlength…). */
export function fieldMessage(el: HTMLInputElement | HTMLTextAreaElement | HTMLSelectElement): string {
  const v = el.validity;
  if (v.valueMissing)
    return el instanceof HTMLInputElement && el.type === "checkbox" ? "Cochez cette case pour continuer." : "Ce champ est obligatoire.";
  if (v.typeMismatch && el.type === "email") return "Saisissez une adresse e-mail valide, par exemple nom@exemple.fr.";
  if (v.typeMismatch && el.type === "url") return "Saisissez une adresse web complète, commençant par https://.";
  if (v.tooShort) return `${el.getAttribute("minlength")} caractères minimum.`;
  if (v.tooLong) return `${el.getAttribute("maxlength")} caractères maximum.`;
  if (v.patternMismatch) return el.getAttribute("title") ?? "Format incorrect.";
  return el.validationMessage;
}

/**
 * Validation dans le navigateur avant l'envoi : erreurs affichées sous chaque champ, focus sur le premier
 * champ invalide. Le serveur revalide tout de son côté (ses erreurs arrivent dans `server`).
 */
export function useFieldErrors(server?: Record<string, string>) {
  const [client, setClient] = useState<Record<string, string> | null>(null);
  const errors = client ?? server ?? {};

  function onSubmit(e: FormEvent<HTMLFormElement>) {
    const found: Record<string, string> = {};
    let first: HTMLElement | null = null;
    for (const el of Array.from(e.currentTarget.elements)) {
      if (!(el instanceof HTMLInputElement || el instanceof HTMLTextAreaElement || el instanceof HTMLSelectElement)) continue;
      if (!el.name || el.validity.valid) continue;
      found[el.name] ??= fieldMessage(el);
      first ??= el;
    }
    if (first) {
      e.preventDefault();
      setClient(found);
      first.focus();
    } else {
      setClient(null); // place aux erreurs renvoyées par le serveur
    }
  }

  /** Attributs à poser sur le champ `name` : état invalide et lien vers son message. */
  function fieldProps(name: string) {
    return errors[name] ? { "aria-invalid": true as const, "aria-describedby": `${name}-erreur` } : {};
  }

  return { errors, onSubmit, fieldProps };
}

export function FieldError({ name, errors }: { name: string; errors: Record<string, string> }) {
  if (!errors[name]) return null;
  return (
    <p id={`${name}-erreur`} className="text-sm font-medium text-red">
      {errors[name]}
    </p>
  );
}

/** Champ piège invisible : un humain ne le voit pas et ne le remplit pas, un robot si. */
export function Honeypot() {
  return (
    <div aria-hidden="true" className="absolute -left-[9999px] h-px w-px overflow-hidden">
      <label htmlFor="site_web">Ne pas remplir ce champ</label>
      <input id="site_web" name="site_web" type="text" tabIndex={-1} autoComplete="off" />
    </div>
  );
}
