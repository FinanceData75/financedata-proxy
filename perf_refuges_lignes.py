"""Graphique FinanceData : valeurs refuges vs S&P 500 depuis le 6 octobre 2026 (base 100)."""
import datetime as dt
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from matplotlib import font_manager as fm
import pandas as pd
import requests

TICKERS = {"WMT": "Walmart", "COST": "Costco", "KO": "Coca-Cola", "WM": "Waste Management", "^GSPC": "S&P 500"}
COLORS = {"WMT": "#9DE53A", "COST": "#7CC72A", "KO": "#5FA81F", "WM": "#C4F27A", "^GSPC": "#E03023"}
START = pd.Timestamp("2026-10-06")
BG, GRID, GREY, WHITE = "#1C2636", "#3A465A", "#9AA5B6", "#FFFFFF"
MOIS = ["janv.", "févr.", "mars", "avr.", "mai", "juin", "juil.", "août", "sept.", "oct.", "nov.", "déc."]
MOIS_LONG = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août",
             "septembre", "octobre", "novembre", "décembre"]


def fetch(symbol):
    """Clôtures ajustées journalières (Yahoo Finance, même source que yfinance)."""
    try:
        import yfinance as yf
        s = yf.download(symbol, start=START, auto_adjust=True, progress=False)["Close"].squeeze()
        if len(s):
            return s.rename(symbol)
    except Exception:
        pass
    p1 = int((START - pd.Timedelta(days=3)).timestamp())
    p2 = int(dt.datetime.now().timestamp()) + 86400
    r = requests.get(f"https://query1.finance.yahoo.com/v8/finance/chart/{symbol}",
                     params={"period1": p1, "period2": p2, "interval": "1d", "events": "div,split"},
                     headers={"User-Agent": "Mozilla/5.0"}, timeout=30)
    res = r.json()["chart"]["result"][0]
    tz = res["meta"]["exchangeTimezoneName"]
    idx = pd.to_datetime(res["timestamp"], unit="s", utc=True).tz_convert(tz).tz_localize(None).normalize()
    adj = res["indicators"]["adjclose"][0]["adjclose"]
    return pd.Series(adj, index=idx, name=symbol).dropna()


def font(name):
    for f in fm.findSystemFonts():
        if os.path.basename(f).lower() == name.lower():
            return fm.FontProperties(fname=f)
    return None


raw = pd.concat([fetch(t) for t in TICKERS], axis=1).sort_index()
raw = raw[raw.index >= START].dropna()
assert raw.index[0] == START, f"Pas de clôture le 6 octobre 2026 (1re date : {raw.index[0]})"
base = raw / raw.iloc[0] * 100
last = raw.index[-1]

out = raw.add_suffix("_cours").join(base.round(2).add_suffix("_base100"))
out.index.name = "date"
out.to_csv("perf_depuis_6oct.csv", float_format="%.4f")

perf = base.iloc[-1] - 100
date_fr = f"{last.day} {MOIS_LONG[last.month - 1]} {last.year}"
print(f"Dernière clôture : {date_fr}")
for t, n in TICKERS.items():
    print(f"  {n:<18} {perf[t]:+.1f} %")

# ---------- Polices ----------
f_bold = font("Inter-Bold.otf") or font("Inter-Bold.ttf") or fm.FontProperties(weight="bold")
f_reg = font("Inter-Regular.otf") or font("Inter-Regular.ttf") or fm.FontProperties()
f_ital = font("Inter-Italic.otf") or fm.FontProperties(style="italic")
f_brand = font("Poppins-Medium.ttf") or f_bold

# ---------- Figure 1198 x 760 px ----------
DPI = 200
fig = plt.figure(figsize=(1198 / DPI, 760 / DPI), dpi=DPI, facecolor=BG)
W, H = 1198, 760
px = lambda x: x / W
py = lambda y: 1 - y / H  # y depuis le haut

ax = fig.add_axes([px(62), py(640), px(850 - 62), (640 - 160) / H], facecolor=BG)
for s in ax.spines.values():
    s.set_visible(False)

order = ["WMT", "COST", "KO", "WM", "^GSPC"]
for t in order:
    ax.plot(base.index, base[t], color=COLORS[t], lw=3 * 72 / DPI,
            solid_capstyle="round", solid_joinstyle="round", zorder=4 if t == "^GSPC" else 3)

