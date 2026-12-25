/**
 * Assistant SMK Academy : recherche dans les formations (base, plein texte) et dans ces
 * réponses sur le fonctionnement du site. Aucun modèle d'IA : les réponses sont des passages
 * existants et des liens, jamais du texte inventé.
 */

export type FaqEntry = { id: string; question: string; answer: string; href?: string; linkLabel?: string; keywords: string[] };

export const SITE_FAQ: FaqEntry[] = [
  {
    id: "prix",
    question: "Combien coûte SMK Academy ?",
    answer:
      "Python, SQL, Excel et les grands modèles de langage (LLM) sont gratuits en entier, et chaque formation Premium commence par un module de découverte offert. SMK Premium débloque tout : 14,99 € par an (recommandé) ou 2,99 € par mois, sans engagement.",
    href: "/tarifs",
    linkLabel: "Voir les offres",
    keywords: ["prix", "tarif", "cout", "coute", "payer", "payant", "gratuit", "abonnement", "premium", "euro", "mois", "an", "annuel", "mensuel"],
  },
  {
    id: "code-promo",
    question: "Comment utiliser un code promo ?",
    answer:
      "Connectez-vous, puis ouvrez Mon compte → Abonnement et saisissez votre code. Les mois offerts s'ajoutent à votre accès Premium.",
    href: "/compte/abonnement",
    linkLabel: "Saisir un code",
    keywords: ["code", "promo", "promotion", "reduction", "offert", "coupon", "bon"],
  },
  {
    id: "resiliation",
    question: "Comment résilier Premium ?",
    answer:
      "En deux clics depuis Mon compte → Abonnement. Premium reste actif jusqu'à la fin de la période payée, et votre progression est conservée.",
    href: "/compte/abonnement",
    linkLabel: "Gérer mon abonnement",
    keywords: ["resilier", "resiliation", "annuler", "arreter", "desabonner", "rembourser", "engagement"],
  },
  {
    id: "inscription",
    question: "Comment créer un compte ?",
    answer:
      "Cliquez sur « Créer un compte », puis confirmez votre adresse avec le lien reçu par e-mail. Pensez à regarder dans les courriers indésirables.",
    href: "/inscription",
    linkLabel: "Créer un compte",
    keywords: ["inscrire", "inscription", "compte", "creer", "email", "mail", "confirmer", "confirmation", "lien"],
  },
  {
    id: "mot-de-passe",
    question: "J'ai oublié mon mot de passe",
    answer: "Demandez un lien de réinitialisation : vous le recevez par e-mail et choisissez un nouveau mot de passe.",
    href: "/mot-de-passe-oublie",
    linkLabel: "Réinitialiser",
    keywords: ["mot", "passe", "oublie", "connexion", "connecter", "reinitialiser", "password"],
  },
  {
    id: "quiz",
    question: "Comment fonctionnent les quiz ?",
    answer:
      "Chaque module se termine par un quiz de 10 questions noté sur 20. La note est calculée par la plateforme, avec une correction détaillée. Vous pouvez le repasser pour vous améliorer.",
    keywords: ["quiz", "note", "noter", "examen", "evaluation", "test", "20", "correction", "repasser"],
  },
  {
    id: "progression",
    question: "Où voir ma progression ?",
    answer: "Votre tableau de bord affiche vos formations en cours, vos leçons terminées et vos meilleures notes.",
    href: "/tableau-de-bord",
    linkLabel: "Mon tableau de bord",
    keywords: ["progression", "avancement", "tableau", "bord", "reprendre", "suivi", "notes"],
  },
  {
    id: "choisir",
    question: "Par quelle formation commencer ?",
    answer:
      "Si vous débutez, commencez par Python pour débutants (gratuit), puis SQL. Pour la data, enchaînez avec Pandas et Statistiques ; pour le web, HTML/CSS puis JavaScript.",
    href: "/formations",
    linkLabel: "Voir le catalogue",
    keywords: ["commencer", "debuter", "debutant", "choisir", "conseil", "quelle", "formation", "parcours", "apprendre", "programmer"],
  },
  {
    id: "securite",
    question: "Comment protéger mon compte ?",
    answer: "Activez la double authentification avec une application comme Google Authenticator dans Mon compte → Sécurité.",
    href: "/compte/securite",
    linkLabel: "Sécurité du compte",
    keywords: ["securite", "double", "authentification", "2fa", "mfa", "proteger", "pirate"],
  },
];

const STOP = new Set(
  "le la les un une des de du d l a au aux et ou en est je j me m ma mon mes vous votre vos tu te ton ta il elle on ce cet cette ces que qui quoi quel quelle quels quelles comment pour par sur dans avec sans pas ne plus y se s c ca faire fait peut peux puis dois".split(
    " ",
  ),
);

/** Minuscules, sans accents ni ponctuation. */
export function normalize(text: string): string {
  return text
    .normalize("NFD")
    .replace(/[̀-ͯ]/g, "")
    .toLowerCase()
    .replace(/[^a-z0-9]+/g, " ")
    .trim();
}

export function keywords(text: string): string[] {
  return normalize(text)
    .split(" ")
    .filter((w) => w.length > 1 && !STOP.has(w));
}

/** Réponses du site classées par pertinence (au moins un mot-clé en commun, préfixes acceptés). */
export function matchFaq(question: string, limit = 2): FaqEntry[] {
  const words = keywords(question);
  if (words.length === 0) return [];
  return SITE_FAQ.map((entry) => {
    const score = words.reduce(
      (s, w) => s + (entry.keywords.some((k) => k === w || (w.length >= 4 && (k.startsWith(w) || w.startsWith(k)))) ? 1 : 0),
      0,
    );
    return { entry, score };
  })
    .filter((r) => r.score > 0)
    .sort((a, b) => b.score - a.score)
    .slice(0, limit)
    .map((r) => r.entry);
}

/** Découpe un extrait marqué [[…]] en segments à mettre en gras, sans HTML. */
export function highlightSegments(excerpt: string): { text: string; strong: boolean }[] {
  const out: { text: string; strong: boolean }[] = [];
  const re = /\[\[(.*?)\]\]/g;
  let last = 0;
  for (const m of excerpt.matchAll(re)) {
    if (m.index! > last) out.push({ text: excerpt.slice(last, m.index), strong: false });
    out.push({ text: m[1], strong: true });
    last = m.index! + m[0].length;
  }
  if (last < excerpt.length) out.push({ text: excerpt.slice(last), strong: false });
  return out;
}

/** Nettoie un extrait de Markdown pour l'afficher en texte simple. */
export function plainExcerpt(md: string): string {
  return md
    .replace(/```[a-z-]*\n?/g, " ")
    .replace(/[#>*`|]+/g, " ")
    .replace(/\s+/g, " ")
    .trim();
}
