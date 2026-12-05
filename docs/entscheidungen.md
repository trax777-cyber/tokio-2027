# Entscheidungen

Eine Zeile bis ein Absatz pro Entscheidung. Vorlage: `docs/design-guidelines.md`, Anhang A. Neueste zuerst.

## 2026-12-05 · Drive-Datei und Datenbank müssen immer identisch sein
Kontext:      Der Nutzer verlangt, dass der Drive-Datenstand immer mit dem GitHub-Datenstand übereinstimmt. Bisher wurden nur neue Orte ergänzt, Änderungen an bestehenden Orten (Beschreibungen, Warnungen) wären in Drive verloren gegangen.
Entscheidung: `tools/kompakt_ergaenzen.py` bekommt `--abgleich` (vergleicht Drive-Datei und `quelle/orte.json`, Exit 1 bei Abweichung) und `--ersetze` (ersetzt nur die Einträge geänderter Orte an Ort und Stelle). Nach jeder Änderung an der Datenbank wird abgeglichen, ergänzt oder ersetzt und erneut abgeglichen. Abweichungen, die nicht von meiner Änderung kommen (Handänderung in Drive), werden gemeldet statt überschrieben. Die Regel „nur neue Orte ergänzen“ gilt damit nicht mehr strikt: Einträge geänderter Orte werden ersetzt, der Rest bleibt unangetastet.
Alternativen: Datei jedes Mal komplett neu erzeugen (verworfen: überschreibt Handänderungen), Abgleich nur auf Zuruf (verworfen: Stand würde auseinanderlaufen).
Folgen:       Aktueller Stand geprüft: 204 Orte in Repo und Drive, keine Abweichung, die Drive-Datei (ID `1Uy7MMv9Pfs0zypHZ47Yp58jkiLMQ7MWg`) ist seit 25.11.2026 unverändert. Entfernte Orte müssen von Hand aus der Datei gestrichen werden. Für Handänderungen des Nutzers in Drive gibt es keine automatische Zusammenführung.

## 2026-12-05 · Jeder neue Ort wird sofort ins Repository gepusht
Kontext:      Der Nutzer liest die App am Handy über GitHub Pages und will neue Orte sofort sehen.
Entscheidung: Nach jedem hinzugefügten Ort (jedem Maps-Link) sofort bauen, testen, committen und auf `main` pushen, nicht sammeln. Datenbank und gebaute Dateien liegen im selben Commit. Danach die Drive-Ergänzung. Regel steht in `CLAUDE.md`.
Alternativen: Mehrere Orte bündeln (verworfen: Ort erscheint am Handy erst später).
Folgen:       Mehr kleine Commits. Die Veröffentlichung auf Pages läuft automatisch und braucht erfahrungsgemäß etwas Zeit, ihr Stand ist von der Prüfumgebung aus nicht abrufbar; am Handy hilft bei altem Stand ein Neuladen (Service Worker, `version.json`).

## 2026-12-05 · Drive-Kompaktfassung: nur neue Orte ergänzen
Kontext:      Der Nutzer will die Drive-Datei nicht mehr komplett neu erzeugen lassen, sondern nur um neue Orte ergänzen, der Rest soll unberührt bleiben. Maps-Links, die er im Chat einfügt, sollen in die App und in diese Datei.
Entscheidung: Neues Werkzeug `tools/kompakt_ergaenzen.py` fügt Einträge im Format des Generators in die passende Bezirksgruppe ein (Sortierung nach Kategorie und Name), erhöht den Gruppenzähler und aktualisiert Datum und Gesamtzahl in der Kopfzeile, überspringt vorhandene Orte (gleiche Maps-ID). Ablauf: Drive-Datei holen, ergänzen, neue Datei anlegen, alte in den Papierkorb. Ersetzt die frühere Regel „nur auf Zuruf ersetzen“ für diesen Fall. Der Test mit entfernten und wieder ergänzten Einträgen gibt bis auf die Zähler dieselbe Datei wie der Generator.
Alternativen: Datei komplett neu erzeugen (verworfen: überschreibt Handänderungen), Einträge von Hand einfügen (verworfen: fehleranfällig bei 100 KB).
Folgen:       Nachträgliche Änderungen an bestehenden Orten (neue Beschreibung, Warnungen) landen nicht mehr automatisch in der Drive-Datei. Die Kopfzeile ändert sich bei jeder Ergänzung (Datum, Anzahl), das ist die einzige Änderung außerhalb der neuen Einträge.

