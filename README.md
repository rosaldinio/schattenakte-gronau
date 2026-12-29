# Schattenakte Gronau – Die stehenden Uhren

Ortsbasiertes Detektivspiel für Gronau (Leine). Kein offizielles Angebot der Stadt.

`index.html` ist das fertige Spiel. Nicht direkt bearbeiten.

Bauen: in `src/` `npm install`, dann `python3 media.py` (braucht Python mit Pillow).
Referenzfotos für die Erkennung: `src/refs/<Ortsnummer>.jpg`.

## Statistik und Highscores

1. Supabase-Projekt anlegen (Region Frankfurt).
2. Im SQL Editor `supabase/setup.sql` ausführen.
3. In `config.js` Project URL, Publishable Key und Kontakt eintragen. Niemals den Secret- oder service_role-Key.

Auswertungen: `supabase/auswertung.sql`.
