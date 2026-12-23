-- Turtle.geo: tabela do progresso na nuvem, no mesmo projeto Supabase dos outros jogos da Code Fauna
-- (a conta é a mesma; cada jogo guarda o próprio progresso numa tabela).
-- Rode no SQL Editor do Supabase (New query -> cole -> Run). Pode rodar de novo sem problema.

------------------------------------------------------------------------------------------
-- 1. Progresso de quem entra com Google, GitHub ou Microsoft (cada pessoa só lê e grava a própria linha)
------------------------------------------------------------------------------------------
create table if not exists public.progresso_geo (
  user_id    uuid primary key references auth.users (id) on delete cascade,
  dados      jsonb not null default '{}'::jsonb,
  atualizado timestamptz not null default now()
);
-- limite de tamanho: o progresso das lições, com previsões, erros recentes e revisão, cabe com folga em 200 KB
alter table public.progresso_geo drop constraint if exists progresso_geo_tamanho;
alter table public.progresso_geo add constraint progresso_geo_tamanho check (pg_column_size(dados) < 200000);

-- o projeto não dá permissão automática a tabela nova: o grant é explícito, além das regras de linha
grant select, insert, update, delete on public.progresso_geo to authenticated;
alter table public.progresso_geo enable row level security;

drop policy if exists "ler o proprio progresso" on public.progresso_geo;
create policy "ler o proprio progresso" on public.progresso_geo
  for select to authenticated using (auth.uid() = user_id);
drop policy if exists "criar o proprio progresso" on public.progresso_geo;
create policy "criar o proprio progresso" on public.progresso_geo
  for insert to authenticated with check (auth.uid() = user_id);
drop policy if exists "atualizar o proprio progresso" on public.progresso_geo;
create policy "atualizar o proprio progresso" on public.progresso_geo
  for update to authenticated using (auth.uid() = user_id) with check (auth.uid() = user_id);
drop policy if exists "apagar o proprio progresso" on public.progresso_geo;
create policy "apagar o proprio progresso" on public.progresso_geo
  for delete to authenticated using (auth.uid() = user_id);

------------------------------------------------------------------------------------------
-- 2. Apagar a própria conta: a mesma função dos outros jogos (idêntica, pode rodar de novo).
--    O progresso de todos os jogos e os certificados somem junto (on delete cascade).
------------------------------------------------------------------------------------------
create or replace function public.apagar_minha_conta()
returns void language plpgsql security definer set search_path = '' as $$
begin
  if auth.uid() is null then
    raise exception 'é preciso estar logado';
  end if;
  delete from auth.users where id = auth.uid();
end;
$$;
revoke all on function public.apagar_minha_conta() from public, anon;
grant execute on function public.apagar_minha_conta() to authenticated;

------------------------------------------------------------------------------------------
-- 3. Certificado com código (base comum do hub, docs/certificados.md). As tabelas e funções já existem
--    (code-fauna-tudo.sql). O Turtle.geo guarda as lições como objeto { id: { concluida: true, ... } }
--    em dados.licoes; o curso fecha com as 40 lições e as 10 missões dos 10 mundos. Ao acrescentar lições, suba o mínimo.
------------------------------------------------------------------------------------------
-- A lista de tabelas aceitas é uma trava de segurança. Aqui ela só cresce: o que já está cadastrado continua,
-- então rodar este arquivo não desfaz o de nenhum outro jogo, em qualquer ordem.
do $$
declare lista text;
begin
  select string_agg(quote_literal(t), ', ' order by t) into lista from (
    select unnest(array['progresso', 'progresso_web', 'progresso_sepia', 'progresso_rs', 'progresso_sql', 'progresso_flow',
                        'progresso_sec', 'progresso_net', 'progresso_sh', 'progresso_math', 'progresso_ux', 'progresso_stat',
                        'progresso_alg', 'progresso_sys', 'progresso_money', 'progresso_fin', 'progresso_sheet', 'progresso_bi',
                        'progresso_geo']) as t
    -- as que a trava atual já aceita, mesmo sem curso cadastrado
    union select (regexp_matches(pg_get_constraintdef(oid), '''([a-z_]+)''', 'g'))[1] from pg_constraint
      where conrelid = 'public.certificado_cursos'::regclass and conname = 'certificado_cursos_tabela_check'
    union select tabela from public.certificado_cursos) x;
  alter table public.certificado_cursos drop constraint if exists certificado_cursos_tabela_check;
  execute format('alter table public.certificado_cursos add constraint certificado_cursos_tabela_check check (tabela in (%s))', lista);
end $$;
insert into public.certificado_cursos (jogo, sigla, curso_pt, curso_en, tabela, chave, campo_ok, minimo)
values ('geo', 'TGE', 'Turtle.geo · Geoprocessamento com Python', 'Turtle.geo · Geospatial analysis with Python', 'progresso_geo', 'licoes', 'concluida', 50)
on conflict (jogo) do update set curso_pt = excluded.curso_pt, curso_en = excluded.curso_en,
  tabela = excluded.tabela, chave = excluded.chave, campo_ok = excluded.campo_ok, minimo = excluded.minimo;

------------------------------------------------------------------------------------------
-- 4. Métricas anônimas: a tabela eventos (code-fauna-tudo.sql) passa a aceitar jogo = 'geo', sem tirar nenhum outro.
--    Nunca se grava o que a pessoa digita, só eventos (lição aberta, passo concluído, resposta certa ou errada).
------------------------------------------------------------------------------------------
do $$
declare lista text;
begin
  select string_agg(quote_literal(j), ', ' order by j) into lista from (
    select unnest(array['py', 'web', 'lab', 'rs', 'sql', 'flow', 'sec', 'net', 'sh', 'math', 'ux', 'stat', 'alg', 'sys', 'money', 'fin', 'sheet', 'bi', 'geo']) as j
    -- os que a trava atual já aceita, mesmo sem nenhum evento gravado
    union select (regexp_matches(pg_get_constraintdef(oid), '''([a-z]+)''', 'g'))[1] from pg_constraint
      where conrelid = 'public.eventos'::regclass and conname in ('eventos_jogo', 'eventos_jogo_check')
    union select distinct jogo from public.eventos) x;
  alter table public.eventos drop constraint if exists eventos_jogo;
  alter table public.eventos drop constraint if exists eventos_jogo_check;
  execute format('alter table public.eventos add constraint eventos_jogo check (jogo in (%s))', lista);
end $$;
