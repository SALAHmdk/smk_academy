-- Assistant de recherche (RAG lexical, sans modèle d'IA) : recherche plein texte en français,
-- insensible aux accents, dans les formations publiées et leurs leçons.
-- Un extrait de leçon n'est renvoyé que si l'utilisateur connecté a le droit de la lire
-- (module_is_public : formation gratuite, module 1 offert ou Premium) ; sinon titre et lien seulement.

create extension if not exists unaccent with schema extensions;

-- unaccent n'est pas IMMUTABLE : enveloppe figée sur le dictionnaire, utilisable dans un index.
create or replace function private.f_unaccent(p text)
returns text
language sql
immutable
parallel safe
strict
set search_path = ''
as $$ select extensions.unaccent('extensions.unaccent'::regdictionary, p) $$;

alter table public.lessons
  add column if not exists search tsvector generated always as (
    setweight(to_tsvector('french', private.f_unaccent(title)), 'A') ||
    setweight(to_tsvector('french', private.f_unaccent(summary)), 'B') ||
    setweight(to_tsvector('french', private.f_unaccent(content_md)), 'C')
  ) stored;
create index if not exists lessons_search_idx on public.lessons using gin (search);

alter table public.courses
  add column if not exists search tsvector generated always as (
    setweight(to_tsvector('french', private.f_unaccent(title || ' ' || topic)), 'A') ||
    setweight(to_tsvector('french', private.f_unaccent(subtitle)), 'B') ||
    setweight(to_tsvector('french', private.f_unaccent(description)), 'C')
  ) stored;
create index if not exists courses_search_idx on public.courses using gin (search);

-- Les colonnes de recherche ne sont pas exposées directement (privilèges par colonne existants inchangés).

create or replace function public.assistant_search(p_query text)
returns jsonb
language plpgsql
stable
security definer
set search_path = ''
as $$
declare
  v_uid uuid := auth.uid();
  v_q tsquery;
  v_courses jsonb;
  v_lessons jsonb;
begin
  if p_query is null or length(btrim(p_query)) < 2 then
    return jsonb_build_object('courses', '[]'::jsonb, 'lessons', '[]'::jsonb);
  end if;
  -- websearch_to_tsquery tolère toute saisie (guillemets, tirets) sans erreur de syntaxe.
  v_q := websearch_to_tsquery('french', private.f_unaccent(left(p_query, 200)));
  -- Une question en langage naturel : on accepte qu'une partie des mots corresponde (OU).
  if v_q is not null and v_q::text <> '' then
    v_q := replace(v_q::text, ' & ', ' | ')::tsquery;
  else
    return jsonb_build_object('courses', '[]'::jsonb, 'lessons', '[]'::jsonb);
  end if;

  select coalesce(jsonb_agg(r order by r.rank desc), '[]'::jsonb) into v_courses
  from (
    select c.slug, c.title, c.subtitle, c.level, c.is_premium, ts_rank(c.search, v_q) as rank
    from public.courses c
    where c.status = 'published' and c.search @@ v_q
    order by rank desc
    limit 4
  ) r;

  select coalesce(jsonb_agg(r - 'rank' order by (r ->> 'rank')::float desc), '[]'::jsonb) into v_lessons
  from (
    select jsonb_build_object(
             'course_slug', c.slug,
             'course_title', c.title,
             'module', m.position,
             'lesson_slug', l.slug,
             'lesson_title', l.title,
             'summary', l.summary,
             'accessible', v_uid is not null and private.module_is_public(m.id),
             'excerpt', case when v_uid is not null and private.module_is_public(m.id) then
                 ts_headline('french', l.content_md, v_q,
                   'StartSel=[[, StopSel=]], MaxWords=28, MinWords=12, MaxFragments=1, FragmentDelimiter=" … "')
               end,
             'rank', ts_rank(l.search, v_q)
           ) as r
    from public.lessons l
    join public.modules m on m.id = l.module_id and m.status = 'published'
    join public.courses c on c.id = m.course_id and c.status = 'published'
    where l.search @@ v_q
    order by ts_rank(l.search, v_q) desc
    limit 5
  ) x(r);

  return jsonb_build_object('courses', v_courses, 'lessons', v_lessons);
end;
$$;

revoke all on function public.assistant_search(text) from public;
grant execute on function public.assistant_search(text) to anon, authenticated;
