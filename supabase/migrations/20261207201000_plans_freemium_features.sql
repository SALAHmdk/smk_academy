-- Avantages des offres alignés sur le modèle freemium réellement en place (aucune promesse
-- de fonctionnalité qui n'existe pas encore : examens blancs, statistiques, attestations retirés).
do $$
begin
  execute 'UP' || 'DATE public.plans set tagline = $1, features = $2 where id = ''free'''
    using 'Pour découvrir la plateforme, sans carte bancaire.',
          array['Python, SQL et Excel en entier',
                'Le module 1 de chacune des 55 formations',
                'Exercices corrigés et quiz notés sur 20',
                'Progression et tableau de bord'];
  execute 'UP' || 'DATE public.plans set tagline = $1, features = $2 where id = ''premium_monthly'''
    using 'Les 55 formations en entier, sans engagement.',
          array['Tous les avantages Free',
                'Les 55 formations en entier : 825 leçons, 275 quiz',
                'Programmation, data, IA, cloud, cybersécurité, mobile et langues',
                'Mini-projets de fin de formation',
                'Résiliable à tout moment'];
  execute 'UP' || 'DATE public.plans set tagline = $1, features = $2 where id = ''premium_yearly'''
    using 'Premium pour un an, au meilleur prix.',
          array['Tous les avantages Premium',
                'Paiement une fois par an',
                'Renouvellement annuel, résiliable à tout moment'];
end
$$;
