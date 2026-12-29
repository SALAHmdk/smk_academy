"use client";

import { FieldError, Honeypot, useFieldErrors } from "@/components/form-validation";
import { PendingLabel } from "@/components/pending";
import Link from "next/link";
import { useActionState } from "react";
import {
  requestPasswordReset,
  signIn,
  signUp,
  updatePassword,
  type FormState,
} from "@/app/actions/auth";

function Feedback({ state }: { state: FormState }) {
  if (state.error)
    return (
      <p role="alert" className="rounded-[var(--radius-md)] bg-red-soft px-4 py-3 text-[0.95rem] text-red">
        {state.error}
      </p>
    );
  if (state.message)
    return (
      <p role="status" className="rounded-[var(--radius-md)] bg-green-soft px-4 py-3 text-[0.95rem] text-green">
        {state.message}
      </p>
    );
  return null;
}

export function SignUpForm({ next }: { next?: string }) {
  const [state, action, pending] = useActionState(signUp, {});
  const { errors, onSubmit, fieldProps } = useFieldErrors(state.fieldErrors);
  if (state.message) return <Feedback state={state} />;

  return (
    <form action={action} onSubmit={onSubmit} className="relative grid gap-5" noValidate>
      <Honeypot />
      <div className="field">
        <label htmlFor="fullName">Nom complet</label>
        <input id="fullName" name="fullName" className="input" autoComplete="name" required minLength={2} maxLength={120} defaultValue={state.fields?.fullName} {...fieldProps("fullName")} />
        <FieldError name="fullName" errors={errors} />
      </div>
      <div className="field">
        <label htmlFor="email">Adresse email</label>
        <input id="email" name="email" type="email" className="input" autoComplete="email" inputMode="email" required maxLength={254} defaultValue={state.fields?.email} {...fieldProps("email")} />
        <FieldError name="email" errors={errors} />
      </div>
      <div className="field">
        <label htmlFor="password">Mot de passe</label>
        <input id="password" name="password" type="password" className="input" autoComplete="new-password" required minLength={8} maxLength={72} {...fieldProps("password")} aria-describedby={errors.password ? "password-erreur" : "password-hint"} />
        {errors.password ? <FieldError name="password" errors={errors} /> : (
          <p id="password-hint" className="text-sm text-ink-3">
            8 caractères minimum.
          </p>
        )}
      </div>
      <div>
      <label className="flex items-start gap-3 text-[0.95rem] text-ink-2">
        <input type="checkbox" name="terms" className="mt-0.5 h-6 w-6 shrink-0 accent-[var(--smk-blue)]" required {...fieldProps("terms")} />
        <span>
          J&apos;accepte les{" "}
          <Link href="/conditions" className="text-blue underline">conditions générales</Link> et j&apos;ai lu la{" "}
          <Link href="/confidentialite" className="text-blue underline">politique de confidentialité</Link>.
        </span>
      </label>
      <FieldError name="terms" errors={errors} />
      </div>
      {next && <input type="hidden" name="suite" value={next} />}
      <Feedback state={state} />
      <button type="submit" className="btn btn-primary w-full" disabled={pending} aria-busy={pending}>
        <PendingLabel pending={pending} busy={"Création du compte…"} idle={"Créer mon compte"} />
      </button>
    </form>
  );
}

export function SignInForm({ next, notice }: { next?: string; notice?: string }) {
  const [state, action, pending] = useActionState(signIn, {});
  const { errors, onSubmit, fieldProps } = useFieldErrors(state.fieldErrors);
  return (
    <form action={action} onSubmit={onSubmit} className="relative grid gap-5" noValidate>
      <Honeypot />
      {notice && !state.error && (
        <p role="status" className="rounded-[var(--radius-md)] bg-surface-2 px-4 py-3 text-[0.95rem] text-ink-2">
          {notice}
        </p>
      )}
      <div className="field">
        <label htmlFor="email">Adresse email</label>
        <input id="email" name="email" type="email" className="input" autoComplete="email" inputMode="email" required defaultValue={state.fields?.email} {...fieldProps("email")} />
        <FieldError name="email" errors={errors} />
      </div>
      <div className="field">
        <div className="flex items-baseline justify-between">
          <label htmlFor="password">Mot de passe</label>
          <Link href="/mot-de-passe-oublie" className="inline-flex min-h-6 items-center text-sm font-medium text-blue">
            Mot de passe oublié ?
          </Link>
        </div>
        <input id="password" name="password" type="password" className="input" autoComplete="current-password" required {...fieldProps("password")} />
        <FieldError name="password" errors={errors} />
      </div>
      <input type="hidden" name="suite" value={next ?? "/tableau-de-bord"} />
      <Feedback state={state} />
      <button type="submit" className="btn btn-primary w-full" disabled={pending} aria-busy={pending}>
        <PendingLabel pending={pending} busy={"Connexion…"} idle={"Se connecter"} />
      </button>
    </form>
  );
}

export function ForgotPasswordForm() {
  const [state, action, pending] = useActionState(requestPasswordReset, {});
  const { errors, onSubmit, fieldProps } = useFieldErrors(state.fieldErrors);
  if (state.message) return <Feedback state={state} />;
  return (
    <form action={action} onSubmit={onSubmit} className="relative grid gap-5" noValidate>
      <Honeypot />
      <div className="field">
        <label htmlFor="email">Adresse email du compte</label>
        <input id="email" name="email" type="email" className="input" autoComplete="email" inputMode="email" required {...fieldProps("email")} />
        <FieldError name="email" errors={errors} />
      </div>
      <Feedback state={state} />
      <button type="submit" className="btn btn-primary w-full" disabled={pending} aria-busy={pending}>
        <PendingLabel pending={pending} busy={"Envoi…"} idle={"Recevoir un lien de réinitialisation"} />
      </button>
    </form>
  );
}

export function NewPasswordForm() {
  const [state, action, pending] = useActionState(updatePassword, {});
  const { errors, onSubmit, fieldProps } = useFieldErrors(state.fieldErrors);
  return (
    <form action={action} onSubmit={onSubmit} className="grid gap-5" noValidate>
      <div className="field">
        <label htmlFor="password">Nouveau mot de passe</label>
        <input id="password" name="password" type="password" className="input" autoComplete="new-password" required minLength={8} maxLength={72} {...fieldProps("password")} />
        <FieldError name="password" errors={errors} />
      </div>
      <div className="field">
        <label htmlFor="confirm">Confirmez le mot de passe</label>
        <input id="confirm" name="confirm" type="password" className="input" autoComplete="new-password" required {...fieldProps("confirm")} />
        <FieldError name="confirm" errors={errors} />
      </div>
      <Feedback state={state} />
      <button type="submit" className="btn btn-primary w-full" disabled={pending} aria-busy={pending}>
        <PendingLabel pending={pending} busy={"Enregistrement…"} idle={"Enregistrer le mot de passe"} />
      </button>
    </form>
  );
}
