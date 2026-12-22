// Base commune des visuels FinanceData · fond blanc par défaut (?t=s → fond sombre bleu) · ?f=q → 1600×1200 (X), sinon 1080×1350 (Instagram)
var Q = new URLSearchParams(location.search), Q43 = Q.get("f") === "q", DK = Q.get("t") === "s";
var P = Q43 ? { W: 1600, H: 1200, m: 90, ttl: 80, ttlT: 70, sub: 32, subT: 172, src: 19, srcT: 1124, fd: 44, k: 1 }
            : { W: 1080, H: 1350, m: 72, ttl: 62, ttlT: 70, sub: 27, subT: 150, src: 16, srcT: 1288, fd: 38, k: .78 };
var NS = "http://www.w3.org/2000/svg", card = document.getElementById("card"); card.style.width = P.W + "px"; card.style.height = P.H + "px";
var INK = "#0b1f44", SOFT = "#6b7280", MUTE = "#9aa1ad", GR = "#b9bfc9", VERT = "#02BB92", VERTT = "#00a37f", RED = "#ff1744", REDT = "#d50f35", OR = "#ffab00", ORT = "#c47c00", LINE = "rgba(11,31,68,.07)";
var BG = "#fff", GREY = "#8b93a3", SHD = null, MEDAL = "#eef1f6", MEDAL1 = "#fff4d6", SRC = "#c4c9d1", FDC = "#021B4A", FDL = "logo-financedata-bleu.png";
if (DK) { INK = "#ffffff"; SOFT = "#8a93a8"; MUTE = "#7d879c"; VERT = "#00D964"; VERTT = "#00E36A"; REDT = "#ff4d6a"; ORT = OR; LINE = "rgba(255,255,255,.08)";
  BG = "#05070d"; GREY = "#9aa3b5"; SHD = "#000"; MEDAL = "rgba(255,255,255,.08)"; MEDAL1 = "rgba(255,171,0,.16)"; SRC = "#4f586c"; FDC = "#fff"; FDL = "logo-financedata-blanc.png";
  card.style.color = INK; document.documentElement.style.background = document.body.style.background = BG;
  card.style.background = "radial-gradient(ellipse 70% 60% at 0% 100%, rgba(22,64,200,.26), rgba(22,64,200,0) 70%)," +
    "radial-gradient(ellipse 45% 45% at 100% 0%, rgba(22,64,200,.12), rgba(22,64,200,0) 70%)," +
    "repeating-linear-gradient(0deg, rgba(255,255,255,.028) 0 1.5px, transparent 1.5px " + P.W / 8 + "px)," +
    "repeating-linear-gradient(90deg, rgba(255,255,255,.028) 0 1.5px, transparent 1.5px " + P.W / 8 + "px), " + BG;
  // logos monochromes foncés → blancs
  var css = document.createElement("style"); css.textContent = "img[src*='logos/'][src$='.svg'], img[src$='micron.png'] { filter: brightness(0) invert(1); }"; document.head.appendChild(css); }
function div(h, st) { var d = document.createElement("div"); d.innerHTML = h; d.setAttribute("style", "position:absolute;" + st); card.appendChild(d); return d; }
function el(p, t, a, tx) { var e = document.createElementNS(NS, t); for (var k in a) e.setAttribute(k, a[k]); if (tx != null) e.textContent = tx; p.appendChild(e); return e; }
function svg() { var g = document.createElementNS(NS, "svg"); g.setAttribute("width", P.W); g.setAttribute("height", P.H); g.setAttribute("style", "position:absolute; left:0; top:0; overflow:visible"); card.appendChild(g); return g; }
function fr(v, dec) { var s = Math.abs(v).toFixed(dec || 0).split("."); return (v < 0 ? "−" : "") + s[0].replace(/\B(?=(\d{3})+(?!\d))/g, "\u202f") + (s[1] ? "," + s[1] : ""); }
function pc(v, dec) { return (v > 0 ? "+" : "") + fr(v, dec) + "\u00a0%"; }
function head(title, sub) {
  div(title, "left:" + P.m + "px; top:" + P.ttlT + "px; font-size:" + P.ttl + "px; font-weight:800; letter-spacing:-.045em; line-height:1.05; white-space:nowrap");
  if (sub) div(sub, "left:" + P.m + "px; top:" + P.subT + "px; font-size:" + P.sub + "px; font-weight:500; color:" + SOFT + "; white-space:nowrap"); }
function foot(src) {
  div(src, "left:" + P.m + "px; top:" + P.srcT + "px; font-size:" + P.src + "px; font-weight:500; color:" + SRC + "; white-space:nowrap");
  div("<img src='assets/" + FDL + "' style='height:" + P.fd + "px; display:inline-block; vertical-align:middle; margin-right:" + P.fd * .35 + "px'><span style='vertical-align:middle'>FinanceData</span>",
      "right:" + P.m + "px; top:" + (P.srcT + P.src * .5 - P.fd / 2) + "px; font-size:" + P.fd * .95 + "px; font-weight:800; letter-spacing:-.02em; color:" + FDC + "; line-height:" + P.fd + "px; white-space:nowrap"); }