## 2026-12-05 · Drive-Kompaktfassung ist einziger Speicherort
Kontext:      Der Nutzer stellt klar: „Tokio 2027 – Orte.md“ wird nicht mit GitHub synchronisiert, der einzige Speicherort ist der Drive-Ordner „Tokyo“. Die Datei ist aus `quelle/orte.json` ableitbar, aber nicht im Repository gesichert.
Entscheidung: Vor jedem Ersetzen die aktuelle Drive-Datei lesen und gegen die frisch erzeugte vergleichen, damit Handänderungen nicht überschrieben werden. Alte Dateien nur in den Papierkorb, nie löschen. Ersetzen nur auf Zuruf. Regel steht in `CLAUDE.md`.
Alternativen: Datei zusätzlich ins Repository legen (nicht gewünscht), Datei nur noch von Hand pflegen (offen, siehe Rückfrage).
Folgen:       Drive-Papierkorb ist die einzige Versionssicherung. Aktueller Stand: ID `1Uy7MMv9Pfs0zypHZ47Yp58jkiLMQ7MWg`, seit dem Hochladen am 25.11.2026 unverändert (Größe und Änderungszeit geprüft).

## 2026-11-25 · Kompaktfassung mit Beschreibungen
Kontext:      Die Drive-Kompaktfassung war eine Tabelle ohne Beschreibungen, die Warnungen zu Unicorn Gundam und ART AQUARIUM waren dort nicht sichtbar.
Entscheidung: `tools/orte_md.py --kompakt` erzeugt statt der Tabellen eine Liste je Bezirk: Name, Kategorie, Bewertung, Maps-Link, darunter die Beschreibung. Adressen, Webseiten und Tabelog-Links bleiben in `orte.md`.
Alternativen: Tabelle mit Beschreibungsspalte (verworfen: Zeilen mit bis zu 1.200 Zeichen sind unlesbar), nur `orte.md` auf Drive (verworfen: Dateiname und Ordner der Kompaktfassung sind eingeführt).
Folgen:       Die Datei wächst von etwa 22 KB auf etwa 108 KB. Die Warnungen sind jetzt auch auf Drive sichtbar. `orte.md` bleibt unverändert, die GitHub Action ist nicht betroffen.

## 2026-11-25 · Fünf neue Orte (199 bis 203)
Kontext:      Der Nutzer schickte sechs Google-Maps-Links. Einer (Kiyosumi, Yakiniku) war schon als 198 vorhanden (gleiche Google-Orts-ID), die übrigen fünf sind neu.
Entscheidung: 199 Life Supermarket (Oshiage), 200 Ito-Yokado Kiba, 201 STAR CASE (Koenji), 202 MUSASHI JAPAN Minami Kappabashi (Messer), 203 Kappabashi Kitchen Supply Town. Kategorie „Shop“, die Straße als „Sehenswürdigkeit“. Daten per Google Maps (Playwright), Beschreibungen per Websuche, Widersprüche und Unbestätigtes im Text benannt. Kein Tabelog-Link (kein Lokal).
Alternativen: Kiyosumi doppelt anlegen (verworfen: Duplikat der Orts-ID), Supermärkte in einer eigenen Kategorie (verworfen: Kategorie „Markt“ steht für den Tsukiji-Markt, Filterchips nicht erweitert).
Folgen:       204 Orte. Öffnungszeiten und Preise stammen aus Listings. Dass Daiso und Kinokuniya im Ito-Yokado Kiba sind, steht nur im Google-Verzeichnis. Steuerfreier Einkauf bei Life nicht bestätigt. Webadressen nach Google-Anzeige ergänzt (nur Domain), nicht geöffnet. Getestet in headless Chromium: 204 Orte, keine Konsolenfehler, Suche findet die neuen Orte.

## 2026-11-13 · Windows-Einrichtung für C:\AI\Tokio2027
Kontext:      Der Nutzer arbeitet auf einem neuen Windows-PC. Die Prüfumgebung (Linux, Cloud) kann nicht nach `C:\AI` schreiben.
Entscheidung: `tools/windows-einrichten.ps1` lädt `Tokio-2027-offline.html` von raw.githubusercontent.com nach `C:\AI\Tokio2027\Tokio 2027.html`, sichert die vorige Fassung, schreibt `Aktualisieren.bat` und eine Desktop-Verknüpfung. Anleitung: `docs/windows-datei.md`. Skript nur ASCII, damit PowerShell 5 ohne BOM nichts verfälscht.
Alternativen: Datei von Hand kopieren (in der Anleitung als Ausweichweg), Installer oder Electron-App (verworfen: neue Abhängigkeiten, Offline-Pflege).
Folgen:       Merkliste liegt im Browser pro Dateipfad und Browser und ist auf dem neuen PC leer; Übernahme über „Merkliste teilen“ und `#m=…` an die lokale Datei-Adresse (nur Merkliste, keine Besucht-Markierungen und Notizen). Skript, Verknüpfung und `file:///`-Adressen sind unter Windows nicht getestet.

