/** Cookies de session Supabase : illisibles par JavaScript (aucun client Supabase dans le navigateur), HTTPS seulement en production. */
export const sessionCookieOptions = {
  httpOnly: true,
  secure: process.env.NODE_ENV === "production",
  sameSite: "lax",
  path: "/",
} as const;
