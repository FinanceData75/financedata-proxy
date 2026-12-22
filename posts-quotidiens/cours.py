#!/usr/bin/env python3
"""Clôtures Yahoo Finance (ajustées des divisions, hors dividendes), séance en cours exclue.
Usage : python3 posts-quotidiens/cours.py <TICKER> <début AAAA-MM-JJ> <sortie.json> [--hebdo] [--eur]
Écrit [[date, clôture], …] pour « series[].data » et affiche les repères à citer. --eur convertit au change du jour."""
import json, sys, time, urllib.request, urllib.parse, datetime as D
def _yahoo(t, q):
    for i in range(3):
        try: return json.load(urllib.request.urlopen(urllib.request.Request("https://query1.finance.yahoo.com/v8/finance/chart/" + urllib.parse.quote(t) + "?" + q, headers={"User-Agent": "Mozilla/5.0"}), timeout=20))["chart"]["result"][0]
        except Exception:
            if i == 2: raise
            time.sleep(1 + i)
def clotures(t, q="interval=1d&range=10y"):
    """→ ([(date, clôture)], meta)"""
    d = _yahoo(t, q); m = d["meta"]; off = m.get("gmtoffset", 0); jour = lambda a: D.datetime.fromtimestamp(a + off, D.timezone.utc).date(); j, vides = {}, []
    now = D.datetime.now(D.timezone.utc); auj = jour(now.timestamp())
    for a, x in zip(d["timestamp"], d["indicators"]["quote"][0]["close"]):
        if x: j[jour(a)] = x
        else: vides.append(jour(a))
    fin = m.get("currentTradingPeriod", {}).get("regular", {}).get("end", 0)
    if now.timestamp() < fin or m.get("instrumentType") in ("CRYPTOCURRENCY", "CURRENCY", "FUTURE"): j.pop(auj, None)
    # Le matin, Yahoo laisse souvent vide la clôture de la veille (Europe) : on la reprend dans les métadonnées
    if vides and j and max(j) < max(vides) < auj:
        k = _yahoo(t, "interval=1h&range=1d")["meta"]; r = jour(k["regularMarketTime"])
        if r > max(vides) and k.get("previousClose"): j[max(vides)] = k["previousClose"]
        elif r == max(vides): j[r] = k["regularMarketPrice"]
    r = sorted(j.items())
    if len(r) < 30: raise ValueError("historique trop court")
    return r, m
if __name__ == "__main__":
    t, deb, out = sys.argv[1:4]; r, m = clotures(t); dev = m.get("currency")
    if "--eur" in sys.argv and dev != "EUR":
        c, _ = clotures("EURUSD=X" if dev == "USD" else "EUR" + dev + "=X"); c = dict(c); last = None; e = []
        for k, x in r:
            last = c.get(k, last)
            if last: e.append((k, x / last))
        r, dev = e, "EUR"
    s = [x for x in r if str(x[0]) >= deb]; p = s[-1]; hi, lo = max(s, key=lambda x: x[1]), min(s, key=lambda x: x[1])
    h = [x for i, x in enumerate(s) if i in (0, len(s) - 1) or x[0].isocalendar()[1] != s[i + 1][0].isocalendar()[1] or x in (hi, lo)] if "--hebdo" in sys.argv else s
    json.dump([[str(k), round(x, 4)] for k, x in h], open(out, "w"))
    f = lambda x: f"{x[1]:.2f} {dev} ({x[0]})"
    print(f"{t} | départ {f(s[0])} | dernière clôture {f(p)} = {(p[1]/s[0][1]-1)*100:+.1f} % | plus haut {f(hi)}, écart {(p[1]/hi[1]-1)*100:+.1f} % | plus bas {f(lo)}")