## 2026-11-10 · Wegfallende Orte bleiben, aber deutlich vermerkt
Kontext:      Unicorn Gundam (Odaiba, Abbau laut Berichten am 31. August 2026) und ART AQUARIUM MUSEUM (Ginza Mitsukoshi, Ausstellung endet laut Bericht am 6. Januar 2027) sind zur Reise im Juli 2027 voraussichtlich nicht mehr verfügbar.
Entscheidung: Beide Orte bleiben in der Liste, die Beschreibung beginnt mit „ACHTUNG, VERMUTLICH NICHT MEHR VORHANDEN“ bzw. „ACHTUNG, VERMUTLICH BIS JULI 2027 GESCHLOSSEN“, danach der Grund und die Bitte um Prüfung. Die Kompaktfassung auf Drive enthält keine Beschreibungen, der Hinweis ist dort also nicht sichtbar.
Alternativen: Orte entfernen (verworfen: Entscheidung des Nutzers), eigenes Datenfeld mit Warnzeichen in der App (nicht gebaut: größerer Eingriff für zwei Orte).
Folgen:       Beide Orte erscheinen weiter auf der Karte und in Suche und Filter. Die Warnung steht nur im Beschreibungstext des Detailblatts, nicht in der Liste. Bei Bestätigung des Fortbestands (oder neuem Standort) Text anpassen.

## 2026-11-10 · Beschreibungen der 90 Orte mit langem Text geprüft und überarbeitet
Kontext:      Die 90 Orte mit längeren Texten (Google-Sätze, eigene Notizen, Texte aus früheren Sitzungen) waren nicht gegen Quellen geprüft. Vorgabe: Vorhandenes bleibt, wo es stimmt, Fehler werden korrigiert, praktische Angaben ergänzt.
Entscheidung: Pro Ort eine Websuche. Bei 45 Orten steht die Prüfung als Ergänzung hinter dem alten Text, bei 45 ist der Text ersetzt (falsche, veraltete oder unlesbare Vorlage). In den ersetzten Texten stehen die früheren Aussagen, die ich nicht bestätigen konnte, ausdrücklich als „früherer Text“ oder „nicht bestätigt“. Ersatzschreibungen wie „ue“ und „ae“ sind zu Umlauten korrigiert, abgeschnittene englische Google-Texte (Gyoza no Fukuho, Ryu Sushi, Sarashina Nunoya, Tempura Abe) durch deutsche Fassungen ersetzt.
Gefunden: (1) ART AQUARIUM MUSEUM: Die Ausstellung im Ginza Mitsukoshi endet laut Bericht am 6. Januar 2027, für Juli 2027 voraussichtlich nicht mehr verfügbar. (2) BEAMS fennica liegt laut Time Out im 5. Stock des BEAMS-JAPAN-Gebäudes, nicht an einem getrennten Ort. (3) Onitsuka Tiger Omotesando ist nicht mehr der weltweit größte Laden, der steht seit 10. Juli 2026 in Shinjuku. (4) Ameyoko: „rund 400 Läden“ fand ich nirgends, 400 m ist die Länge. (5) Kayanoya: „120 Jahre“ ist überholt (seit 1893). (6) Shitamachi Museum: Renovierungsnotiz überholt, seit 2025 wieder offen. (7) Azabudai Hills: Der Torch Tower in Nihonbashi soll 2027 höher werden als der Mori JP Tower. (8) Pikachu Sweets (Ikebukuro) ist laut Pokémon-Seite vorübergehend geschlossen. (9) Nintendo Museum: Tickets nur per Verlosung, Café nur mit Ticket. (10) Nicht bestätigt: Kurihara Tofu, Rumble Crumble Jingumae, Ciest, KINTO „seit 1972“, Doujan Biyori Kichijoji, Bam Bi Nishi-Shinjuku (nur Eröffnungsmeldung), ROTOTO (2014, Ishii), Motsu-ni bei Okada.
Alternativen: Nur Zeiten ergänzen (verworfen: dann bleiben Fehler stehen), alles neu schreiben (verworfen: Verlust von Wissen aus früheren Sitzungen).
Folgen:       Texte bis rund 1.200 Zeichen (teamLab); das Detailblatt zeigt sie vollständig, bei 320 px getestet (kein Überlauf). Zeiten, Preise und Fahrpläne sind Stand der Quellen und ändern sich. Die Webseiten der Orte wurden nicht direkt geöffnet, manche Quellen sind Reiseblogs oder Buchungsportale.

## 2026-11-10 · Beschreibungen für 84 kurz beschriebene Orte geprüft und ergänzt
Kontext:      84 Orte hatten nur einen kurzen Text (meist Google-Satz, einige eigene Kurznotizen). Der Altbestand soll bleiben, aber verlässlicher und praktischer werden.
Entscheidung: Pro Ort eine Websuche, der alte Text bleibt vorn, dahinter steht eine deutsche Ergänzung nur mit Angaben, die mindestens eine nachvollziehbare Quelle trägt (offizielle Seiten, Stadt- und Präfekturseiten, Time Out, Tabelog, Fachmedien). Widersprüche sind benannt („Quellen uneinig“, „bitte prüfen“), Nichtbestätigtes wird als solches gesagt. Zeiten und Preise sind Stand der Quellen, nicht der Orte.
Gefunden: (1) Tsukiji Outer Market: Der Google-Text spricht von der Thunfisch-Auktion, die seit 2018 in Toyosu stattfindet. (2) Unicorn Gundam: laut Berichten vom Juni 2026 sollte die Statue am 31. August 2026 abgebaut werden, Bestätigung fehlt. (3) Toyokawa Inari: Die Füchse sind buddhistisch, der Google-Text sagt „Shinto“. (4) Ameya ist laut Quellen ein Imbiss zum Mitnehmen, kein Café zum Sitzen. (5) Meiji Jingu: Die Irisblüte im Innengarten ist im Juli vorbei. (6) 485 TOKINI CASTELLA: Die Suche fand nichts, der Hinweis steht im Text.
Alternativen: Alte Texte ersetzen (verworfen: Vorgabe war, Vorhandenes zu behalten), Fakten aus dem Gedächtnis ergänzen (verworfen: Risiko falscher Angaben).
Folgen:       Die Texte sind länger (bis rund 600 Zeichen). Gebäude, Öffnungszeiten, Eintritte und Fahrpläne ändern sich, besonders bei Fähren (Aoshima, Tashirojima), Seilbahn (Mitake) und Burgen; vor der Reise offiziell prüfen. Die Orte mit langem Text sind im nächsten Eintrag geprüft. Webseiten der Orte wurden nicht direkt geöffnet.

