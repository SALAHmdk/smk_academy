-- Aligne les identifiants des formations annoncées sur ceux de l'import de contenu (UUID v5 de
-- scripts/build_seed.py), pour que la publication de leur contenu mette à jour la même ligne.
update public.courses c set id = v.id
from (values
  ('ia-au-travail', '7a724652-7608-5044-bd33-40e2175d5c45'::uuid),
  ('bureautique', '76332482-f0aa-5713-bc67-cd063fda1266'::uuid),
  ('automatisation-no-code', '25b6018b-edb7-56f7-abcf-e14124045b4a'::uuid),
  ('prompt-engineering', '68d27e31-0cfd-5d0c-80e8-6e9eeb0561b4'::uuid),
  ('marketing-digital', '32d10d17-f201-56ec-9fb5-a0d7bb3a8a95'::uuid),
  ('reseaux-sociaux', '1655e643-847e-5c12-9541-b1b0119e7f60'::uuid),
  ('seo', '81b9d867-7adb-502c-9819-9d4f04c1e1a3'::uuid),
  ('e-commerce', '4b76591e-4963-53ad-8d44-d8c67f225771'::uuid),
  ('entrepreneuriat', '82a81c93-0c86-54a3-a0cb-7baadc4e8786'::uuid),
  ('freelancing', 'bb20f02b-8212-5311-9b60-e7663c2b4df7'::uuid),
  ('vente-negociation', '7aef6d24-24e3-57bb-a6de-59ac8bbd716d'::uuid),
  ('comptabilite', '34978bd6-3ede-5c11-a65c-44b93ca7fefa'::uuid),
  ('commerce-international', 'd63dae4c-75a7-5891-a1b7-f70c8542991c'::uuid),
  ('management', '7d8e9909-f359-5575-8935-e0190defa42d'::uuid),
  ('ressources-humaines', 'a5675a29-9d2b-57c1-971e-90d0a511501a'::uuid),
  ('prise-de-parole', 'd0b274fa-d38f-55be-98a7-61e4c825f108'::uuid),
  ('gestion-projet-agile', '76328974-59ba-5750-9e0f-24968fb031b8'::uuid),
  ('logistique', 'd5e9ae56-01d0-5b8d-b955-73fce8df8627'::uuid),
  ('design-graphique', '08ff6ba2-279a-550f-a3ff-b35bc9aba532'::uuid),
  ('video-courte', 'bbf5873c-33d2-543f-a8fd-226b22830f84'::uuid),
  ('accueil-tourisme', 'be0485be-6e86-5334-8f48-75107c7f4b5c'::uuid),
  ('fle-debutant', 'f0e815da-10e7-556a-9682-bafeac0d0a46'::uuid)
) as v(slug, id)
where c.slug = v.slug and c.status = 'coming_soon' and c.id <> v.id
  and not exists (select 1 from public.modules m where m.course_id = c.id);
