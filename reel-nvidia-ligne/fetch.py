# Cours hebdomadaires Yahoo Finance + moyenne mobile 200 semaines (200 clôtures hebdo) -> assets/data.js
import json, urllib.request, datetime
def get(t, interval, p1, p2=1798761600):
    u = f"https://query1.finance.yahoo.com/v8/finance/chart/{t}?interval={interval}&period1={p1}&period2={p2}"
    r = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"})))["chart"]["result"][0]
    q = r["indicators"]["quote"][0]
    return [(datetime.datetime.fromtimestamp(t, datetime.UTC).date().isoformat(), c) for t, c in zip(r["timestamp"], q["close"]) if c]
def weekly(t, d0, d1):
    w = get(t, "1wk", 1104537600); out = []
    for i in range(199, len(w)):
        if d0 <= w[i][0] <= d1: out.append([w[i][0], round(w[i][1], 3), round(sum(x[1] for x in w[i-199:i+1]) / 200, 3)])
    return out
D = {
  "NVDA": weekly("NVDA", "2016-01-01", "2026-12-31"),
  "AAPL": weekly("AAPL", "2016-06-01", "2020-01-31"),
  "MSFT": weekly("MSFT", "2020-06-01", "2023-06-30"),
  "META": weekly("META", "2020-06-01", "2023-06-30"),
  "LVMH": weekly("MC.PA", "2022-01-01", "2026-12-31"),
}
d = get("NVDA", "1d", 1756684800)  # quotidien depuis septembre 2026
ma = {w[0]: w[2] for w in D["NVDA"]}
mw = sorted(ma.items()); res = []
for day, c in d:
    m = [v for k, v in mw if k <= day]; res.append([day, round(c, 2), round(m[-1] if m else mw[0][1], 2)])
D["NVDAd"] = res
open("assets/data.js", "w").write("// Yahoo Finance : clôtures hebdomadaires + moyenne 200 semaines ; NVDAd = quotidien depuis sept. 2026\nwindow.D=" + json.dumps(D) + ";\n")
print({k: (len(v), v[0], v[-1]) for k, v in D.items()})