## 2026-11-10 · Beschreibungen für 24 dünn beschriebene Orte
Kontext:      11 Orte hatten keine Beschreibung, 13 nur ein Wort oder „Aus popeye“. Vorhandene Angaben sollen bleiben.
Entscheidung: Alle 24 per Websuche ergänzt, der alte Text steht am Anfang („Aus popeye.“, „Ramen.“ usw.). Nur aufgenommen, was mehrere Quellen oder eine Fachseite (Präfektur Shiga, Time Out, Tabelog, Hanako) tragen. Unsichere Angaben sind im Text markiert („bitte prüfen“, „laut …“). Bei ARC, Day, things.YANAKA, Fumigrafico und McLean KIOSK fand die Suche nichts Belastbares: dort steht nur Typ und Lage plus der Hinweis, dass nichts gefunden wurde.
Alternativen: Beschreibung aus dem Namen ableiten oder aus ähnlichen Läden übernehmen (verworfen: erfindet Fakten).
Folgen:       Öffnungszeiten und Preise stammen aus Listings und können veralten, die Seiten der Lokale wurden nicht direkt geöffnet. Die übrigen 175 Orte haben Texte (meist von Google, teils englisch) und wurden nicht neu geprüft.

## 2026-11-10 · Filter-Knopf zeigt die Trefferzahl
Kontext:      Der Knopf „Fertig“ im Filterblatt sagte nicht, was der Filter ergibt. Das Blatt deckt die Liste ab, die Wirkung blieb unsichtbar. Die Mischsprache der Beschreibungen (Punkt 3 der Gestaltungskritik) ist bewusst kein Mangel mehr.
Entscheidung: Der Knopf heißt „n Orte anzeigen“, bei 1 „1 Ort anzeigen“, bei 0 „Keine Treffer – Filter ändern“. Die Zahl wird in `renderAll` aktualisiert (`renderDoneLabel`), also nach jeder Filteränderung, auch bei Zurücksetzen und Suche.
Alternativen: Zahl neben dem Titel „Filter“ (verworfen: weit weg vom Knopf, der sie auslöst), Knopf bei 0 sperren (verworfen: Schließen muss immer gehen).
Folgen:       Bei 0 Treffern bricht der Text bei 320 px auf zwei Zeilen um (58 px hoch, kein Überlauf). Gezählt wird nach Kategorie-Chips, Region, Bezirk, Bewertung, Besucht-Filter und Suche, nicht für die Merkliste. Getestet in headless Chromium (390, 320 px): Zahl 199, 65 bei „ab 4,5“, Keine Treffer, keine Konsolenfehler. Echte Geräte und Bildschirmleser nicht getestet (die Textänderung wird nicht angesagt, kein `aria-live`).

