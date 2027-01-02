"""Fabrique index.html (à lancer depuis reel-ferrari/). Reprend les fonctions du bilan 2026. FIN = durée rendue."""
import sys
FIN=float(sys.argv[1]) if len(sys.argv)>1 else 77.9
# police des chiffres (2e argument) : fichier, graisse, taille, interlettrage, largeur, taille sur la courbe
POL={'inter':('inter-display-latin-var.woff2',600,168,'-.055em','100%',76),
'barlow':('barlow-condensed-latin-600-normal.woff2',600,232,'-.02em','100%',100),
'archivo':('archivo-latin-wdth-normal.woff2',700,156,'-.05em','125%',68),
'saira':('saira-latin-500-italic.woff2',500,186,'-.035em','100%',80),
'serif':('instrument-serif-latin-400-normal.woff2',400,232,'-.03em','100%',100),
}
pol=sys.argv[2] if len(sys.argv)>2 else 'archivo';PF,PG,PT,PL,PW,PC=POL[pol]
old=open('../reel-bilan-2026/index.html').read()
def entre(a,b): i=old.index(a);return old[i:old.index(b,i)]
style=entre('<style>','</style>').replace('Reel épisode 28 · Bilan 2026, version cinéma : plans plein écran, frise chronologique, drapeau ou nom + compteur, courbes d\'une seule couleur.','Reel épisode 29 · Ferrari')
import re
# générique et écran de fin du bilan 2026, recalés
def rem(t,*P):
    for a,b in P: assert t.count(a)>=1,a;t=t.replace(a,b)
    return t
gen=rem(entre('        // ===== 16,7 → 20,0 : générique','        // ===== 20 → 77,84'),('16,7 → 20,0',''),('var t0 = 16.7, s = sc(t0, 20.0)','var t0 = 10.72, s = sc(t0, 14.0)'),('épisode 28','épisode 29'),('}, 18.9);','}, 12.97);'))
cta=rem(entre('        // ===== CTA','        // ===== sous-titres'),('98.0','75.2'),('99.82','76.73'),('99.92','76.83'),('99.93','76.84'))
fn=entre('        function div(p, html','        // ===== 0 → 16,7 : accroche')
fd=entre('        // fonds des graphiques','        // 0 → 2,95')
fd=fd.replace('o.clair ? ".14"','o.clair ? ".14"')
# étiquette du point : chaque segment peut avoir son propre format
n=fd.count('sg((v / q[4] - 1) * 100, 0)');assert n==2;fd=fd.replace('sg((v / q[4] - 1) * 100, 0)','(q[6] || function (r) { return sg((r - 1) * 100, 0); })(v / q[4])')
cap=entre('        // ===== sous-titres','        tl.set({}, {}, END);').replace('if (t0 >= 16.7 && t0 < 19.95) return;','if ((t0 >= 10.72 && t0 < 14.0) || (t0 >= 18.48 && t0 < 22.5)) return;').replace('t0 < 16.7 ? 16.68 : 999','t0 < 10.72 ? 10.7 : t0 < 18.48 && t0 > 14 ? 18.46 : 999')
style+='''  @font-face { font-family: "Chiffres"; src: url("assets/fonts/%s"); font-weight: 100 900; font-stretch: 62%% 125%%; }
      .val { font-family: "Chiffres"; font-weight: %s; font-size: %spx; letter-spacing: %s; font-stretch: %s; text-shadow: none; filter: drop-shadow(0 4px 22px rgba(0,0,0,.45)); }
      .val .c { -webkit-mask-image: linear-gradient(180deg, transparent 0, #000 20%%, #000 80%%, transparent 100%%); mask-image: linear-gradient(180deg, transparent 0, #000 20%%, #000 80%%, transparent 100%%); display: inline-block; position: relative; overflow: hidden; height: 1.12em; line-height: 1.12; vertical-align: top; }
      .val .c b { font-weight: inherit; visibility: hidden; }
      .val .c i { font-style: inherit; position: absolute; left: 0; right: 0; top: 0; text-align: center; white-space: pre; }
      .val .f { display: inline-block; height: 1.12em; line-height: 1.12; vertical-align: top; }
    '''%(PF,PG,PT,PL,PW)
