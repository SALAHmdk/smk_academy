import { createServerClient } from "@supabase/ssr";
import { NextResponse, type NextRequest } from "next/server";
import { publicOrigin } from "@/lib/public-origin";
import { sessionCookieOptions } from "@/lib/supabase/cookie-options";

const PROTECTED_PREFIXES = ["/tableau-de-bord", "/compte", "/resultats", "/admin"];

/** Rafraîchit la session Supabase à chaque requête et protège les espaces privés. */
export async function proxy(request: NextRequest) {
  // Politique de sécurité du contenu : seuls les scripts portant le nonce de cette requête s'exécutent (Next.js l'ajoute à ses propres scripts).
  const nonce = btoa(crypto.randomUUID());
  const csp = contentSecurityPolicy(nonce);
  const forward = () => {
    const headers = new Headers(request.headers);
    headers.set("x-nonce", nonce);
    headers.set("Content-Security-Policy", csp);
    return NextResponse.next({ request: { headers } });
  };
  let response = forward();

  const supabase = createServerClient(
    process.env.NEXT_PUBLIC_SUPABASE_URL!,
    process.env.NEXT_PUBLIC_SUPABASE_PUBLISHABLE_KEY!,
    {
      cookieOptions: sessionCookieOptions,
      cookies: {
        getAll() {
          return request.cookies.getAll();
        },
        setAll(cookiesToSet) {
          cookiesToSet.forEach(({ name, value }) => request.cookies.set(name, value));
          response = forward();
          cookiesToSet.forEach(({ name, value, options }) => response.cookies.set(name, value, options));
        },
      },
    },
  );

  // Ne rien intercaler entre la création du client et getClaims().
  const { data } = await supabase.auth.getClaims();
  const isLoggedIn = Boolean(data?.claims?.sub);
  const { pathname, search } = request.nextUrl;

  const needsAuth =
    PROTECTED_PREFIXES.some((p) => pathname === p || pathname.startsWith(`${p}/`)) ||
    /^\/formations\/[^/]+\/\d+\//.test(pathname); // leçons et quiz

  if (needsAuth && !isLoggedIn) {
    const url = new URL(`/connexion?suite=${encodeURIComponent(pathname + search)}`, publicOrigin(request.headers, request.nextUrl.origin));
    return NextResponse.redirect(url);
  }

  // Compte avec double authentification : la session doit être vérifiée (aal2) pour les espaces privés.
  if (needsAuth && isLoggedIn) {
    const { data: aal } = await supabase.auth.mfa.getAuthenticatorAssuranceLevel();
    if (aal?.nextLevel === "aal2" && aal.currentLevel !== "aal2") {
      const url = new URL(
        `/connexion/verification?suite=${encodeURIComponent(pathname + search)}`,
        publicOrigin(request.headers, request.nextUrl.origin),
      );
      return NextResponse.redirect(url);
    }
  }

  response.headers.set("Content-Security-Policy", csp);
  return response;
}

function contentSecurityPolicy(nonce: string): string {
  const dev = process.env.NODE_ENV !== "production";
  return [
    "default-src 'self'",
    `script-src 'self' 'nonce-${nonce}' 'strict-dynamic'${dev ? " 'unsafe-eval'" : ""}`,
    "style-src 'self' 'unsafe-inline'",
    "img-src 'self' data: blob:",
    "font-src 'self' data:",
    "connect-src 'self'",
    "object-src 'none'",
    "base-uri 'self'",
    "form-action 'self' https://checkout.stripe.com https://billing.stripe.com",
    "frame-ancestors 'none'",
  ].join("; ");
}

export const config = {
  matcher: ["/((?!_next/static|_next/image|favicon.ico|icons/|smktech-logo.png|manifest.webmanifest|robots.txt|sitemap.xml).*)"],
};
