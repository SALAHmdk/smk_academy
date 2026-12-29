import type { Metadata, Viewport } from "next";
import { Suspense } from "react";
import { NavigationProgress } from "@/components/navigation-progress";
import { Assistant } from "@/components/assistant";
import { CookieBanner } from "@/components/cookie-banner";
import { SiteFooter } from "@/components/site-footer";
import { SiteHeader } from "@/components/site-header";
import { getTheme } from "@/lib/theme";
import { OG_IMAGE } from "@/lib/seo";
import "./globals.css";

const siteUrl = process.env.NEXT_PUBLIC_SITE_URL ?? "http://localhost:3000";

export const metadata: Metadata = {
  metadataBase: new URL(siteUrl),
  title: {
    default: "SMK Academy · Formations en ligne, du code aux langues",
    template: "%s · SMK Academy",
  },
  description:
    "SMK Academy, la plateforme de formation de SMKTECH : code, data, IA, langues, business et bureautique, avec exercices corrigés et quiz notés sur 20.",
  applicationName: "SMK Academy",
  openGraph: {
    type: "website",
    locale: "fr_FR",
    siteName: "SMK Academy",
    images: [OG_IMAGE],
  },
  twitter: { card: "summary_large_image", images: [OG_IMAGE] },
};

export const viewport: Viewport = {
  width: "device-width",
  initialScale: 1,
  viewportFit: "cover",
  themeColor: [
    { media: "(prefers-color-scheme: light)", color: "#f5f5f7" },
    { media: "(prefers-color-scheme: dark)", color: "#000000" },
  ],
};

export default async function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) {
  const theme = await getTheme();
  return (
    <html lang="fr" data-theme={theme === "auto" ? undefined : theme}>
      <body className="flex min-h-dvh flex-col">
        <Suspense fallback={null}>
          <NavigationProgress />
        </Suspense>
        <a
          href="#contenu"
          className="sr-only focus:not-sr-only focus:fixed focus:left-4 focus:top-4 focus:z-50 focus:rounded-full focus:bg-surface focus:px-4 focus:py-2"
        >
          Aller au contenu
        </a>
        <SiteHeader />
        <main id="contenu" className="flex-1 pb-28 sm:pb-0">
          {children}
        </main>
        <SiteFooter />
        <Assistant />
        <CookieBanner />
      </body>
    </html>
  );
}
