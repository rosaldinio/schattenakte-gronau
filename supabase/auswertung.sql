-- Abfragen für den SQL Editor. Jeweils eine markieren und "Run".
-- "where not demo" = nur Spiele vor Ort.

-- 1) Überblick pro Tag
select date_trunc('day', created at time zone 'Europe/Berlin')::date as tag,
       count(distinct player) as spieler,
       count(*) filter (where type = 'start') as starts,
       count(*) filter (where type = 'ende')  as beendet
from events where not demo group by 1 order by 1 desc;

-- 2) Jeder Spieldurchlauf: wer, wann, wie weit
select run, max(team) as team, left(min(player::text), 8) as spieler,
       min(created) as begonnen, max(created) as zuletzt,
       max(step) as letzter_schritt, bool_or(type = 'ende') as beendet
from events where not demo and run is not null group by run order by begonnen desc;

-- 3) Wo brechen Leute ab? (letzter Schritt nicht beendeter Spiele)
select letzter_schritt, count(*) as abbrueche from (
  select run, max(step) as letzter_schritt from events
  where not demo and run is not null group by run having not bool_or(type = 'ende')
) x group by 1 order by 2 desc;

-- 4) Orte: erreicht, gescannt, Notausgänge (0 Glockenspiel/Start, 1 St. Matthäi, 2 Museum,
--    3 Wachturm, 4 Glockenspiel/Finale, 5 Bockhof, 6 Hauptstr. 15)
select data->>'c' as ort,
       count(*) filter (where type = 'gps_erreicht')       as gps_erreicht,
       count(*) filter (where type = 'gps_uebersprungen')  as gps_uebersprungen,
       count(*) filter (where type = 'gps_verweigert')     as gps_verweigert,
       count(*) filter (where type = 'scan_erkannt')       as scan_erkannt,
       count(*) filter (where type = 'scan_uebersprungen') as scan_uebersprungen,
       round(avg((data->>'sek')::int) filter (where type = 'scan_erkannt'))  as sek_bis_erkannt,
       round(avg((data->>'genauigkeit')::int) filter (where type = 'gps_erreicht')) as gps_genauigkeit_m
from events where not demo and data ? 'c' group by 1 order by 1;

-- 5) Rätsel
select data->>'f' as raetsel,
       count(*) filter (where type = 'raetsel_geloest') as geloest,
       count(*) filter (where type = 'raetsel_fehler')  as fehlversuche,
       count(*) filter (where type = 'hinweis')         as hinweise
from events where not demo and data ? 'f' group by 1 order by 3 desc;

-- Unpassenden Namen aus der Highscoreliste entfernen
-- delete from scores where name = 'HIER DEN NAMEN';
-- Löschwunsch eines Spielers
-- delete from events where player = 'HIER DIE ID';
-- Alte Daten löschen (mindestens alle 12 Monate)
-- delete from events where created < now() - interval '12 months';

-- Zurückgehaltene Highscore-Einträge ansehen
select id, created, name, points, minutes, grund from scores where not ok order by created desc;
-- Freigeben (Nummer einsetzen):  update scores set ok = true where id = 0;
