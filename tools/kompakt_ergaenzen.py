#!/usr/bin/env python3
"""Ergänzt die Drive-Kompaktfassung um neue Orte, ohne den Rest anzufassen.

Aufruf: python3 tools/kompakt_ergaenzen.py <drive-datei.md> <ausgabe.md> <id-präfix> [<id-präfix> ...]
Beispiel: python3 tools/kompakt_ergaenzen.py drive.md neu.md 204 205

Je Ort wird ein Eintrag im selben Format wie `orte_md.py --kompakt` in die passende Gruppe (Bezirk) einsortiert
(nach Kategorie und Name wie im Generator). Geändert werden sonst nur der Zähler in der Gruppenüberschrift und
die Kopfzeile „Stand: … · N Orte“. Vorhandene Orte (gleiche Maps-ID) werden übersprungen. Neue Gruppe: ans Ende."""
import json, pathlib, re, sys, datetime

root = pathlib.Path(__file__).resolve().parent.parent
data = {d["id"].split("-")[0]: d for d in json.loads((root / "quelle" / "orte.json").read_text(encoding="utf-8"))}
REST = "Außerhalb der 23 Bezirke"

def gruppe(d):
    if d["region"] != "Tokio": return "Außerhalb Tokios"
    if d["bezirk"] == REST: return "Tokio – außerhalb der 23 Bezirke"
    return d["bezirk"]

def maps(u):
    m = re.search(r"0x[0-9a-f]+:(0x[0-9a-f]+)", u or "")
    return f"https://maps.google.com/?cid={int(m.group(1), 16)}" if m else u

def md(t): return str(t).replace("|", "\\|").replace("\n", " ").strip()

def eintrag(d):
    kopf = f"**{md(d['name'])}** · {d['kategorie']}"
    if d.get("rating"): kopf += f" · ★ {d['rating']:.1f}".replace(".", ",")
    if d.get("googleUrl"): kopf += f" · [Maps]({maps(d['googleUrl'])})"
    z = [f"- {kopf}"]
    if d.get("beschreibung"): z.append(f"  {md(d['beschreibung'])}")
    return z

def schluessel(zeile):
    m = re.match(r"- \*\*(.+?)\*\* · ([^·]+?)(?: · |$)", zeile)
    return (m.group(2).strip(), m.group(1).lower()) if m else None

def main():
    quelle, ziel, ids = sys.argv[1], sys.argv[2], sys.argv[3:]
    zeilen = pathlib.Path(quelle).read_text(encoding="utf-8").split("\n")
    text = "\n".join(zeilen)
    neu = 0
    for i in ids:
        d = data[i.split("-")[0]]
        cid = maps(d["googleUrl"])
        if cid and cid in text:
            print(f"übersprungen (schon drin): {d['name']}"); continue
        g = gruppe(d); e = eintrag(d)
        kopf = next((n for n, z in enumerate(zeilen) if re.match(rf"## {re.escape(g)} \(\d+\)$", z)), None)
        if kopf is None:
            while zeilen and zeilen[-1] == "": zeilen.pop()
            zeilen += ["", f"## {g} (1)", ""] + e + [""]
        else:
            ende = next((n for n in range(kopf + 1, len(zeilen)) if zeilen[n].startswith("## ")), len(zeilen))
            pos = ende
            while pos > kopf + 1 and zeilen[pos - 1] == "": pos -= 1
            mein = (d["kategorie"], d["name"].lower())
            n = kopf + 1
            while n < pos:
                if zeilen[n].startswith("- "):
                    s = schluessel(zeilen[n])
                    if s and s > mein: pos = n; break
                n += 1
            zeilen[pos:pos] = e
            m = re.match(r"(## .+ \()(\d+)(\)$)", zeilen[kopf])
            zeilen[kopf] = f"{m.group(1)}{int(m.group(2)) + 1}{m.group(3)}"
        neu += 1; text = "\n".join(zeilen)
        print(f"ergänzt: {d['name']} -> {g}")
    anzahl = sum(1 for z in zeilen if z.startswith("- **"))
    heute = datetime.date.today().strftime("%d.%m.%Y")
    zeilen = [re.sub(r"^Stand: .* · \d+ Orte", f"Stand: {heute} · {anzahl} Orte", z) if z.startswith("Stand: ") else z for z in zeilen]
    pathlib.Path(ziel).write_text("\n".join(zeilen), encoding="utf-8")
    print(f"{neu} neu, {anzahl} Orte insgesamt -> {ziel}")

main()
