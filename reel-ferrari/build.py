"""Fabrique index.html (à lancer depuis reel-ferrari/). Reprend les fonctions du bilan 2026. FIN = durée rendue."""
import sys
FIN=float(sys.argv[1]) if len(sys.argv)>1 else 79.9
# police des chiffres (2e argument) : fichier, graisse, taille, interlettrage, largeur, taille sur la courbe
POL={'inter':('inter-display-latin-var.woff2',600,168,'-.055em','100%',76),
'barlow':('barlow-condensed-latin-600-normal.woff2',600,232,'-.02em','100%',100),
'archivo':('archivo-latin-wdth-normal.woff2',400,164,'-.045em','125%',70),
'saira':('saira-latin-500-italic.woff2',500,186,'-.035em','100%',80),
'serif':('instrument-serif-latin-400-normal.woff2',400,232,'-.03em','100%',100),
}
pol=sys.argv[2] if len(sys.argv)>2 else 'saira';PF,PG,PT,PL,PW,PC=POL[pol]
old=open('../reel-bilan-2026/index.html').read()
def entre(a,b): i=old.index(a);return old[i:old.index(b,i)]
style=entre('<style>','</style>').replace('Reel épisode 28 · Bilan 2026, version cinéma : plans plein écran, frise chronologique, drapeau ou nom + compteur, courbes d\'une seule couleur.','Reel épisode 29 · Ferrari')
import re
style='\n'.join(l for l in style.split('\n') if 'Plex' not in l and 'Lora' not in l)
fn=entre('        function div(p, html','        // ===== 0 → 16,7 : accroche')
fd=entre('        // fonds des graphiques','        // 0 → 2,95')
fd=fd.replace('o.clair ? ".14"','o.clair ? ".14"')
# étiquette du point : chaque segment peut avoir son propre format
n=fd.count('sg((v / q[4] - 1) * 100, 0)');assert n==2;fd=fd.replace('sg((v / q[4] - 1) * 100, 0)','(q[6] || function (r) { return sg((r - 1) * 100, 0); })(v / q[4])')
cap=entre('        // ===== sous-titres','        tl.set({}, {}, END);').replace('if (t0 >= 16.7 && t0 < 19.95) return;','if (t0 >= 12.2 && t0 < 15.5) return;').replace('t0 < 16.7 ? 16.68 : 999','t0 < 12.2 ? 12.18 : 999')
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
    '''+style+'''</style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="@FIN" data-width="1080" data-height="1920">
      <audio id="vo" src="assets/voix.mp3" data-start="0" data-duration="@FIN" data-track-index="1"></audio>
      <div id="stage" class="clip" data-start="0" data-duration="@FIN" data-track-index="3" style="position:absolute; inset:0"></div>
      <div id="top" class="clip" data-start="0" data-duration="@FIN" data-track-index="4" style="position:absolute; inset:0; pointer-events:none"></div>
    </div>
    <script>
      (function () {
        var NS = "http://www.w3.org/2000/svg", tl = gsap.timeline({ paused: true }), END = @FIN;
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

        // ===== 0 → 12,2 : accroche =====
        // « vend moins de voitures » : −3 % ; « gagne plus d'argent » : +7 % de bénéfices (9 mois 2026). Un plan toutes les 0,6 s environ.
        plan(0, .72, "ferrari-route.jpg", { z0: 1.1, z1: 1.14, x0: -40, x1: 30, org: "50% 58%" });
        plan(.72, 1.2, "etrier.jpg", { z0: 1.12, z1: 1.18, org: "50% 0%", x0: 12, x1: -12 });
        plan(1.2, 1.72, "rangee.jpg", { z0: 1.04, z1: 1.1, pos: "70% 50%" });
        (function () { var d = sc(.72, 1.72, 0, top); (function (s) { div(s, "", "left:0; right:0; top:0; height:1150px; background:linear-gradient(180deg, rgba(3,8,20,.55) 0, rgba(3,8,20,.55) 62%, rgba(3,8,20,0) 100%)"); })(d); var s = voile(0, 1.72, .12); roule(s, 480, "Voitures vendues", "−3%", 0, 0, 0); })();
        plan(1.72, 2.36, "volant.jpg", { z0: 1.0, z1: 1.07 });
        plan(2.36, 2.98, "nuit.jpg", { z0: 1.06, z1: 1.14, org: "55% 70%" });
        plan(2.98, 3.6, "f40.jpg", { z0: 1.0, z1: 1.07, pos: "42% 50%" });
        (function () { var s = voile(1.72, 3.6, .06); div(s, "", "left:0; right:0; top:0; height:1150px; background:linear-gradient(180deg, rgba(3,8,20,.62) 0, rgba(3,8,20,.62) 62%, rgba(3,8,20,0) 100%)"); roule(s, 480, "Bénéfices", "+7%", 2.3, .75, 1.76); })();

        // 3,6 → 8,85 : onze ans de Bourse, une seule couleur (le jaune de Modène)
        (function () { var s = fond(3.6, 8.85); div(s, "<img src='assets/img/ferrari-nv.svg' style='@LOGO'>", "left:90px; top:@LTOP");
          courbe(s, { id: "fe", R: D.race, a: "2016-01-04", b: "2026-03-20", lo: 0, hi: 510, u: NBSP + "€", ticks: [100, 200, 300, 400, 500], col: "#ffd21f", xl: [["2018-01-01", "2018"], ["2020-01-01", "2020"], ["2022-01-01", "2022"], ["2024-01-01", "2024"]],
            segs: [["2016-01-04", "2025-02-17", 3.68, 2.35, 43.67, null, function (r) { return "×" + Math.round(r); }], ["2025-02-17", "2026-03-20", 7.1, 1.2, 487.9]] }); })();

        // 8,85 → 12,2 : « l'action bondit de nouveau », +42 % depuis mars
        plan(8.85, 11.05, "ferrari-sf90.jpg", { z0: 1.0, z1: 1.08, pos: "62% 50%", org: "55% 45%" });
        (function () { var s = voile(8.85, 11.05, .04); roule(s, 480, "L'action Ferrari", "+42%", 9.72, .8, 9.0); })();
        plan(11.05, 12.2, "cheval-noir.jpg", { z0: 1.0, z1: 1.06, f: "contrast(1.1) brightness(.85)" });

'''+cap+'''        tl.set({}, {}, END);
        window.__timelines = window.__timelines || {}; window.__timelines["main"] = tl; tl.seek(0);
      })();
    </script>
  </body>
</html>
'''
html=html.replace('@FIN',str(FIN)).replace('@LOGO','height:300px; display:block; filter:brightness(0) invert(1)').replace('@LTOP','350px')
open('index.html','w').write(html)