ax.axhline(100, color=GREY, lw=0.8, ls=(0, (3, 3)), alpha=0.8, zorder=2)

lo, hi = base.min().min(), base.max().max()
pad = (hi - lo) * 0.08
ax.set_ylim(lo - pad, hi + pad)
ax.set_xlim(base.index[0], base.index[-1])
ax.yaxis.grid(True, color=GRID, lw=0.5, alpha=0.6)
ax.set_axisbelow(True)
ax.tick_params(axis="both", length=0, colors=GREY, pad=6)
for lab in ax.get_yticklabels():
    lab.set_fontproperties(f_reg); lab.set_fontsize(7)
ax.yaxis.set_major_locator(plt.MaxNLocator(5))

# Axe X : 6 oct. puis le 1er de chaque mois
ticks = [START] + [d for d in pd.date_range(START, last, freq="MS") if (d - START).days > 12]
ax.set_xticks(ticks)
ax.set_xticklabels([f"{d.day} {MOIS[d.month - 1]}" for d in ticks])
for lab in ax.get_xticklabels():
    lab.set_fontproperties(f_bold); lab.set_fontsize(7.5); lab.set_color(GREY)
for lab in ax.get_yticklabels():
    lab.set_fontproperties(f_reg); lab.set_fontsize(7); lab.set_color(GREY)

# ---------- Étiquettes en bout de courbe (anti-chevauchement) ----------
fig.canvas.draw()
to_px = ax.transData
ends = {t: to_px.transform((mdates.date2num(last), base[t].iloc[-1]))[1] for t in order}  # pixels, origine en bas
MIN_GAP = 31  # px entre deux étiquettes
items = sorted(ends.items(), key=lambda kv: -kv[1])
ys = [y for _, y in items]
for _ in range(200):  # relaxation simple
    moved = False
    for i in range(1, len(ys)):
        if ys[i - 1] - ys[i] < MIN_GAP:
            d = (MIN_GAP - (ys[i - 1] - ys[i])) / 2
            ys[i - 1] += d; ys[i] -= d; moved = True
    if not moved:
        break
x_end = to_px.transform((mdates.date2num(last), 0))[0]
for (t, y0), y in zip(items, ys):
    lbl = f"{TICKERS[t]} {perf[t]:+.0f}%".replace("-", "−")
    fig.text((x_end + 14) / W, y / H, lbl, color=COLORS[t], fontproperties=f_bold,
             fontsize=8.5, va="center", ha="left")

# ---------- Titres ----------
fig.text(px(40), py(48), "Wall Street chute, les valeurs refuges montent", color=WHITE,
         fontproperties=f_bold, fontsize=15.5, va="center", ha="left")
fig.text(px(40), py(98), "Performance depuis le record du S&P 500 du 6 octobre 2026 (base 100)",
         color=GREY, fontproperties=f_bold, fontsize=9.5, va="center", ha="left")

# ---------- Pied ----------
fig.text(px(40), py(728), f"Source : Yahoo Finance, cours de clôture au {date_fr}", color=GREY,
         fontproperties=f_reg, fontsize=6.5, va="center", ha="left")
t_brand = fig.text(px(1158), py(728), "FinanceData", color=WHITE, fontproperties=f_brand,
                   fontsize=10, va="center", ha="right")
fig.canvas.draw()
bb = t_brand.get_window_extent()
fig.text((bb.x0 - 6) / W, py(729), "créé par", color=WHITE, fontproperties=f_ital,
         fontsize=6.5, va="center", ha="right")

from PIL import Image

# Version au format demandé (1198 x 760) + version haute définition @2x + vectorielle
plt.rcParams["svg.fonttype"] = "path"
for name, dpi in [("perf_refuges_lignes.png", DPI), ("perf_refuges_lignes@2x.png", DPI * 2)]:
    fig.savefig(name, dpi=dpi, facecolor=BG)
    im = Image.open(name)
    im.save(name, optimize=True)
    print(f"{name} : {im.size}")
fig.savefig("perf_refuges_lignes.svg", facecolor=BG)
print("perf_refuges_lignes.svg : vectoriel")
