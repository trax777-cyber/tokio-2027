#!/usr/bin/env python3
"""Zeilen für die Notion-Datenbank "Tokyo" aus quelle/orte.json erzeugen.

  python3 tools/notion_zeilen.py <von> <bis>       JSON für notion-create-pages (Index, bis exklusiv)
  python3 tools/notion_zeilen.py --id <präfix> ..  nur diese Orte (z. B. 204)
  python3 tools/notion_zeilen.py --pruefsumme      Sollwerte für den Abgleich per SQL in Notion
"""
import json, re, sys, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
d = json.load(open(os.path.join(ROOT, 'quelle', 'orte.json'), encoding='utf-8'))
HINWEIS = {'161': 'Evtl. nicht mehr vorhanden', '185': 'Evtl. nicht mehr vorhanden'}  # bei neuen Warnungen ergänzen


def maps(u):
    m = re.search(r"0x[0-9a-f]+:(0x[0-9a-f]+)", u or "")
    return f"https://maps.google.com/?cid={int(m.group(1), 16)}" if m else u


def bez(o):
    if o['region'] != 'Tokio':
        return 'Außerhalb Tokios'
    return 'Tokio außerhalb der 23 Bezirke' if o['bezirk'] == 'Außerhalb der 23 Bezirke' else o['bezirk']


def zeile(o):
    p = {"Name": o['name'], "Kategorie": o['kategorie'], "Bezirk": bez(o),
         "Nr": int(o['id'].split('-')[0]), "Maps": maps(o['googleUrl'])}
    if o.get('rating'): p["Bewertung"] = o['rating']
    if o.get('beschreibung'): p["Beschreibung"] = o['beschreibung']
    if o.get('website'): p["Website"] = o['website']
    if o.get('tabelog'): p["Tabelog"] = o['tabelog']
    if o['id'][:3] in HINWEIS: p["Hinweis"] = HINWEIS[o['id'][:3]]
    return {"properties": p}


rows = [zeile(o) for o in d]
a = sys.argv[1:]
if a and a[0] == '--pruefsumme':
    m = ''.join(r['properties']['Maps'] for r in rows)
    print('COUNT', len(rows), '| SUM(Nr)', sum(r['properties']['Nr'] for r in rows),
          '| SUM(Bewertung)', round(sum(r['properties'].get('Bewertung', 0) for r in rows), 1),
          '| SUM(LENGTH(Beschreibung))', sum(len(r['properties'].get('Beschreibung', '')) for r in rows),
          '| SUM(LENGTH(Maps))', len(m))
elif a and a[0] == '--id':
    sel = [r for r, o in zip(rows, d) if any(o['id'].startswith(x) for x in a[1:])]
    print(json.dumps(sel, ensure_ascii=False, separators=(',', ':')))
else:
    print(json.dumps(rows[int(a[0]):int(a[1])], ensure_ascii=False, separators=(',', ':')))
