// Moteur de montage : dessine l'image d'un reel à l'instant t. Tout est une fonction de t, donc le rendu est exact à l'image près.
const W = 1080, H = 1920, X0 = 110, X1 = 970, NAVY = '#0b1f44', GRIS = '#6b7690', CLAIR = '#c9cfdb', VERT = '#12b76a', ROUGE = '#ff1f3d', BLEU = '#1f5eff';
let S, M, c, IMG = {}, FIN;
const borne = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x)), doux = x => 1 - Math.pow(1 - borne(x), 3), lie = x => { x = borne(x); return x * x * (3 - 2 * x); };
const net = s => s.toLowerCase().replace(/’/g, "'").replace(/[^\p{L}\d%']/gu, '');
// repère un passage de la voix : « repere("41 euros", 21.8) » = début de ces mots, après l'instant donné
function repere(p, apres = 0, fin = false) {
  if (typeof p === 'number') return p; const q = p.split(/\s+/).map(net).filter(Boolean);
  for (let i = 0; i <= M.length - q.length; i++) if (M[i].s >= apres - .01 && q.every((x, k) => net(M[i + k].w) === x)) return fin ? M[i + q.length - 1].e : M[i].s;
  throw Error('Passage introuvable dans la voix : « ' + p + ' » après ' + apres.toFixed(1) + ' s');
}
function texte(s, x, y, z, o = {}) { c.save(); c.globalAlpha *= o.a ?? 1; c.font = `${o.g ?? 800} ${z}px Display`; c.letterSpacing = (o.e ?? (z > 40 ? -.045 : -.02)) * z + 'px'; c.textAlign = o.al || 'left'; c.fillStyle = o.c || NAVY; c.textBaseline = 'alphabetic'; if (o.max) { const w = c.measureText(s).width; if (w > o.max) { z *= o.max / w; c.font = `${o.g ?? 800} ${z}px Display`; c.letterSpacing = (o.e ?? -.045) * z + 'px'; } } c.fillText(s, x, y); const w = c.measureText(s).width; c.restore(); return w; }
function lignes(s, x, y, z, max, o = {}) { c.font = `${o.g ?? 800} ${z}px Display`; c.letterSpacing = -.045 * z + 'px'; const L = []; let l = ''; for (const m of s.split(' ')) { if (l && c.measureText(l + ' ' + m).width > max) { L.push(l); l = m; } else l = l ? l + ' ' + m : m; } L.push(l); L.forEach((l, i) => texte(l, x, y + i * z * 1.12, z, o)); return y + (L.length - 1) * z * 1.12; }
const nb = (v, d = 0) => { const [a, b] = Math.abs(v).toFixed(d).split('.'); return (v < 0 ? '−' : '') + a.replace(/\B(?=(\d{3})+$)/g, ' ') + (b ? ',' + b : ''); };
function plein(im, z = 1, dx = 0) { const k = Math.max(W / im.width, H / im.height) * z, w = im.width * k, h = im.height * k; c.drawImage(im, (W - w) / 2 + dx, (H - h) / 2, w, h); }
function voile(a, b) { const g = c.createLinearGradient(0, 0, 0, H); g.addColorStop(0, `rgba(0,11,34,${a})`); g.addColorStop(.45, 'rgba(0,11,34,.12)'); g.addColorStop(1, `rgba(0,11,34,${b})`); c.fillStyle = g; c.fillRect(0, 0, W, H); }
function titre(s, t) { const p = doux((t - s.t0) / .35); c.save(); c.globalAlpha = s.pop === 0 ? 1 : p; let y = 372; if (s.titre) y = lignes(s.titre, X0, y, 76, X1 - X0); if (s.sous) texte(s.sous, X0, y + 58, 36, { g: 500, c: GRIS, max: X1 - X0 }); c.restore(); return y; }
const source = s => s.source && texte(s.source, X0, 1290, 25, { g: 500, c: '#a3abbb', max: X1 - X0 });
const T = {
  // courbe : data [[date, cours]], depuis, jusqua, trace [{de, a, date}], notes [{date, texte:[gros, petit], de, x, y, al}], rougeDes, compteur
  courbe(s, t) {
    c.fillStyle = '#fff'; c.fillRect(0, 0, W, H); titre(s, t);
    const D = s.D, n = D.length, y0 = 1180, yh = 560, xa = X0, xb = s.bord ?? X1, max = Math.max(...D.map(d => d[1])) * (s.marge ?? 1.06), min = s.min ?? 0;
    const j = d => Date.parse(d), d0 = j(D[0][0]), d1 = j(D[n - 1][0]), X = d => xa + (j(d) - d0) / (d1 - d0) * (xb - xa), Y = v => y0 - (v - min) / (max - min) * (y0 - yh);
    let cur = s.trace?.length ? d0 : d1; for (const k of s.trace || []) if (t >= k.t0) { const b = Math.min(d1, j(k.date)); cur = k.p + (b - k.p) * lie((t - k.t0) / Math.max(.2, k.t1 - k.t0)); }
    c.strokeStyle = '#e3e7ee'; c.lineWidth = 2; c.beginPath(); c.moveTo(xa, y0); c.lineTo(X1, y0); c.stroke();
    const an = [...new Set(D.map(d => d[0].slice(0, 4)))].slice(1), pas = Math.ceil(an.length / 6); an.forEach((a, i) => { if (i % pas || X(a + '-01-01') > xb - 20) return; texte(a, X(a + '-01-01'), y0 + 46, 28, { g: 500, c: GRIS, al: 'center' }); });
    const P = []; for (let i = 0; i < n; i++) { const x = j(D[i][0]); if (x <= cur) P.push([X(D[i][0]), Y(D[i][1]), D[i][0], D[i][1]]); else { if (i) { const a = j(D[i - 1][0]), f = (cur - a) / (x - a), v = D[i - 1][1] + (D[i][1] - D[i - 1][1]) * f; P.push([xa + (cur - d0) / (d1 - d0) * (xb - xa), Y(v), D[i][0], v]); } break; } }
    const trait = (Q, col) => { if (Q.length < 2) return; const g = c.createLinearGradient(0, yh, 0, y0); g.addColorStop(0, col + '59'); g.addColorStop(1, col + '05'); c.beginPath(); Q.forEach((p, i) => i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1])); c.lineTo(Q.at(-1)[0], y0); c.lineTo(Q[0][0], y0); c.fillStyle = g; c.fill(); c.beginPath(); Q.forEach((p, i) => i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1])); c.strokeStyle = col; c.lineWidth = 7; c.lineJoin = c.lineCap = 'round'; c.stroke(); };
    const col = s.couleur || VERT; if (s.rougeDes) { const k = P.findIndex(p => p[2] >= s.rougeDes); trait(k < 0 ? P : P.slice(0, k + 1), CLAIR); if (k >= 0) trait(P.slice(k), ROUGE); } else trait(P, col);
    const q = P.at(-1), cc = s.rougeDes ? (q[2] >= s.rougeDes ? ROUGE : CLAIR) : col; const rond = (x, y, k, r = 13) => { c.fillStyle = k + '30'; c.beginPath(); c.arc(x, y, r * 2.1, 0, 7); c.fill(); c.fillStyle = k; c.beginPath(); c.arc(x, y, r, 0, 7); c.fill(); c.strokeStyle = '#fff'; c.lineWidth = 5; c.stroke(); };
    rond(q[0], q[1], cc);
    if (s.logo) { const im = IMG[s.logo], h = 96; c.drawImage(im, X0, 250, im.width * h / im.height, h); }
    if (s.compteur) { texte(nb(q[3], 0) + '€', X0, 470, 128); if (s.compteurSous) texte(s.compteurSous, X0, 524, 34, { g: 500, c: GRIS }); }
    for (const a of s.notes || []) { const p = doux((t - a.t0) / .3); if (p <= 0) continue; const d = D.reduce((m, x) => Math.abs(j(x[0]) - j(a.date)) < Math.abs(j(m[0]) - j(a.date)) ? x : m), x = X(d[0]), y = Y(d[1]); c.save(); c.globalAlpha = p; rond(x, y, a.c || cc, 13); const ax = a.px ?? x + (a.x ?? 0), ay = (a.py ?? y + (a.y ?? -70)) + 14 * (1 - p); texte(a.texte[0], ax, ay, a.z || 64, { al: a.al || 'center', c: a.ct || NAVY }); if (a.texte[1]) texte(a.texte[1], ax, ay + 42, 32, { g: 500, c: GRIS, al: a.al || 'center' }); c.restore(); }
    source(s);
  },
  // barres horizontales : L [{nom, v, texte, c, de}]
  barres(s, t) {
    c.fillStyle = '#fff'; c.fillRect(0, 0, W, H); titre(s, t); const mx = Math.max(...s.L.map(l => l.v));
    s.L.forEach((l, i) => { const y = 610 + i * 270, p = lie((t - l.t0) / (l.duree || .7)), a = doux((t - l.t0 + .15) / .25); if (a <= 0) return; c.save(); c.globalAlpha = a; texte(l.nom, X0, y, 42, { g: 600, c: i || l.fort ? NAVY : GRIS }); const w = Math.max(6, (X1 - X0) * l.v / mx * p); c.fillStyle = l.c || CLAIR; c.fillRect(X0, y + 30, w, 110); const s1 = l.texte ?? nb(l.v * p) + '€', z = 72; c.font = `800 ${z}px Display`; c.letterSpacing = -.045 * z + 'px'; const lw = c.measureText(s1).width, dedans = w > lw + 60; texte(s1, dedans ? X0 + w - 28 : X0 + w + 24, y + 111, z, { al: dedans ? 'right' : 'left', c: dedans ? '#fff' : NAVY }); c.restore(); }); source(s);
  },
  // colonnes annuelles : L [{nom, v}], arrivent l'une après l'autre
  colonnes(s, t) {
    c.fillStyle = '#fff'; c.fillRect(0, 0, W, H); titre(s, t); const n = s.L.length, g = 34, w = (X1 - X0 - g * (n - 1)) / n, mx = Math.max(...s.L.map(l => Math.abs(l.v))), z0 = 1030, k = 420 / mx;
    s.L.forEach((l, i) => { const p = lie((t - s.t0 - .1 - i * (s.pas || .22)) / .45), x = X0 + i * (w + g), h = l.v * k * p; c.fillStyle = l.v >= 0 ? VERT : ROUGE; const hh = Math.abs(h) < 5 && p > 0 ? 5 : Math.abs(h); c.fillRect(x, l.v >= 0 ? z0 - hh : z0, w, hh); texte(l.nom, x + w / 2, z0 + 120, 34, { g: 600, c: GRIS, al: 'center' }); if (p > .3) texte((l.v > 0 ? '+' : '') + nb(l.v, Math.abs(l.v) < 1 ? 1 : 0) + ' %', x + w / 2, l.v >= 0 ? z0 - hh - 22 : z0 + hh + 48, 46, { al: 'center', c: l.v >= 0 ? VERT : ROUGE, a: borne((p - .3) * 2) }); });
    c.fillStyle = NAVY; c.fillRect(X0, z0 - 1, X1 - X0, 2); source(s);
  },
  // grand chiffre sur bleu nuit, flou jusqu'à « revele »
  chiffre(s, t) {
    c.fillStyle = '#000b22'; c.fillRect(0, 0, W, H); const p = doux((t - s.t0) / .4), r = s.revele == null ? 0 : doux((t - s.revele) / .35);
    texte(s.sur, W / 2, 700, 46, { al: 'center', g: 600, c: '#a9b6d3', a: p }); c.save(); c.globalAlpha = p; const fl = 46 * (1 - r); if (fl > .5) c.filter = `blur(${fl}px)`; const z = (s.z || 300) * (.94 + .06 * p + (r > 0 ? .06 * Math.sin(Math.PI * borne((t - s.revele) / .35)) : 0)); texte(s.texte, W / 2, 1000, z, { al: 'center', c: '#fff', max: 900 }); c.restore();
    if (s.dessous && r > 0) texte(s.dessous, W / 2, 1110, 44, { al: 'center', g: 500, c: '#a9b6d3', a: r, max: 900 });
  },
  // vraie vidéo (dossier d'images à 30 i/s) ou photo, avec carte facultative : carte {sur, texte, sous, de, y}
  clip(s, t) {
    const L = IMG[s.clip], k = Math.min(L.length - 1, Math.max(0, Math.floor((t - s.t0) * 30 * (s.vitesse || 1)))); plein(L[k], 1 + .05 * (t - s.t0) / (s.t1 - s.t0)); voile(s.voile ?? .35, .72);
    if (s.titre) { const p = doux((t - s.t0) / .35); c.save(); c.globalAlpha = p; lignes(s.titre, X0, 372, 76, X1 - X0, { c: '#fff' }); c.restore(); }
    const a = s.carte; if (a) { const p = doux((t - a.t0) / .35); if (p > 0) { c.save(); c.globalAlpha = p; const z = a.z || 120; c.font = `800 ${z}px Display`; c.letterSpacing = -.045 * z + 'px'; let w = c.measureText(a.texte).width; c.letterSpacing = '0px'; for (const x of [a.sur, a.sous]) if (x) { c.font = '600 36px Display'; w = Math.max(w, c.measureText(x).width); } w = Math.min(900, w + 100); const h = 74 + (a.sur ? 50 : 0) + z * .86 + (a.sous ? 62 : 0), x = (W - w) / 2, y = (a.y || 720) + 24 * (1 - p); c.shadowColor = 'rgba(0,11,34,.35)'; c.shadowBlur = 50; c.fillStyle = '#fff'; c.beginPath(); c.roundRect(x, y, w, h, 4); c.fill(); c.shadowColor = 'transparent'; let yy = y + 40; if (a.sur) { texte(a.sur, W / 2, yy + 30, 34, { g: 600, c: GRIS, al: 'center', max: w - 60 }); yy += 50; } texte(a.texte, W / 2, yy + z * .76, z, { al: 'center', c: a.c || NAVY, max: w - 60 }); if (a.sous) texte(a.sous, W / 2, yy + z * .86 + 46, 36, { g: 500, c: GRIS, al: 'center', max: w - 60 }); c.restore(); } }
    if (s.mention) lignes(s.mention, X0, 1600, 27, X1 - X0, { g: 500, c: 'rgba(255,255,255,.85)' });
  },
  cta(s, t) {
    c.fillStyle = '#eef1f5'; c.fillRect(0, 0, W, H); const p = doux((t - s.t0) / .45), cy = 760, r = 170 * (.85 + .15 * p); c.save(); c.globalAlpha = p; const g = c.createConicGradient(-1 + (1 - p) * 2, W / 2, cy); [['0', '#feda75'], ['.25', '#fa7e1e'], ['.5', '#d62976'], ['.75', '#962fbf'], ['1', '#feda75']].forEach(([a, b]) => g.addColorStop(+a, b)); c.strokeStyle = g; c.lineWidth = 14; c.beginPath(); c.arc(W / 2, cy, r + 22, 0, 7); c.stroke(); c.fillStyle = '#0b1f44'; c.beginPath(); c.arc(W / 2, cy, r, 0, 7); c.fill(); const im = IMG['@blanc'], iw = r * 1.5; c.drawImage(im, W / 2 - iw / 2, cy - iw * im.height / im.width / 2, iw, iw * im.height / im.width); texte('FinanceData', W / 2, 1080, 84, { al: 'center' });
    const ok = t >= s.clic, q = ok ? doux((t - s.clic) / .25) : 0, bw = 420 * (1 - .05 * Math.sin(Math.PI * q)), bh = 112; c.fillStyle = ok ? '#dfe4ed' : BLEU; c.beginPath(); c.roundRect(W / 2 - bw / 2, 1150, bw, bh, 4); c.fill(); texte(ok ? 'Abonné ✓' : "S'abonner", W / 2, 1222, 50, { al: 'center', g: 700, c: ok ? NAVY : '#fff' }); c.restore();
  } };
