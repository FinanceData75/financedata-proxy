#!/usr/bin/env python3
"""Radar du matin : repère les mouvements qui peuvent faire un post. Usage : python3 posts-quotidiens/radar.py [sortie.json]
Yahoo Finance, clôtures ajustées des divisions, hors dividendes. Pour chaque valeur : dernière clôture et sa date, variation
du jour, sur 1 semaine, depuis le 1er janvier, sur 1 an et 5 ans, écart au record et date de la dernière clôture aussi basse / haute."""
import json, sys, datetime as D
from cours import clotures
from concurrent.futures import ThreadPoolExecutor
V = {
 "Indices et actifs": {"^FCHI": "CAC 40", "^GSPC": "S&P 500", "^NDX": "Nasdaq 100", "^STOXX50E": "Euro Stoxx 50", "^N225": "Nikkei", "GC=F": "Or", "SI=F": "Argent",
   "BZ=F": "Pétrole Brent", "BTC-USD": "Bitcoin", "ETH-USD": "Ethereum", "EURUSD=X": "Euro/dollar", "^TNX": "Taux US 10 ans", "CC=F": "Cacao", "KC=F": "Café", "HG=F": "Cuivre"},
 "France": {"AC.PA": "Accor", "AI.PA": "Air Liquide", "AIR.PA": "Airbus", "MT.AS": "ArcelorMittal", "CS.PA": "AXA", "BNP.PA": "BNP Paribas", "EN.PA": "Bouygues", "CAP.PA": "Capgemini",
   "CA.PA": "Carrefour", "ACA.PA": "Crédit Agricole", "BN.PA": "Danone", "DSY.PA": "Dassault Systèmes", "AM.PA": "Dassault Aviation", "FGR.PA": "Eiffage", "ENGI.PA": "Engie",
   "EL.PA": "EssilorLuxottica", "RMS.PA": "Hermès", "KER.PA": "Kering", "OR.PA": "L'Oréal", "LR.PA": "Legrand", "MC.PA": "LVMH", "ML.PA": "Michelin", "ORA.PA": "Orange", "RI.PA": "Pernod Ricard",
   "PUB.PA": "Publicis", "RNO.PA": "Renault", "SAF.PA": "Safran", "SGO.PA": "Saint-Gobain", "SAN.PA": "Sanofi", "SU.PA": "Schneider Electric", "GLE.PA": "Société Générale", "STLAP.PA": "Stellantis",
   "STMPA.PA": "STMicroelectronics", "HO.PA": "Thales", "TTE.PA": "TotalEnergies", "VIE.PA": "Veolia", "DG.PA": "Vinci", "UBI.PA": "Ubisoft", "GTT.PA": "GTT", "BB.PA": "Bic", "SK.PA": "SEB",
   "FDJU.PA": "FDJ United", "AF.PA": "Air France-KLM", "SOI.PA": "Soitec", "RCO.PA": "Rémy Cointreau", "SW.PA": "Sodexo"},
 "Europe": {"ASML.AS": "ASML", "SAP.DE": "SAP", "RHM.DE": "Rheinmetall", "RACE.MI": "Ferrari", "ADS.DE": "Adidas", "PUM.DE": "Puma", "NOVO-B.CO": "Novo Nordisk", "NESN.SW": "Nestlé", "LISN.SW": "Lindt",
   "VOW3.DE": "Volkswagen", "BMW.DE": "BMW", "ITX.MC": "Inditex (Zara)", "HEIA.AS": "Heineken", "SPOT": "Spotify"},
 "États-Unis": {"AAPL": "Apple", "MSFT": "Microsoft", "NVDA": "Nvidia", "GOOGL": "Alphabet", "AMZN": "Amazon", "META": "Meta", "TSLA": "Tesla", "AVGO": "Broadcom", "NFLX": "Netflix", "AMD": "AMD", "INTC": "Intel",
   "MU": "Micron", "PLTR": "Palantir", "ORCL": "Oracle", "COIN": "Coinbase", "MSTR": "Strategy", "UBER": "Uber", "ABNB": "Airbnb", "KO": "Coca-Cola", "PEP": "PepsiCo", "MCD": "McDonald's", "SBUX": "Starbucks",
   "NKE": "Nike", "DIS": "Disney", "BA": "Boeing", "LLY": "Eli Lilly", "PFE": "Pfizer", "WMT": "Walmart", "COST": "Costco", "BRK-B": "Berkshire Hathaway", "JPM": "JPMorgan", "V": "Visa", "HSY": "Hershey", "LVS": "Las Vegas Sands"}}
def lire(a):
    g, t, n = a
    try: r, m = clotures(t)
    except Exception as e: return {"groupe": g, "ticker": t, "nom": n, "erreur": str(e)[:80]}
    jd, p = r[-1]; pc = lambda b: None if not b else round((p / b - 1) * 100, 1)
    av = lambda q: next((x for k, x in reversed(r) if k <= q), None); an = lambda k: jd - D.timedelta(days=round(365.25 * k))
    rec = max(r, key=lambda x: x[1]); bas = next((k for k, x in reversed(r[:-1]) if x <= p), None); haut = next((k for k, x in reversed(r[:-1]) if x >= p), None)
    return {"groupe": g, "ticker": t, "nom": n, "devise": m.get("currency"), "date": str(jd), "cloture": round(p, 4 if p < 10 else 2), "jour": pc(r[-2][1]), "semaine": pc(av(jd - D.timedelta(days=7))),
            "annee": pc(av(D.date(jd.year - 1, 12, 31))), "un_an": pc(av(an(1))), "cinq_ans": pc(av(an(5))), "vs_record_10a": pc(rec[1]), "date_record": str(rec[0]),
            "plus_bas_depuis": str(bas) if bas else "plus de 10 ans", "plus_haut_depuis": str(haut) if haut else "plus de 10 ans"}
L = [(g, t, n) for g, d in V.items() for t, n in d.items()]
with ThreadPoolExecutor(8) as ex: R = list(ex.map(lire, L))
ok = [r for r in R if "erreur" not in r]; ko = [r for r in R if "erreur" in r]
if len(sys.argv) > 1: json.dump(R, open(sys.argv[1], "w"), ensure_ascii=False, indent=1)
def tab(titre, S):
    print("\n## " + titre); [print(f"{r['nom']:<20} {r['cloture']:>10} {r['devise']} {r['date']} | jour {r['jour']} | sem {r['semaine']} | année {r['annee']} | 5 ans {r['cinq_ans']} | record {r['vs_record_10a']} ({r['date_record']}) | + bas depuis {r['plus_bas_depuis']} | + haut depuis {r['plus_haut_depuis']}") for r in S]
act = [r for r in ok if r["groupe"] != "Indices et actifs"]
tab("Indices et actifs", [r for r in ok if r["groupe"] == "Indices et actifs"])
for cle, nom in (("jour", "du jour"), ("semaine", "de la semaine"), ("annee", "de l'année")):
    s = sorted([r for r in act if r[cle] is not None], key=lambda r: -r[cle]); tab("Hausses " + nom, s[:7]); tab("Baisses " + nom, s[::-1][:7])
seuil = str(D.date.today() - D.timedelta(days=730))
tab("Plus bas depuis au moins 2 ans", [r for r in act if r["plus_bas_depuis"] < seuil or r["plus_bas_depuis"].startswith("plus")])
tab("Records sur 10 ans", [r for r in act if r["plus_haut_depuis"].startswith("plus")])
if ko: print("\n⚠️ Illisibles :", ", ".join(r["ticker"] + " (" + r["erreur"] + ")" for r in ko))
