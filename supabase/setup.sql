-- Einmal komplett im Supabase SQL Editor ausführen. Mehrfaches Ausführen ist unschädlich.
create table if not exists public.events (
  id      bigint generated always as identity primary key,
  created timestamptz not null default now(),   -- Serverzeit, vom Spiel nicht setzbar
  ts      timestamptz,
  player  uuid not null,
  run     uuid,
  team    text check (char_length(team) <= 20),
  type    text not null check (char_length(type) <= 30),
  step    int,
  demo    boolean not null default false,
  data    jsonb not null default '{}' check (pg_column_size(data) <= 1000)
);
create index if not exists events_run     on public.events (run);
create index if not exists events_player  on public.events (player);
create index if not exists events_created on public.events (created);

create table if not exists public.scores (
  id      bigint generated always as identity primary key,
  created timestamptz not null default now(),
  run     uuid not null unique,
  name    text not null check (char_length(btrim(name)) between 2 and 20),
  points  int  not null check (points between 0 and 1000),
  minutes int  not null check (minutes between 1 and 100000),
  hints   int  not null check (hints between 0 and 1000),
  errors  int  not null check (errors between 0 and 1000)
);
alter table public.scores add column if not exists player uuid;
alter table public.scores add column if not exists ok boolean not null default false;  -- true = öffentlich
alter table public.scores add column if not exists grund text;                         -- warum zurückgehalten

-- Die Spiel-Seite darf nur Ereignisse hinzufügen. Ergebnisse schreibt allein der Server.
alter table public.events enable row level security;
alter table public.scores enable row level security;
revoke all on public.events, public.scores from anon, authenticated;
grant insert (ts, player, run, team, type, step, demo, data) on public.events to anon;
drop policy if exists "nur einfuegen" on public.events;
drop policy if exists "nur einfuegen" on public.scores;
create policy "nur einfuegen" on public.events for insert to anon with check (true);

-- Schutz vor Fluten der Datenbank.
create or replace function public.events_bremse() returns trigger
language plpgsql security definer set search_path = '' as $$
begin
  if (select count(*) from public.events where run = new.run) >= 600 then
    raise exception 'zu viele Ereignisse in diesem Lauf';
  end if;
  if (select count(*) from public.events where created > now() - interval '1 minute') >= 1500 then
    raise sqlstate 'PT429' using message = 'gerade zu viel los';
  end if;
  return new;
end $$;
revoke all on function public.events_bremse() from public, anon, authenticated;
drop trigger if exists bremse on public.events;
create trigger bremse before insert on public.events for each row execute function public.events_bremse();

-- Highscore: Der Server rechnet die Punkte selbst aus den Ereignissen aus.
create or replace function public.submit_score(p_run uuid, p_name text) returns text
language plpgsql security definer set search_path = '' as $$
declare
  n text := btrim(regexp_replace(coalesce(p_name, ''), '[[:cntrl:]]', '', 'g'));
  p uuid; spieler int; beginn timestamptz; ende timestamptz;
  raetsel int; orte int; h int; f int; dauer int; gruende text[] := '{}';
begin
  if char_length(n) not between 2 and 20 then return 'name'; end if;
  if exists (select 1 from public.scores where run = p_run) then return 'doppelt'; end if;

  select count(distinct player), min(player::text)::uuid,
         min(created) filter (where type = 'start'),
         min(created) filter (where type = 'ende'),
         count(distinct data->>'f') filter (where type = 'raetsel_geloest' and data->>'f' in
           ('clocks','drawer','lie','archive','timeline','vigenere','stones','ledger','accuse','receipt')),
         count(distinct data->>'c') filter (where type = 'gps_erreicht' and data->>'c' in ('0','1','2','3','4','5','6')),
         count(distinct (data->>'f', data->>'nr')) filter (where type = 'hinweis'),
         count(distinct (ts, data->>'f')) filter (where type = 'raetsel_fehler')
    into spieler, p, beginn, ende, raetsel, orte, h, f
    from public.events where run = p_run;

  if spieler <> 1 or beginn is null or ende is null or raetsel < 10
     or exists (select 1 from public.events where run = p_run and demo) then
    return 'unvollstaendig';
  end if;

  dauer := greatest(1, round(extract(epoch from ende - beginn) / 60))::int;
  if orte < 7 then gruende := gruende || format('nur %s von 7 Orten per GPS', orte); end if;
  if ende - beginn < interval '25 minutes' then gruende := gruende || format('nur %s Minuten', dauer); end if;
  if exists (select 1 from public.events where run = p_run and type in ('start','ende')
             and abs(extract(epoch from created - ts)) > 600) then
    gruende := gruende || 'Start oder Ende verspätet übertragen'::text;
  end if;
  if exists (select 1 from public.events where player = p and run <> p_run and type = 'ende' and created < ende) then
    gruende := gruende || 'Fall vorher schon einmal gelöst'::text;
  end if;

  insert into public.scores (run, player, name, points, minutes, hints, errors, ok, grund)
  values (p_run, p, n, greatest(0, 1000 - h * 60 - f * 25), least(dauer, 100000), least(h, 1000), least(f, 1000),
          cardinality(gruende) = 0, nullif(array_to_string(gruende, ', '), ''))
  on conflict (run) do nothing;
  return case when cardinality(gruende) = 0 then 'ok' else 'pruefung' end;
end $$;
revoke all on function public.submit_score(uuid, text) from public;
grant execute on function public.submit_score(uuid, text) to anon;

-- Öffentliche Bestenliste: nur geprüfte Einträge.
-- Wertung = Punkte minus Zeitabzug: 60 Minuten frei, danach 2 Punkte je Minute, höchstens 400.
-- Gleiche Wertung: die kürzere Zeit liegt vorn. (Dieselben Werte stehen im Spiel.)
drop function if exists public.top_scores(int);
create function public.top_scores(n int default 20)
returns table (run uuid, name text, points int, minutes int)
language sql stable security definer set search_path = '' as $$
  select s.run, s.name,
         greatest(0, s.points - least(400, greatest(0, s.minutes - 60) * 2))::int as wertung,
         s.minutes
  from public.scores s where s.ok
  order by wertung desc, s.minutes asc, s.created asc
  limit least(greatest(n, 1), 100)
$$;
revoke all on function public.top_scores(int) from public;
grant execute on function public.top_scores(int) to anon;