## 2026-11-09 · Phase 3 des Design-Vorschlags: Gruppenpunkte auf der Karte, Restwerte auf der Skala
Kontext:      Auf der Handy-Karte überlagerten sich die Punkte in Tokio so stark, dass man einzelne nicht traf. Außerdem standen nach Phase 1 noch Eckradien 3, 4, 8, 9, 12 px, neun streunende Schriftgrößen und Abstände wie 3, 5, 7, 9, 11, 13, 14, 18 px im CSS.
Entscheidung: (1) Gruppenpunkte: Unter Zoom 15 werden Orte, die auf dem Bildschirm in dieselbe 60-px-Zelle fallen, zu einem dunklen Kreis mit Zahl (Radius 12 bis 18 px je nach Anzahl, eigene Zeichenroutine im Canvas). Antippen zoomt auf die Mitglieder (höchstens Zoom 16), der Hinweis lautet „n Orte – antippen zum Vergrößern“. Gemerkte Orte und der geöffnete Ort bleiben immer einzeln, bei höchstens 12 Orten (z. B. Merkliste) gibt es keine Gruppen. (2) Restwerte: Radien 2, 3, 9 px → `--r-pill`, 4 px → `--r-s`, 8 und 12 px → `--r-m`; Schrift 12,5 → 12, 13 und 13,5 → 14, 17 → 18, 20 → 22 px, neue Tokens `--fs-ui` (15 px, Schalter und Logo-Zeichen) und `--fs-glyph` (19 px, Stempel und Tab-Zeichen); Abstände: neue Halbschritte `--s-0` 2 px, `--s-1h` 6 px, `--s-2h` 10 px (bisher 32 Stellen, unverändert), 3 und 5 → 4, 7 → 8, 9 → 10, 11 und 13 → 12, 14 und 18 → 16 px. Ausnahmen bleiben: Quellenangabe der Karte 11 px, Abstände 20, 22, 48 px.
Alternativen: Plugin `leaflet.markercluster` (verworfen: zusätzliche Dateien für Offline und Ein-Datei-Fassung, vertragen sich nicht mit den Formen im Canvas), Gruppen nur nach Kategorie (verworfen: macht mehr Punkte statt weniger), weitere Dichte-Optionen und Dunkel-Feinheiten (nicht umgesetzt: im Dunkelmodus gab es keinen konkreten Mangel, Dichte war nur eine Option).
Folgen:       Gruppen sind wie die Einzelpunkte nicht per Tastatur erreichbar (die Liste bleibt die Alternative). Die Zellen sind ein Raster, zwei nahe Orte an einer Zellgrenze können getrennt bleiben. Einzelne Abstände wurden um 1 bis 2 px verschoben (Listenzeilen etwas niedriger, Kopfzeile und Filterknopf etwas höher), sonst sichtbar nur die Karte. Getestet in headless Chromium (390, 320, 1280, 1600 px, hell und dunkel): keine Konsolenfehler, kein Überlauf, nichts unter 12 px, Tippflächen mindestens 44 px, Zählung 199 auf jeder Zoomstufe. Echte Geräte, Kartenkacheln und Bildschirmleser nicht getestet.

## 2026-11-09 · Phase 2 des Design-Vorschlags: ruhigere Knöpfe, SVG-Symbole, Zusatzmodi, Drei-Spalten
Kontext:      Phase 1 hat Tokens eingeführt, ohne etwas sichtbar zu ändern. Phase 2 macht die Oberfläche ruhiger und schließt Lücken (Symbole je nach Gerät verschieden, keine Systemmodi für Kontrast, Detail überdeckte auf großen Bildschirmen die Karte).
Entscheidung: (1) Chips, Segmente und Zweitknöpfe tonal: Fläche `--paper-2`, Rand `--line`, Hover mit stärkerem Rand. Felder, Auswahl, Schalter („Merken“, „Besucht markieren“, „Besuchte Orte ausblenden“) und „Kopieren“ behalten `--line-strong`. (2) Stern, Kreis, Haken und Pfeil als Inline-SVG (`ICON`), für Hilfsmittel versteckt, immer mit Wort. (3) `prefers-contrast: more`: dunklerer Zweittext und kräftigere Ränder (hell und dunkel, auch bei erzwungenem Thema). `forced-colors: active`: Systemfarben, Ränder, Gewähltes in Highlight. (4) `scroll-padding` an den Scrollcontainern, damit der Fokusring nicht am Rand abgeschnitten wird (die Tab-Leiste überdeckt nichts, sie ist Teil des Layouts). (5) Ab 1440 px liegt das Detail neben der Karte (`.app` bekommt rechts Platz, Karte wird schmaler, `invalidateSize` und Zentrierung ohne Seitenversatz), unter 1440 px bleibt es die Seitenleiste darüber.
Alternativen: Alle Ränder tonal machen (verworfen: Eingabefelder brauchen 3:1 nach WCAG 1.4.11), Detail immer in eigener Spalte (verworfen: unter 1440 px bleibt zu wenig Karte), Symbolschrift statt SVG (verworfen: neue Datei, Offline-Pflege).
Folgen:       Chips, Segmente und Zweitknöpfe haben jetzt keinen 3:1-Rand mehr; sie sind durch Text, Form und Gewählt-Zustand erkennbar (Textkontrast gemessen: kein Wert unter 4,5:1). `:has()` wird gebraucht (Safari ab 15.4); in älteren Browsern liegt das Detail wie zuvor über der Karte. Getestet in headless Chromium (390, 320, 1280, 1439, 1440, 1600 px; hell, dunkel, `contrast: more`, `forced-colors`): keine Konsolenfehler, kein Überlauf, keine Schrift unter 12 px, keine Tippfläche unter 40 px, Kartenbreite bei 1440 px 979 → 544 → 979. Echte Geräte, Windows-Kontrastdesign und Bildschirmleser nicht getestet. Noch offen (Phase 3): Eckradien 3, 4, 8, 9 px, streunende Schriftgrößen, Gruppenpunkte in Tokio.

