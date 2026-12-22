#!/usr/bin/env python3
"""Contrôle le lot avant envoi : python3 posts-quotidiens/controle.py <posts.json>. Code de sortie 1 si un point bloque."""
import json, os, re, subprocess, sys
from PIL import Image
f = sys.argv[1]; d = os.path.dirname(os.path.abspath(f)); P = json.load(open(f))["posts"]; ko = []
compte = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../.claude/skills/tweet-x/scripts/compte.py")
if len(P) != 5: ko.append(f"{len(P)} posts au lieu de 5")
if sum("visuel" in p for p in P) < 3: ko.append("moins de 3 posts avec visuel")
if len({p.get("heure") for p in P}) != len(P): ko.append("deux posts à la même heure")
for p in P:
    i = p["id"]
    for k in ("x", "facebook", "reponse", "alt", "verif", "utile", "heure"):
        if not p.get(k): ko.append(f"{i} : « {k} » manquant")
    n = int(subprocess.run([sys.executable, compte], input=p.get("x", ""), capture_output=True, text=True).stdout.split()[0]); print(f"{i:<14} {p.get('heure')}  X : {n}/280")
    if n > 280: ko.append(f"{i} : {n} caractères")
    if len(re.findall(r"\$[A-Z]{1,6}\b", p.get("x", ""))) > 1: ko.append(f"{i} : X refuse plus d'un $TICKER")
    if re.search(r"https?://|#\w|—", p.get("x", "")): ko.append(f"{i} : lien, hashtag ou tiret long dans le post X")
    if "pas un conseil en investissement" not in p.get("facebook", ""): ko.append(f"{i} : mention manquante sur Facebook")
    for im in ([p["photo"]] if "photo" in p else [i + "-x.png", i + "-fb.png"]):
        im = os.path.join(d, im)
        if not os.path.exists(im): ko.append("image absente : " + im); continue
        if os.path.getsize(im) > 5e6: ko.append("plus de 5 Mo : " + im)
        if min(Image.open(im).size) < 1000: ko.append("image trop petite : " + im)
print("\n".join("❌ " + k for k in ko) or "✅ Lot prêt"); sys.exit(bool(ko))
