# Tokio 2027 – Arbeitsablauf

- Datenquelle: `quelle/orte.json`. App-Code: `quelle/app.src.html`.
- `index.html`, `sw.js` und `Tokio-2027-offline.html` nie direkt bearbeiten: `python3 quelle/build.py` erzeugt alle drei (Service-Worker-Vorlage: `quelle/sw.src.js`). Alle drei mit committen.
- Schriften und Leaflet liegen in `vendor/` (siehe `vendor/LIESMICH.md`), nichts von fremden Servern einbinden, sonst bricht der Offline-Start.
- Neuen Ort hinzufügen:
  1. Eintrag an `quelle/orte.json` anhängen (gleiche Felder, `id` = fortlaufende Nummer + Slug).
     Bei Essen und Cafés optional `tabelog` (englische Tabelog-Seite, per Websuche gefunden und gegen die Adresse geprüft). Nichts raten, im Zweifel leer lassen.
  2. `python3 quelle/build.py` und `python3 tools/orte_md.py` ausführen.
  3. Commit und Push auf `main`, und zwar nach jedem hinzugefügten Ort sofort (nicht sammeln), damit der Ort am Handy gleich lesbar ist. Die Datenbank (`quelle/orte.json`) und alle gebauten Dateien (`index.html`, `sw.js`, `Tokio-2027-offline.html`, `version.json`, `orte.md`) gehören in denselben Commit. GitHub Pages veröffentlicht automatisch (der Stand ist von hier aus nicht prüfbar, Pages ist gesperrt). Die GitHub Action `orte-md.yml` hält `orte.md` aktuell.
- Google Drive (Ordner „Tokyo“, ID `1EQibKV8NZg-K7Gs_1C3iePJjIRc6Kr9e`): die Datei „Tokio 2027 – Orte.md“ ist die kompakte Fassung.
  Sie wird mit `python3 tools/orte_md.py --kompakt <pfad>` erzeugt. Die Drive-Anbindung kann Dateien nicht überschreiben:
  alte Datei in den Papierkorb, neue mit gleichem Titel anlegen (`disableConversionToGoogleType: true`).
  Die Drive-Datei wird nicht mit GitHub synchronisiert und liegt nirgends sonst (nicht im Repository). **Ihr Datenstand muss immer identisch mit `quelle/orte.json` sein** (gleiche Orte, gleiche Einträge). Handänderungen an der Drive-Datei sonst nicht überschreiben.
  Nach jeder Änderung an `quelle/orte.json` (neuer Ort aus einem Google-Maps-Link, geänderte Beschreibung, Entfernen) im selben Arbeitsgang:
  1. Aktuelle Drive-Datei mit `download_file_content` holen.
  2. `python3 tools/kompakt_ergaenzen.py --abgleich <drive.md>` zeigt Abweichungen zur Datenbank (fehlt, nur in Drive, Inhalt abweichend).
  3. Neue Orte: `python3 tools/kompakt_ergaenzen.py <drive.md> <neu.md> <id-präfix> ...` (sortiert in die Bezirksgruppe ein, ändert nur Gruppenzähler und Kopfzeile). Geänderte Orte: `--ersetze <drive.md> <neu.md> <id-präfix> ...` ersetzt nur deren Eintrag. Entfernte Orte: den Eintrag in der Datei von Hand streichen und Zähler anpassen.
  4. `--abgleich` auf `<neu.md>` muss „0“ zeigen. Neue Datei mit gleichem Titel anlegen (Größe prüfen), alte in den Papierkorb (dort liegt die einzige Sicherung, nie endgültig löschen).
  Zeigt der Abgleich Abweichungen, die nicht von meiner Änderung stammen (z. B. Handänderung des Nutzers in Drive), nicht überschreiben, sondern dem Nutzer melden und fragen.
- Ortsdaten wie Sterne, Typ und Adresse: Google Maps per Playwright laden (Chromium mit `proxy: {server: $HTTPS_PROXY}`, Seite `https://www.google.com/maps/place/<Name>/data=!4m2!3m1!1s<hex>:<hex>?hl=en`, etwa 20 s warten, `innerText` lesen). Das klappt nicht immer (ERR_TOO_MANY_RETRIES), dann einzeln wiederholen.
  Koordinaten: aus `!3d…!4d…` im aufgelösten Link, sonst aus dem Plus Code der Seite.
- Design: `docs/design-guidelines.md` (Ist und Soll), `docs/design-beispiele.html` (Beispielseite), `docs/entscheidungen.md` (Entscheidungsprotokoll).
  Neue Oberflächenelemente richten sich nach dem Leitfaden: Token-Farben, Tippflächen mind. 40/44 px, nichts unter 12 px, Zeichen immer mit Wort. Kontrast prüfen mit `python3 tools/kontrast.py`.
- Ortsnummern: Das Präfix der `id` (z. B. `179-…`) darf sich nie ändern und muss eindeutig bleiben. Links zum Teilen der Merkliste (`#m=0.4.6`) und gemerkte Orte hängen daran.
- Mac-Datei: `Tokio-2027-offline.html` plus `version.json` entstehen mit `build.py`. Die Datei enthält einen Update-Hinweis, der `version.json` von raw.githubusercontent.com abfragt. Beides gehört mit ins Repository. Anleitung: `docs/mac-datei-aktuell-halten.md`.
