#!/usr/bin/env python3
"""Vraies vidéos libres (Pixabay), sans IA. python3 -I videos.py "<requête en anglais>" <dossier>  → planche.jpg + videos.json
Choix : python3 -I videos.py --prendre <dossier> <numéro> <début s> <durée s> <dossier-images>  → images 1080×1920 à 30 i/s, pour un écran « clip »"""
import json, os, sys, io, subprocess, urllib.request, urllib.parse
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageDraw, ImageOps
get = lambda u: urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=40).read()
if sys.argv[1] == "--prendre":
    d, n, deb, dur, out = sys.argv[2:7]; v = json.load(open(d + "/videos.json"))[int(n)]; os.makedirs(out, exist_ok=True)
    src = out.rstrip("/") + ".mp4"; open(src, "wb").write(get(v["url"]))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", deb, "-t", dur, "-i", src, "-vf", "fps=30,scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920", "-q:v", "3", out + "/%04d.jpg"], check=True)
    print(len([f for f in os.listdir(out) if f.endswith(".jpg")]), "images", v["page"]); sys.exit()
q, d = sys.argv[1:3]; os.makedirs(d, exist_ok=True)
H = json.loads(get("https://pixabay.com/api/videos/?" + urllib.parse.urlencode({"key": os.environ["PIXABAY_API_KEY"], "q": q, "per_page": 20, "safesearch": "true"})))["hits"]
L = []
for h in H:
    if h.get("isAiGenerated"): continue
    V = sorted((x for x in h["videos"].values() if x.get("url") and x["height"] >= 1080), key=lambda x: x["height"])
    if V: L.append({"url": V[0]["url"], "w": V[0]["width"], "h": V[0]["height"], "duree": h["duration"], "titre": h["tags"][:70], "page": h["pageURL"], "auteur": h["user"], "apercu": V[0].get("thumbnail") or h["videos"]["tiny"]["thumbnail"]})
def ap(x):
    try: return ImageOps.fit(Image.open(io.BytesIO(get(x["apercu"]))).convert("RGB"), (316, 236))
    except Exception: return Image.new("RGB", (316, 236), "gray")
with ThreadPoolExecutor(6) as e: A = list(e.map(ap, L[:15]))
P = Image.new("RGB", (1600, 240 * max(1, (len(A) + 4) // 5)), "white"); dr = ImageDraw.Draw(P)
for n, im in enumerate(A): X, Y = n % 5 * 320, n // 5 * 240; P.paste(im, (X, Y)); dr.rectangle((X, Y, X + 40, Y + 28), fill="black"); dr.text((X + 5, Y + 2), str(n), fill="white", font_size=22); print(n, f"{L[n]['w']}x{L[n]['h']}", L[n]["duree"], "s", L[n]["titre"])
P.save(d + "/planche.jpg"); json.dump(L, open(d + "/videos.json", "w"), ensure_ascii=False, indent=1)
