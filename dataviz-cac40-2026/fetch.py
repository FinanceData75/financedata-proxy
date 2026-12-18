# Performance 2026 des valeurs du CAC 40 (clôture du 31/12/2025 → dernier cours), Yahoo Finance : python3 dataviz-cac40-2026/fetch.py
# Composition : les 40 valeurs depuis le 22/12/2025 (Eiffage à la place d'Edenred) ; aucun changement aux révisions de 2026.
import json, urllib.request, datetime as D, os
T = {"AC.PA": "Accor", "AI.PA": "Air Liquide", "AIR.PA": "Airbus", "MT.AS": "ArcelorMittal", "CS.PA": "AXA", "BNP.PA": "BNP Paribas", "EN.PA": "Bouygues",
     "BVI.PA": "Bureau Veritas", "CAP.PA": "Capgemini", "CA.PA": "Carrefour", "ACA.PA": "Crédit Agricole", "BN.PA": "Danone", "DSY.PA": "Dassault Systèmes", "FGR.PA": "Eiffage",
     "ENGI.PA": "Engie", "EL.PA": "EssilorLuxottica", "ERF.PA": "Eurofins", "ENX.PA": "Euronext", "RMS.PA": "Hermès", "KER.PA": "Kering", "OR.PA": "L'Oréal",
     "LR.PA": "Legrand", "MC.PA": "LVMH", "ML.PA": "Michelin", "ORA.PA": "Orange", "RI.PA": "Pernod Ricard", "PUB.PA": "Publicis", "RNO.PA": "Renault",
     "SAF.PA": "Safran", "SGO.PA": "Saint-Gobain", "SAN.PA": "Sanofi", "SU.PA": "Schneider Electric", "GLE.PA": "Société Générale", "STLAP.PA": "Stellantis",
     "STMPA.PA": "STMicroelectronics", "HO.PA": "Thales", "TTE.PA": "TotalEnergies", "URW.PA": "Unibail-Rodamco-Westfield", "VIE.PA": "Veolia", "DG.PA": "Vinci"}
out = []
for t, n in T.items():
    u = "https://query1.finance.yahoo.com/v8/finance/chart/" + t + "?interval=1d&range=2y"
    d = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=20))["chart"]["result"][0]
    r = [(D.datetime.fromtimestamp(a, D.timezone.utc).date().isoformat(), x) for a, x in zip(d["timestamp"], d["indicators"]["quote"][0]["close"]) if x]
    y0 = [x for x in r if x[0] < "2026-01-01"][-1]; last = r[-1]
    out.append({"n": n, "t": t, "d0": y0[0], "p0": round(y0[1], 2), "d1": last[0], "p1": round(last[1], 2), "pc": round((last[1] / y0[1] - 1) * 100, 1)})
out.sort(key=lambda x: -x["pc"])
open(os.path.join(os.path.dirname(__file__), "assets", "data.js"), "w").write("window.CAC=" + json.dumps(out, ensure_ascii=False) + ";")
print(len(out), "valeurs"); [print(x["pc"], x["n"]) for x in out[:5] + out[-5:]]