## 2026-11-09 · Phase 1 des Design-Vorschlags: Tokens statt Einzelwerte
Kontext:      Der Code hatte keine Abstands-Tokens, acht Eckradien, zwölf Schriftgrößen in px und verstreute z-index-Werte. Änderungen waren dadurch teuer und fehleranfällig. Vorschlag: `docs/design-vorschlag.md`.
Entscheidung: Neue Tokens im ersten `:root`-Block: Abstand `--s-1…6` (4, 8, 12, 16, 24, 32 px), Radius `--r-s/m/l/pill` (6, 10, 18, 999 px), Schrift `--fs-label/small/text/h3/title/h2/title-lg` in rem (12, 14, 16, 18, 22, 24, 26 px bei Standardeinstellung), Ebenen `--elev-1/tip/2` und `--z-map/chip/scrim/sheet/toast/legend`. Die hartkodierten Werte im CSS sind durch Tokens ersetzt, alle übrigen Schriftgrößen in rem umgerechnet. Keine sichtbare Änderung: 12 Screenshots (Handy 390 und 320 px, Laptop 1280 und 1600 px, hell und dunkel, Liste, Detail, Filter, Karte, Merkliste) sind vorher und nachher Pixel für Pixel identisch.
Alternativen: Gleich die streunenden Werte auf die Skala bringen (verworfen: wäre sichtbar und gehört in Phase 2), Tokens in eine eigene CSS-Datei (verworfen: eine Quelldatei, wie bisher).
Folgen:       Die Schrift folgt jetzt einer geänderten Standardschrift des Browsers (Test: Standard 20 px, Titel 22 → 27,5 px). Auf iPhone und Android nicht getestet. Offen für Phase 2: Eckradien 3, 4, 8, 9 px, Schriftgrößen 11, 12,5, 13, 13,5, 15, 17, 19, 20 px (jetzt als rem-Literale), Abstände wie 6, 10, 14, 18, 22 px. Echte Geräte und Bildschirmleser nicht getestet.

## 2026-11-05 · Gestaltungskritik umgesetzt: Formen, Tippflächen, Laptop-Karte, Kleinigkeiten
Kontext:      Die Gestaltungskritik (Handy 390/320 px, Laptop 1280 px, hell und dunkel) fand: Karten-Punkte nur über Farbe unterscheidbar, Textknöpfe „Bearbeiten“ und „Hinzufügen“ nur 20 px hoch, Kontrollkästchen im Filter 22 px, Seitenleiste verdeckt Legende und Hinweis der Karte, Hinweistext und Legende fressen Platz auf der Handy-Karte, Namen brechen mitten im Wort um, Suchfeld-Hinweis wird bei 320 px abgeschnitten.
Entscheidung: Karten-Punkte als Formen je Gruppe (Kreis Essen, Raute Café/Museum/Hotel, Quadrat Shop/Sehenswertes, Dreieck Schreine/Tempel/Parks) in Canvas, Legende mit denselben Formen. `.link-btn` hat 44 px Tippfläche (Polster, ausgeglichen durch negativen Rand). „Besuchte Orte ausblenden“ ist ein Schalter im Stil der anderen (44 px, `aria-pressed`). Laptop: Legende als Spalte links, Quellenangabe der Karte links unten, Hinweis unter der Karte weicht der Seitenleiste aus (`:has`). Handy: Hinweistext kurz („199 Orte · 23 außerhalb Tokios – alle zeigen“). Kleinigkeiten: `text-wrap: pretty` beim Namen, Suchhinweis „Name, Stadtteil …“, Knopf „Zur Liste“ in der leeren Merkliste, „Besucht markieren“ statt „Als besucht markieren“ (eine Zeile).
Alternativen: Cluster-Punkte bei Gedränge (nicht gebaut, eigener Punkt), Legende einklappbar (verworfen: ein Tipp mehr), Namen mit hartem Zeilenumbruch verhindern (verworfen: ändert die Anzeige der Namen).
Folgen:       Dreieck und Raute wirken bei gleichem Radius größer bzw. kleiner, deshalb sind ihre Maße angepasst (Raute 1,3 ×, Quadrat 0,92 ×, Dreieck 1,25 ×). Die Handy-Legende bleibt zweizeilig. Im Test (headless Chromium): keine Konsolenfehler, kein Überlauf bei 320 px, keine Textgröße unter 12 px, keine Tippfläche unter 40 px im Liste- und Detailblatt. Echte Geräte, Bildschirmleser und die Kartenkacheln nicht getestet. Das Kontrast-Werkzeug zeigt in der Spalte „Ist“ noch alte Werte.