fd=fd.replace("left:0; top:0; font-size:76px; font-weight:600; letter-spacing:-.045em;",'left:0; top:0; font-family:Chiffres; font-stretch:%s; font-size:%dpx; font-weight:%s; letter-spacing:%s;'%(PW,PC,PG,PL))
html='''<!doctype html>
<html lang="fr" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="assets/gsap.min.js"></script>
    <script src="assets/vo-words.js"></script>
    <script src="assets/data.js"></script>
    <script src="assets/series.js"></script>
    '''+style+'''</style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="@FIN" data-width="1080" data-height="1920">
      <audio id="vo" src="assets/voix.mp3" data-start="0" data-duration="77.03" data-track-index="1"></audio>
      <div id="stage" class="clip" data-start="0" data-duration="@FIN" data-track-index="3" style="position:absolute; inset:0"></div>
      <div id="top" class="clip" data-start="0" data-duration="@FIN" data-track-index="4" style="position:absolute; inset:0; pointer-events:none"></div>
    </div>
    <script>
      (function () {
        var NS = "http://www.w3.org/2000/svg", tl = gsap.timeline({ paused: true }), END = @FIN, CTA = 73.9;
        var st = document.getElementById("stage"), top = document.getElementById("top");
        var D = window.D, NBSP = "\\u00a0";
'''+fn+fd+'''
        // photo large recadrée, avec un léger travelling (x0 → x1, en px) en plus du zoom
        function plan(t0, t1, src, o) { var s = sc(t0, t1); s.style.background = "#000"; var ph = div(s, "<img src='assets/img/" + src + "' style='width:1080px; height:1920px; object-fit:cover; object-position:" + (o.pos || "50% 50%") + "; display:block; filter:" + (o.f || "contrast(1.07) saturate(.98) brightness(.98)") + "'>", "inset:0; transform-origin:" + (o.org || "50% 50%"));
          gsap.set(ph, { scale: o.z0, x: o.x0 || 0 }); tl.fromTo(ph, { scale: o.z0, x: o.x0 || 0 }, { scale: o.z1, x: o.x1 || 0, duration: t1 - t0, ease: "none", immediateRender: false }, t0);
          div(s, "", "inset:0; background:radial-gradient(ellipse 78% 68% at 50% 50%, rgba(3,8,20,0) 45%, rgba(3,8,20,.62) 100%)"); return s; }

        // compteur kilométrique : chaque chiffre roule jusqu'à sa valeur, le dernier s'arrête en dernier
        function roule(s, y, nom, txt, t, d, tn) { if (nom) { var n = div(s, nom, "top:" + y + "px", "nom"); if (tn > 0) pop(n, tn); }
          var v = div(s, "", "top:" + (y + 74) + "px", "val"), k = 0; if (t > 0) fade(v, t, .1);
          txt.split("").forEach(function (ch) { var sp = document.createElement("span"); v.appendChild(sp); if (!/\\d/.test(ch)) { sp.className = "f"; sp.textContent = ch; return; }
            sp.className = "c"; var q = [], n = +ch, m = t > 0 ? 10 + n + 10 * k : 0, a = t > 0 ? 0 : n; for (var i = 0; i <= m; i++) q.push((a + i) % 10); sp.innerHTML = "<b>" + ch + "</b><i>" + q.join("<br>") + "</i>"; var r = sp.lastChild;
            if (t > 0) { gsap.set(r, { yPercent: 0 }); tl.fromTo(r, { yPercent: 0 }, { yPercent: -100 * m / (m + 1), duration: d + .18 * k, ease: "power3.out", immediateRender: false }, t); } k++; });
          return v; }

        function ombre(s, k) { div(s, "", "left:0; right:0; top:0; height:1150px; background:linear-gradient(180deg, rgba(3,8,20," + k + ") 0, rgba(3,8,20," + k + ") 62%, rgba(3,8,20,0) 100%)"); }
        // barres : même échelle pour les deux, la différence se voit toute seule
        function barres(t0, t1, titre, B, max, f, L) { var s = fond(t0, t1), Y0 = 1240; div(s, titre, "left:90px; top:480px; font-size:76px; font-weight:700; letter-spacing:-.045em; line-height:1; white-space:nowrap");
          div(s, "", "left:90px; top:" + Y0 + "px; width:900px; height:3px; background:rgba(255,255,255,.5)");
          if (L) div(s, L, "left:92px; top:572px; font-size:44px; font-weight:500; letter-spacing:-.03em; color:rgba(255,255,255,.7)");
          B.forEach(function (b, i) { var x = 120 + i * 440, H = b.v / max * 500, r = div(s, "", "left:" + (x + 75) + "px; top:" + (Y0 - H) + "px; width:250px; height:" + Math.max(5, H) + "px; transform-origin:50% 100%; background:" + b.c), n = div(s, b.n, "left:" + x + "px; width:400px; top:" + (Y0 + 24) + "px; text-align:center; font-size:46px; font-weight:600; letter-spacing:-.03em"), v = div(s, "", "left:" + (x - 60) + "px; width:520px; top:" + (Y0 - 100) + "px; text-align:center; font-family:Chiffres; font-weight:700; font-stretch:125%; font-size:72px; letter-spacing:-.05em; line-height:1; white-space:nowrap");
            r.style.transform = "scaleY(0)"; tl.fromTo(r, { scaleY: 0 }, { scaleY: 1, duration: b.d, ease: "power2.out", immediateRender: false }, b.t); pop(n, b.tn); fade(v, b.t, .12);
            for (var k = 0, N = Math.round(b.d * 30); k <= N; k++) tl.set(v, { textContent: f(b.v * out3(k / N)), y: -H * out3(k / N) }, b.t + b.d * k / N); }); }

        // ===== accroche : Volkswagen vend 659 fois plus de voitures, Ferrari vaut presque deux fois plus =====
        plan(0, .95, "vw-usine.jpg", { z0: 1.0, z1: 1.06, pos: "55% 50%" }); plan(.95, 1.8, "vw-coccinelles.jpg", { z0: 1.02, z1: 1.1 }); plan(1.8, 2.62, "vw-rampe.jpg", { z0: 1.02, z1: 1.1 });
        (function () { var s = voile(0, 2.62, .1); ombre(s, .5); roule(s, 440, "Volkswagen", "9" + NBSP + "millions", 0, 0, 0).style.fontSize = "132px"; div(s, "de voitures par an", "top:690px; font-size:52px; font-weight:600; color:#fff", "sous"); })();
        plan(2.62, 3.4, "ferrari-route.jpg", { z0: 1.1, z1: 1.15, x0: -40, x1: 30, org: "50% 58%" }); plan(3.4, 4.0, "volant.jpg", { z0: 1.0, z1: 1.06 }); plan(4.0, 4.58, "f40.jpg", { z0: 1.0, z1: 1.06, pos: "42% 50%" });
        (function () { var s = voile(2.62, 4.58, .06); ombre(s, .55); roule(s, 440, "Ferrari", "13" + NBSP + "640", 2.95, .55, 2.66); fade(div(s, "voitures par an", "top:690px; font-size:52px; font-weight:600; color:#fff", "sous"), 3.1, .2); })();
        plan(4.58, 5.85, "borsa.jpg", { z0: 1.0, z1: 1.07 }); voile(4.58, 5.85, .05);
        // 30/12/2026 : Ferrari 388,75 € × 175,8 M d'actions = 68 Md€ ; Volkswagen 69,15 € × 295,1 M + 69,74 € × 206,2 M = 35 Md€
        barres(5.85, 8.62, "Valeur en Bourse", [{ n: "Volkswagen", v: 35, c: "#ffffff", t: 5.95, d: .5, tn: 5.88 }, { n: "Ferrari", v: 68, c: "#ffd21f", t: 6.3, d: 1.2, tn: 6.1 }], 68, function (v) { return fr(Math.round(v)); }, "en milliards d'euros");
        plan(8.62, 9.5, "cheval-noir.jpg", { z0: 1.0, z1: 1.06, f: "contrast(1.1) brightness(.85)" }); plan(9.5, 10.72, "enzo-nb.jpg", { z0: 1.45, z1: 1.6, org: "50% 26%", f: "grayscale(1) contrast(1.12) brightness(.8)" }); voile(8.62, 10.72, .03);

'''+gen+'''
        // ===== la règle d'Enzo Ferrari =====
        var NB = "grayscale(1) contrast(1.08) brightness(.9)";
        plan(14.00, 14.85, "siege.jpg", { z0: 1.0, z1: 1.07, pos: "55% 50%" }); voile(14.00, 14.85, .05);
        plan(14.85, 15.64, "enzo-cheval.jpg", { z0: 1.0, z1: 1.05, f: NB }); voile(14.85, 15.64, .02);
        plan(15.64, 16.50, "enzo-nb.jpg", { z0: 1.0, z1: 1.04, f: NB }); (function () { var s = voile(15.64, 16.50, .05); pop(div(s, "Enzo Ferrari", "top:1130px; font-size:88px", "nom"), 15.68); })();
        plan(16.50, 18.48, "vigna.jpg", { z0: 1.0, z1: 1.05, pos: "44% 50%", f: "contrast(1.05) saturate(.9) brightness(.8)" }); (function () { var s = voile(16.50, 18.48, .05); pop(div(s, "Benedetto Vigna", "top:1130px; font-size:88px", "nom"), 16.70); })();
        // la citation s'écrit au rythme de la voix (pas de sous-titres pendant ce temps)
        plan(18.48, 22.56, "f40-noir.jpg", { z0: 1.0, z1: 1.08, org: "50% 70%", x0: 0, x1: 0 });
        (function () { var s = voile(18.48, 22.56, .05); ombre(s, .5); var q = div(s, "", "left:90px; right:90px; top:400px; font-size:86px; font-weight:650; letter-spacing:-.045em; line-height:1.12; text-shadow:0 2px 30px rgba(0,0,0,.6)");
          var W = window.VO.words.filter(function (w) { return w.s >= 18.48 && w.s < 22.5; }); W.forEach(function (w, i) { var sp = document.createElement("span"); sp.textContent = (i ? "" : "«" + NBSP) + w.w + (i === W.length - 1 ? NBSP + "»" : ""); sp.style.opacity = 0; q.appendChild(sp); q.appendChild(document.createTextNode(" ")); tl.fromTo(sp, { opacity: 0 }, { opacity: 1, duration: .16, ease: "power1.out", immediateRender: false }, Math.max(18.52, w.s - .04)); }); })();

        // ===== Ferrari face à Volkswagen =====
        plan(22.56, 23.45, "atelier.jpg", { z0: 1.0, z1: 1.08, pos: "28% 50%" });
        voile(22.56, 23.45, .25);
        plan(23.45, 24.36, "studio-rouge.jpg", { z0: 1.0, z1: 1.07, org: "50% 60%" }); voile(23.45, 24.36, .02);
        barres(24.36, 28.22, "Bénéfice par voiture", [{ n: "Ferrari", v: 117000, c: "#ffd21f", t: 24.85, d: 1.2, tn: 24.42 }, { n: "Volkswagen", v: 770, c: "#ffffff", t: 27.30, d: .5, tn: 26.41 }], 117000, function (v) { return fr(v >= 1000 ? Math.round(v / 1000) * 1000 : Math.round(v / 10) * 10) + NBSP + "€"; });

        // ===== moins de voitures, plus de bénéfices =====
        plan(28.22, 30.40, "jaune.jpg", { z0: 1.0, z1: 1.1, org: "50% 65%" }); voile(28.22, 30.40, .02);
        plan(30.40, 32.50, "studio-gris.jpg", { z0: 1.0, z1: 1.06, org: "50% 60%" });
        (function () { var s = voile(30.40, 32.50, .05); roule(s, 440, "Voitures livrées", "−3%", 30.45, .6, 30.42); fade(div(s, "9 premiers mois de 2026", "top:706px", "sous"), 30.75, .3); })();
        plan(32.50, 34.55, "face-noire.jpg", { z0: 1.0, z1: 1.07, org: "50% 60%" });
        (function () { var s = voile(32.50, 34.55, .05); roule(s, 440, "Bénéfices", "+7%", 32.69, .6, 32.54); fade(div(s, "9 premiers mois de 2026", "top:706px", "sous"), 33.00, .3); })();
        plan(34.55, 35.60, "cuir1.jpg", { z0: 1.0, z1: 1.05 }); plan(35.60, 36.95, "cuir2.jpg", { z0: 1.0, z1: 1.05, pos: "45% 50%" }); plan(36.95, 38.14, "cuir3.jpg", { z0: 1.0, z1: 1.05 }); voile(34.55, 38.14, .03);

        var LOGO = "<img src='assets/img/ferrari-nv.svg' style='@LOGO'>", LT = "left:90px; top:@LTOP";
        // ===== neuf ans de Bourse : ×11, puis −44 % =====
        (function () { var s = fond(38.14, 43.4); div(s, LOGO, LT);
          courbe(s, { id: "fe", R: D.race, a: "2016-01-04", b: "2026-03-20", lo: 0, hi: 510, u: NBSP + "€", ticks: [100, 200, 300, 400, 500], col: "#ffd21f", xl: [["2018-01-01", "2018"], ["2020-01-01", "2020"], ["2022-01-01", "2022"], ["2024-01-01", "2024"]],
            segs: [["2016-01-04", "2025-02-17", 38.3, 2.35, 43.67, null, function (r) { return "×" + Math.round(r); }], ["2025-02-17", "2026-03-20", 41.85, 1.1, 487.9]] }); })();

        // ===== pourquoi l'action a chuté =====
        plan(43.4, 44.66, "pluie.jpg", { z0: 1.0, z1: 1.06 }); voile(43.4, 44.66, .05);
        plan(44.66, 47.00, "vigna-bureau.jpg", { z0: 1.0, z1: 1.06, pos: "75% 50%", f: "contrast(1.07) saturate(.9) brightness(.82)" }); voile(44.66, 47.00, .05);
        plan(47.00, 49.74, "roue.jpg", { z0: 1.0, z1: 1.07, org: "60% 45%" });
        (function () { var s = voile(47.00, 49.74, .1); ombre(s, .68); roule(s, 440, "Croissance des ventes d'ici 2030", "+5%", 47.50, .6, 47.05); fade(div(s, "par an", "top:706px; font-size:44px", "sous"), 47.85, .3); })();
        (function () { var s = fond(49.74, 53.80); div(s, LOGO, LT);
          courbe(s, { id: "ch", R: D.race, a: "2025-08-18", b: "2025-10-09", lo: 320, hi: 440, u: NBSP + "€", ticks: [325, 350, 375, 400, 425], col: "#ffd21f", xl: [["2025-08-25", "août"], ["2025-09-15", "sept."], ["2025-10-05", "oct."]],
            segs: [["2025-08-18", "2025-10-08", 49.79, 1.3, 418.5, null, function () { return ""; }], ["2025-10-08", "2025-10-09", 51.45, .4, 418.5]] }); })();

        // ===== le rebond =====
        plan(53.80, 56.05, "ville.jpg", { z0: 1.04, z1: 1.1, x0: 24, x1: -24, pos: "50% 50%" }); voile(53.80, 56.05, .05);
        plan(56.05, 58.88, "nuit.jpg", { z0: 1.1, z1: 1.17, org: "55% 75%" });
        (function () { var s = voile(56.05, 58.88, .06); ombre(s, .7); var v = compte(s, 440, "Bénéfice prévu par action", 9.45, 9.45, 56.25, .1, function (x) { return fr(x, 2) + NBSP + "€"; }, "", 56.10);
          [[57.35, 9.45, 9.68], [58.40, 9.68, 9.85]].forEach(function (q) { for (var i = 0; i <= 12; i++) tl.set(v, { textContent: fr(q[1] + (q[2] - q[1]) * out3(i / 12), 2) + NBSP + "€" }, q[0] + .4 * i / 12); }); })();
        (function () { var s = fond(58.88, 61.48); div(s, LOGO, LT);
          courbe(s, { id: "re", R: D.race, a: "2026-03-20", b: "2026-12-30", lo: 245, hi: 405, u: NBSP + "€", ticks: [250, 300, 350, 400], col: "#ffd21f", xl: [["2026-04-15", "avr."], ["2026-07-15", "juil."], ["2026-10-15", "oct."]], segs: [["2026-03-20", "2026-12-30", 58.95, 1.35, 273.8]] }); })();

        // ===== le prix =====
        plan(61.48, 64.76, "ferrari-sf90.jpg", { z0: 1.12, z1: 1.2, pos: "62% 50%", org: "55% 45%" });
        (function () { var s = voile(61.48, 64.76, .06); ombre(s, .4); roule(s, 440, "Prix de l'action", "40" + NBSP + "années", 62.70, .6, 61.60).style.fontSize = "140px"; fade(div(s, "de bénéfices", "top:690px; font-size:52px; font-weight:600; color:#fff", "sous"), 63.98, .25); })();
        barres(64.76, 68.65, "Années de bénéfices", [{ n: "Aujourd'hui", v: 40, c: "#ffd21f", t: 64.90, d: .8, tn: 64.82 }, { n: "Normale sur 10 ans", v: 42, c: "#ffffff", t: 66.90, d: .8, tn: 66.80 }], 42, function (v) { return fr(Math.round(v)); });

        // ===== l'avis =====
        plan(68.65, 71.20, "ferrari-route.jpg", { z0: 1.24, z1: 1.3, x0: 30, x1: -40, org: "50% 58%" }); div(voile(68.65, 71.20, .05), AVIS, "top:1560px; line-height:1.35; color:rgba(255,255,255,.9)", "src");
// échelle de prix : le curseur s'arrête sur « Prix juste », puis l'écart avec « Bradé » s'affiche
        (function () { var s = fond(71.20, 73.90), X = 90, W = 172, G = 10, Y = 960, N = ["Bradé", "Bon prix", "Prix juste", "Cher", "Très cher"], st = W + G, mid = X + 2 * st + W / 2, t1 = 71.53, d = .75;
          div(s, "Prix de l'action Ferrari", "left:90px; top:480px; font-size:76px; font-weight:700; letter-spacing:-.045em; line-height:1; white-space:nowrap");
          var gros = div(s, N[0], "left:84px; top:610px; font-family:Chiffres; font-weight:700; font-stretch:125%; font-size:120px; letter-spacing:-.05em; line-height:1; white-space:nowrap; color:#fff"); fade(gros, 71.22, .15);
          var B = N.map(function (n, k) { var b = div(s, "", "left:" + (X + k * st) + "px; top:" + Y + "px; width:" + W + "px; height:64px; background:rgba(255,255,255,.2)"), l = div(s, n, "left:" + (X + k * st - 20) + "px; top:" + (Y + 92) + "px; width:" + (W + 40) + "px; text-align:center; font-size:38px; font-weight:600; letter-spacing:-.03em; color:rgba(255,255,255,.6); white-space:nowrap"); return [b, l]; });
          var c = div(s, "<svg width='56' height='44' style='position:absolute; left:-28px; top:-58px'><path d='M0 0H56L28 44Z' fill='#fff'/></svg>", "left:" + (X + W / 2) + "px; top:" + Y + "px; width:0; height:0"); fade(c, 71.25, .15);
          tl.fromTo(c, { x: 0 }, { x: 2 * st, duration: d, ease: "power2.inOut", immediateRender: false }, t1);
          // power2.inOut : passage des frontières de cases à 1/4 et 3/4 du trajet
          var q1 = t1 + d * Math.cbrt(.25 / 4), q2 = t1 + d * (1 - Math.cbrt(.25 / 4));
          [[71.25, 0], [q1, 1], [q2, 2]].forEach(function (e) { tl.set(gros, { textContent: N[e[1]], color: e[1] === 2 ? "#ffd21f" : "#fff" }, e[0]); B.forEach(function (b, k) { tl.set(b[0], { backgroundColor: k === e[1] ? (k === 2 ? "#ffd21f" : "rgba(255,255,255,.75)") : "rgba(255,255,255,.2)" }, e[0]); tl.set(b[1], { color: k === e[1] ? "#fff" : "rgba(255,255,255,.6)" }, e[0]); }); });
          // « loin d'être bradé » : trait du curseur vers « Bradé »
          var gg = svg(s), p = el(gg, "path", { d: "M" + mid + " " + (Y + 176) + "H" + (X + W / 2), fill: "none", stroke: "#fff", "stroke-width": 4 }); draw(p, 72.90, .5, "power2.inOut");
          [[mid, 72.85], [X + W / 2, 73.35]].forEach(function (e) { var r = el(gg, "path", { d: "M" + e[0] + " " + (Y + 160) + "V" + (Y + 192), fill: "none", stroke: "#fff", "stroke-width": 4 }); r.style.opacity = 0; tl.set(r, { opacity: 1 }, e[1]); });
          tl.to(B[0][0], { backgroundColor: "rgba(255,255,255,.95)", duration: .2 }, 73.35); tl.to(B[0][1], { color: "#fff", duration: .2 }, 73.35);
          div(s, AVIS, "top:1560px; line-height:1.35; color:rgba(255,255,255,.9)", "src"); })();

'''+cta+cap+'''        tl.set({}, {}, END);
        window.__timelines = window.__timelines || {}; window.__timelines["main"] = tl; tl.seek(0);
      })();
    </script>
  </body>
</html>
'''
html=html.replace('@FIN',str(FIN)).replace('@LOGO','height:300px; display:block; filter:brightness(0) invert(1)').replace('@LTOP','350px')
open('index.html','w').write(html)
