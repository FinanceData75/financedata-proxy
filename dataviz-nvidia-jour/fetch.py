# Récupère les cours de Nvidia toutes les 5 minutes (Yahoo Finance) : python3 dataviz-nvidia-jour/fetch.py
import json, urllib.request, datetime as D, os, zoneinfo
NY = zoneinfo.ZoneInfo("America/New_York")
u = "https://query1.finance.yahoo.com/v8/finance/chart/NVDA?interval=5m&range=5d&includePrePost=false"
d = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"})))["chart"]["result"][0]
m = d["meta"]; q = d["indicators"]["quote"][0]
rows = [(D.datetime.fromtimestamp(t, NY), c) for t, c in zip(d["timestamp"], q["close"]) if c]
days = sorted({a.date() for a, _ in rows})[-2:]
out = [[a.date().isoformat(), round(a.hour + a.minute / 60, 4), round(c, 2)] for a, c in rows if a.date() in days]
u2 = "https://query1.finance.yahoo.com/v8/finance/chart/NVDA?interval=1d&range=5d"
dd = json.load(urllib.request.urlopen(urllib.request.Request(u2, headers={"User-Agent": "Mozilla/5.0"})))["chart"]["result"][0]
cl = {D.datetime.fromtimestamp(t, NY).date(): c for t, c in zip(dd["timestamp"], dd["indicators"]["quote"][0]["close"]) if c}
prev = cl[days[0]]  # clôture officielle de la veille
info = {"price": m["regularMarketPrice"], "prev": round(prev, 2), "time": D.datetime.fromtimestamp(m["regularMarketTime"], NY).strftime("%Y-%m-%d %H:%M"), "days": [x.isoformat() for x in days]}
open(os.path.join(os.path.dirname(__file__), "assets", "data.js"), "w").write("window.ID=" + json.dumps(out) + ";window.INFO=" + json.dumps(info) + ";")
print(info, len(out))
