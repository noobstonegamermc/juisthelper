"""Holt die BSH-Gezeiten für Juist, Seeseite und schreibt gezeiten.json."""
import json, urllib.request

BASIS = "https://gezeiten.bsh.de/data"

def lade(url):
    with urllib.request.urlopen(url, timeout=60) as antwort:
        return json.load(antwort)

station = next(s for s in lade(f"{BASIS}/tides_overview.json")["gauges"]
               if s["seo_id"] == "juist_seeseite")
daten = lade(f"{BASIS}/DE_{station['bshnr'].rjust(5, '_')}_tides.json")

ereignisse = sorted(
    [e["timestamp"][:16].replace(" ", "T") + e["timestamp"][-6:], e["type"]]
    for jahr in daten["years"]
    for inhalt in jahr.values()
    for e in inhalt["hwnw_prediction"]["data"]
)
if not ereignisse:
    raise SystemExit("Keine Daten erhalten, alte Datei bleibt bestehen.")

with open("gezeiten.json", "w", encoding="utf-8") as datei:
    json.dump({"quelle": "BSH, CC BY 4.0", "ereignisse": ereignisse}, datei, separators=(",", ":"))
