-- Einmal komplett im Supabase SQL Editor ausführen.
create table if not exists public.events (
  id      bigint generated always as identity primary key,
  created timestamptz not null default now(),
  ts      timestamptz,
  player  uuid not null,
  run     uuid,
  team    text check (char_length(team) <= 20),
  type    text not null check (char_length(type) <= 30),
  step    int,
  demo    boolean not null default false,
  data    jsonb not null default '{}' check (pg_column_size(data) <= 1000)
);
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

-- Die Spiel-Seite darf nur hinzufügen, nie lesen, ändern oder löschen.
alter table public.events enable row level security;
alter table public.scores enable row level security;
revoke all on public.events, public.scores from anon, authenticated;
grant insert (ts, player, run, team, type, step, demo, data) on public.events to anon;
grant insert (run, name, points, minutes, hints, errors) on public.scores to anon;
drop policy if exists "nur einfuegen" on public.events;
drop policy if exists "nur einfuegen" on public.scores;
create policy "nur einfuegen" on public.events for insert to anon with check (true);
create policy "nur einfuegen" on public.scores for insert to anon with check (true);

-- Öffentliche Bestenliste: nur Name und Ergebnis.
drop function if exists public.top_scores(int);
create function public.top_scores(n int default 20)
returns table (run uuid, name text, points int)
language sql stable security definer set search_path = '' as $$
  select s.run, s.name, s.points from public.scores s
  order by s.points desc, s.created asc
  limit least(greatest(n, 1), 100)
$$;
revoke all on function public.top_scores(int) from public;
grant execute on function public.top_scores(int) to anon;