## 2026-11-04 · Tabelog-Link bei Restaurants und Cafés
Kontext:      Für Essen und Cafés ist Tabelog (Bewertungen, Öffnungszeiten, Reservierung) hilfreicher als die Lokal-Webseite. Das Feld „website“ ist aber schon mit der eigenen Seite des Lokals belegt.
Entscheidung: Neues optionales Feld `tabelog` in `orte.json` und ein Knopf „Tabelog ↗“ im Detailblatt (Stil „Pille“, 44 px, Wort plus Zeichen, hinter „Website“). Fehlt das Feld, erscheint kein Knopf. `orte.md` listet den Link mit. 64 von 70 Lokalen (Essen, Café) haben einen Link, gefunden per Websuche und gegen Adresse und Gegend abgeglichen. Bei 5 unsicheren (Le Bois, McLean, Solatsuki, TORAYA Akasaka, Craft soy milk factory) bleibt das Feld leer, bei „Bon“ (Ryusen) wurde nichts gefunden. Bei Kiyosumi (Yakiniku) stand der Tabelog-Link bisher in „website“, jetzt in `tabelog` (keine eigene Webseite bekannt).
Alternativen: Link in „website“ überschreiben (verworfen: eigene Webseiten gehen verloren), nur in `orte.json` ohne Knopf (verworfen: in der App unsichtbar).
Folgen:       Tabelog-Seiten waren von der Prüfumgebung nicht abrufbar, die Links sind nicht geöffnet worden (zwei, Raimon Sansada und Shibadaimon Sarashina Nunoya, sind aus der japanischen Adresse in die englische /en/-Form umgeschrieben). Links können veralten, wenn ein Lokal schließt oder umzieht. Neue Lokale bekommen ihren Tabelog-Link beim Anlegen per Websuche. Auf echten Geräten nicht getestet.

## 2026-10-13 · Überlauf bei 320 px, Statuszeile 12 px, Manifest ohne Ortszahl
Kontext:      Bei 320 px Breite scrollte die Seite 4 px zu weit (Suchzeile und Filter-Knopf drückten die Grid-Spalte von `.tools` breiter). `.status` hatte 12,5 px, das Manifest nannte „179 Orte“.
Entscheidung: `.tools` bekommt `grid-template-columns: minmax(0, 1fr)`, `.status` 12 px, Manifest-Text ohne Zahl.
Alternativen: Chips-Zeile kürzen (verworfen: nicht die Ursache).
Folgen:       Gemessen in headless Chromium bei 320 und 1280 px: kein Überlauf, keine Konsolenfehler. Echte Geräte nicht getestet.

## 2026-10-13 · Bildschirmleser-Texte, Merkliste teilen, Update-Hinweis für die Mac-Datei
Kontext:      Sterne, Trefferzahl und Tabs waren für Bildschirmleser schlecht benannt, die Merkliste ließ sich nicht weitergeben (jede Person hatte ihre eigene), und die Mac-Datei musste von Hand ersetzt werden.
Entscheidung: Unsichtbare Texte (`.sr`), `lang="ja"` für japanische Textstücke, `aria-live` an der Trefferzahl, Tabs mit Pfeiltasten und `aria-controls`, `inert` für den Hintergrund bei modalen Blättern. Merkliste teilen per Teilen-Menü oder Zwischenablage, dazu ein Link mit `#m=<Ortsnummern>`, der nach Bestätigung die Orte übernimmt (Notizen nicht). Die Ein-Datei-Fassung prüft per `version.json` auf Updates und bietet den Download an; Ersetzen bleibt Handarbeit, weil eine Seite sich nicht selbst überschreiben darf.
Alternativen: Gemeinsame Merkliste auf einem Server (verworfen: bräuchte Konten und Hosting), Chrome-only „File System Access“ zum Überschreiben (verworfen: nur ein Browser, Berechtigung bei jeder Sitzung).
Folgen:       Ortsnummern (`id`-Präfix) dürfen sich nie ändern, sonst zeigen alte Links auf falsche Orte. Mit echten Bildschirmlesern und Geräten nicht getestet.

## 2026-10-13 · Karten-Punkte größer und Offline-Betrieb
Kontext:      Karten-Punkte hatten 13 px Durchmesser und genau diese Trefferfläche. Ohne Netz startete die App nicht (Schriften und Karten-Bibliothek kamen von fremden Servern, kein Service Worker).
Entscheidung: Punkte in Canvas mit 10 px Trefferfläche, Radius nach Zoom 8/10/12 px. Schriften und Leaflet im Repository unter `vendor/`, Service Worker `sw.js` (App-Hülle vorab ablegen, Start online zuerst aus dem Netz, sonst aus dem Speicher), Ein-Datei-Fassung `Tokio-2027-offline.html` für den Mac. `sw.js` und die Ein-Datei-Fassung entstehen in `quelle/build.py`, die Version ergibt sich aus den Dateiinhalten.
Alternativen: Kartenkacheln ebenfalls zwischenspeichern (verworfen: Esri-Server war in der Prüfumgebung nicht erreichbar, ob er CORS erlaubt, ist unbekannt, ein falscher Versuch würde die Karte zerstören), Radius immer 12 px (verworfen: im Überblick verschwimmt Tokio).
Folgen:       Kartenhintergrund ist offline nicht verfügbar (Hinweis erscheint). Die Wartezeit für neue Fassungen beträgt bei schlechter Verbindung bis zu 4 s. Jeder neue Build erzeugt neue `sw.js` und `Tokio-2027-offline.html`, beide gehören ins Repository. Nicht auf echten Geräten getestet.