function sousTitre(t, s) {
  if (s.type === 'cta') return; const g = M.G.find(g => t >= g.s - .02 && t < g.f); if (!g) return; const z = 60; c.font = `700 ${z}px Display`; c.letterSpacing = -.04 * z + 'px'; const w = c.measureText(g.w).width + 52, h = 98, y = 1385; c.fillStyle = 'rgba(8,10,20,.72)'; c.beginPath(); c.roundRect(W / 2 - w / 2, y, w, h, 6); c.fill(); texte(g.w, W / 2, y + 69, z, { al: 'center', g: 700, c: '#fff', e: -.04 });
}
window.prepare = async (spec, mots, data, clips, base) => {
  S = spec; M = mots; const cv = document.querySelector('canvas'); c = cv.getContext('2d', { willReadFrequently: true }); const f = new FontFace('Display', 'url(/assets/inter-display-latin-var.woff2)', { weight: '100 900' }); await f.load(); document.fonts.add(f);
  const ch = u => new Promise((ok, ko) => { const i = new Image(); i.onload = () => ok(i); i.onerror = () => ko(Error('Image absente : ' + u)); i.src = u; }); IMG['@blanc'] = await ch('/assets/logo-financedata-blanc.png');
  // groupes de sous-titres : 3 mots au plus, coupés à la ponctuation, un nombre jamais séparé de son unité
  const G = []; let g = null; M.forEach((m, i) => { const suite = /^(%|euros?|ans|000)/i.test(m.w) || /^\d/.test(m.w) && /^\d+$/.test(M[i - 1]?.w || ''); if (!g || (g.n >= 3 || g.fini) && !suite || (g.w + m.w).length > 24 && !suite) { g = { w: m.w, s: m.s, n: 1 }; G.push(g); } else { g.w += ' ' + m.w; g.n++; } g.fini = /[.,!?]$/.test(m.w); g.e = m.e; }); G.forEach((g, i) => { g.f = Math.min(G[i + 1]?.s ?? g.e, g.e + .5); g.w = g.w.replace(/\.$/, '').replace(/,$/, ''); }); M.G = G;
  FIN = M.at(-1).e + .5; let ap = 0; for (const s of S.scenes) { s.t0 = repere(s.de, ap); ap = s.t0; } S.scenes[0].t0 = 0; S.scenes.forEach((s, i) => s.t1 = S.scenes[i + 1]?.t0 ?? FIN);
  for (const s of S.scenes) { let k = s.t0; const r = (p, d) => p == null ? d : k = repere(p, s.t0);
    if (s.type === 'courbe') { s.D = data[s.data].filter(d => d[0] >= s.depuis && d[0] <= (s.jusqua || '9')); let p = Date.parse(s.D[0][0]); for (const x of s.trace || []) { x.t0 = r(x.de, s.t0); x.t1 = x.a ? repere(x.a, x.t0, true) : x.t0 + (x.duree || 1); x.p = p; p = Math.min(Date.parse(x.date), Date.parse(s.D.at(-1)[0])); } for (const a of s.notes || []) a.t0 = r(a.de, s.t0); if (s.logo) IMG[s.logo] ??= await ch('/assets/logos/' + s.logo); }
    if (s.L && s.type === 'barres') for (const l of s.L) l.t0 = r(l.de, s.t0); if (s.type === 'chiffre') s.revele = s.revele == null ? null : repere(s.revele, s.t0); if (s.carte) s.carte.t0 = r(s.carte.de, s.t0); if (s.type === 'cta') s.clic = repere(s.clic || 'abonnez-vous', s.t0);
    if (s.clip) IMG[s.clip] = null; }
  window.base = base; window.clips = clips; return { fin: FIN, scenes: S.scenes.map(s => [s.type, +s.t0.toFixed(2), +s.t1.toFixed(2)]) };
};
window.image = async t => {
  const s = S.scenes.findLast(s => t >= s.t0 - 1e-6), ch = u => new Promise((ok, ko) => { const i = new Image(); i.onload = () => ok(i); i.onerror = () => ko(Error('Image absente : ' + u)); i.src = u; });
  if (s.clip && !IMG[s.clip]) IMG[s.clip] = { length: clips[s.clip].length, vues: {} }; if (s.clip) { const L = IMG[s.clip], k = Math.min(L.length - 1, Math.max(0, Math.floor((t - s.t0) * 30 * (s.vitesse || 1)))); for (const q in L) if (/^\d+$/.test(q) && +q !== k) delete L[q]; L[k] ??= await ch(clips[s.clip][k]); }
  c.clearRect(0, 0, W, H); c.save(); T[s.type](s, t); c.restore(); sousTitre(t, s); return document.querySelector('canvas').toDataURL('image/jpeg', .95).slice(23);
};
