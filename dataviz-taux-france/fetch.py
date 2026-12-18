# Taux d'emprunt de la France à 10 ans, un point par jour (indice Euronext MTS OAT 10Y Yield, via Yahoo Finance) : python3 dataviz-taux-france/fetch.py
import json, urllib.request, datetime as D, os
u = "https://query1.finance.yahoo.com/v8/finance/chart/MFR10.AS?interval=1h&range=2y"
d = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"})))["chart"]["result"][0]
r = {}
for t, c in zip(d["timestamp"], d["indicators"]["quote"][0]["close"]):
    if c is not None: r[D.datetime.fromtimestamp(t, D.timezone.utc).date().isoformat()] = round(c, 3)  # dernier point du jour = fixing de fin de journée
out = [[k, r[k]] for k in sorted(r) if k >= "2025-09-01"]
open(os.path.join(os.path.dirname(__file__), "assets", "data.js"), "w").write("window.OAT=" + json.dumps(out) + ";")
pk = max(out, key=lambda x: x[1]); print(len(out), out[0], "max", pk, "dernier", out[-1])