## 2026-10-13 · Zurück-Taste schließt das Blatt
Kontext:      Die Android-Zurück-Taste und die iPhone-Wischgeste verließen die App, auch wenn ein Blatt offen war.
Entscheidung: Beim Öffnen von Detail oder Filter ein Eintrag im Browser-Verlauf (`pushState`), bei Zurück schließt nur das Blatt. Schließt die App das Blatt selbst (Knopf, Esc, Hintergrund), nimmt sie den Eintrag mit `history.back()` zurück und ignoriert dessen `popstate`. Wird das Blatt währenddessen neu geöffnet, legt sie den Eintrag danach an. Zusätzlich: das verzögerte Verstecken nach dem Schließen wird bei erneutem Öffnen abgebrochen (vorher konnte ein schnelles Wiederöffnen sofort wieder verschwinden).
Alternativen: Hash-URLs (`#ort-123`, verworfen: ändert die Adresse und bräuchte Aufräumen beim Start), kein Verlaufseintrag (so war es vorher).
Folgen:       Zurück am Anfang verlässt die App wie üblich. Auf echten Geräten nicht getestet.

## 2026-10-13 · Laptop-Layout in die App übernommen (ab 1024 px)
Kontext:      Am Laptop war nur eine schmale Spalte mit Tabs sichtbar, Karte und Liste nie zugleich.
Entscheidung: Zwei Spalten (Liste 380 bis 460 px, Karte), Detail als Seitenleiste ohne Abdunkeln, Karte-Tab entfällt, Tab-Leiste bleibt links unten. Zoom und Übersicht der Karte links. Merkliste zeigt gemerkte Orte auf der Karte. `docs/soll.css` entfernt, weil alles umgesetzt ist.
Alternativen: Detail weiter als Blatt von unten (verworfen: verdeckt Liste und Karte), Tabs oben (verworfen: ändert die Bedienung vom Handy).
Folgen:       Beim Wechsel des Orts während des Bearbeitens fragt die App vor dem Verwerfen (Seitenleiste bleibt sonst offen und überschriebe nichts stillschweigend). Das Filterblatt bleibt ein Blatt von unten mit Abdunkeln. Karten-Kacheln im Test nicht geladen, nur Punkte, Zoom und Verhalten geprüft.

## 2026-10-13 · Schrift und Zustände in die App übernommen
Kontext:      Fließtext 15 px und Kleinstes 10 bis 11,5 px, keine Hover- und Gedrückt-Zustände, japanische Namen in Zufallsschrift.
Entscheidung: Basis 16 px (Zeilenhöhe 1,5), Zweittext 14 px, Zähler und Etiketten 12 px, Leaflet-Hinweis 11 px (Pflichtangabe, bleibt knapp unter 12). Ersatzschriften Hiragino Sans, Yu Gothic, Noto Sans JP. Hover nur bei Mausgeräten und nicht auf aktiven Elementen, Gedrückt 97 %, Gesperrt 45 %, alles ohne Bewegung bei „Bewegung reduzieren“.
Alternativen: Hover auch auf aktive Elemente (verworfen: die Auswahlfarbe verschwände unter dem Mauszeiger, so war es in `soll.css` zunächst angelegt).
Folgen:       Zeilen werden höher, weniger Orte pro Bildschirm. Laptop-Layout, Karten-Punkte und Code-Punkte bleiben offen. `.status` (12,5 px) bewusst nicht auf 12 gesenkt.

## 2026-10-13 · Farben und Tippflächen in die App übernommen
Kontext:      Fünf Farbpaare lagen unter dem WCAG-Ziel, mehrere Bedienelemente unter 40 px.
Entscheidung: `--vermillion`, `--gold`, `--focus` angepasst, `--line-strong` neu (hell/dunkel). Ränder der Bedienelemente und der ungemerkte Stern nutzen die neuen Werte. Mindesthöhen: Chip 40, Tab 56, Schließen/Pille/Knöpfe 44, kleiner Knopf 40, Karten-Zoom 44.
Alternativen: `soll.css` als Zusatz anhängen (verworfen: zwei Quellen für dieselben Werte).
Folgen:       Schrift, Zustände, Laptop-Layout und Code-Punkte bleiben offen. Karten-Punkte (JavaScript) nicht angepasst. Echte Geräte noch nicht getestet.

## 2026-10-13 · Design-Leitfaden beschreibt Ist und zeigt Soll, ändert die App nicht
Kontext:      Die App wird von Familie genutzt, ein Design-Leitfaden fehlte.
Entscheidung: Schlanker Leitfaden (ca. 10 Seiten) im Repository, Ziel-Design als `docs/soll.css`, Beispiele als `docs/design-beispiele.html`. Die App bleibt unverändert, bis das Soll bewusst übernommen wird (Farben und Tippflächen: siehe oben).
Alternativen: Notion-Seite (verworfen: nicht neben dem Code versioniert), volle 12-Kapitel-Fassung (verworfen: zu groß für eine Ein-Datei-App).
Folgen:       Soll-Werte (Farben, Größen) sind noch nicht in der App. Übernahme nach Abschnitt 12 des Leitfadens.
