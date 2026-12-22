import urllib.request
import json
from datetime import datetime
from zoneinfo import ZoneInfo

host = ".".join(["data", "explore", "star", "fr"])
url = "https://" + host + "/api/explore/v2.1/catalog/datasets/tco-bus-circulation-passages-tr/records?where=nomcourtligne%3D%2277%22%20AND%20nomarret%3D%22Beausoleil%22%20AND%20sens%3D1&order_by=depart%20ASC&limit=4"
data = json.loads(urllib.request.urlopen(url).read().decode())
buses = data.get("results", [])

if not buses:
    cards = "<h2>Aucun bus prévu</h2>"
else:
    parts = []
    for b in buses:
        dt = datetime.fromisoformat(b["depart"]).astimezone(ZoneInfo("Europe/Paris"))
        h = dt.strftime("%H:%M")
        p = "● Temps réel" if b.get("precision") == "Temps réel" else "○ Horaire théorique"
        dest = b["destination"]
        parts.append(f'<div><div class="heure">{h}</div><div class="dest">Vers {dest}</div><div class="type">{p}</div></div>')
    cards = "".join(parts)

now = datetime.now(ZoneInfo("Europe/Paris")).strftime("%H:%M")
html = f"""<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><style>
body {{ font-family: sans-serif; margin: 28px; background: #fff; color: #000; }}
.badge {{ background: #000; color: #fff; padding: 4px 10px; font-weight: bold; font-size: 16px; display: inline-block; }}
h1 {{ font-size: 36px; margin: 8px 0 4px 0; }}
.sub {{ font-size: 20px; border-bottom: 3px solid #000; padding-bottom: 12px; margin-bottom: 20px; }}
.grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 20px; }}
.heure {{ font-size: 64px; font-weight: bold; line-height: 1.1; }}
.dest {{ font-size: 18px; text-decoration: underline; }}
.type {{ font-size: 15px; margin-top: 4px; }}
.foot {{ margin-top: 24px; font-size: 14px; color: #444; }}
</style></head><body>
<div class="badge">STAR • LIGNE 77</div>
<h1>Arrêt Beausoleil</h1>
<div class="sub">Direction Rennes (Villejean)</div>
<div class="grid">{cards}</div>
<div class="foot">Mis à jour à {now}</div>
</body></html>"""

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)
