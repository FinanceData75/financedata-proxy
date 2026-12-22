#!/usr/bin/env python3
"""Cherche de très belles photos réutilisables (Pixabay et Wikimedia Commons), sans image IA.
Recherche : python3 posts-quotidiens/photos.py "<requête en anglais>" <dossier>   → aperçus numérotés, planche.jpg et photos.json
Choix     : python3 posts-quotidiens/photos.py --prendre <dossier> <numéro> <sortie.jpg>   → photo recadrée en 1600×1200, sans texte ajouté
Commons : seules les licences CC0, domaine public et CC BY sont gardées ; « credit » non vide = crédit obligatoire dans le post."""
import json, os, re, sys, time, io, urllib.request, urllib.parse
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageDraw, ImageOps
Image.MAX_IMAGE_PIXELS = 3e8
UA = {"User-Agent": "Mozilla/5.0"}
def get(u, n=3):
    for i in range(n):
        try: return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=25).read()
        except Exception:
            if i == n - 1: raise
            time.sleep(1.5 * (i + 1))
def pixabay(q):
    k = os.environ.get("PIXABAY_API_KEY")
    if not k: print("⚠️ PIXABAY_API_KEY absente"); return []
    d = json.loads(get("https://pixabay.com/api/?" + urllib.parse.urlencode({"key": k, "q": q, "image_type": "photo", "min_width": 2400, "per_page": 30, "safesearch": "true"})))
    return [{"source": "Pixabay", "titre": h["tags"][:80], "auteur": h["user"], "licence": "Pixabay", "credit": "", "page": h["pageURL"], "apercu": h["webformatURL"], "url": h["largeImageURL"], "w": h["imageWidth"], "h": h["imageHeight"]}
            for h in d["hits"] if not h.get("isAiGenerated") and not h.get("isLowQuality") and h["imageWidth"] >= h["imageHeight"]][:10]
def commons(q):
    p = {"action": "query", "format": "json", "generator": "search", "gsrnamespace": 6, "gsrlimit": 40, "gsrsearch": q + " filetype:bitmap filew:>2400", "prop": "imageinfo", "iiprop": "url|size|extmetadata"}
    for i in range(4):
        d = json.loads(get("https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(p)))
        if "error" not in d: break
        time.sleep(3)
    else: print("⚠️ Commons indisponible :", d["error"].get("code")); return []
    out = []
    for x in sorted(d.get("query", {}).get("pages", {}).values(), key=lambda x: x.get("index", 0)):
        i = x["imageinfo"][0]; m = i["extmetadata"]; v = lambda k: re.sub("<[^>]+>", "", m.get(k, {}).get("value", "")).strip(); lic = v("LicenseShortName")
        if i["width"] < i["height"] or i["size"] > 9e6 or not re.match(r"(CC0|Public domain|PDM|CC BY \d)", lic) or not x["title"].lower().endswith((".jpg", ".jpeg")): continue
        au = " ".join(v("Artist").split())[:60]
        out.append({"source": "Commons", "titre": x["title"][5:85], "auteur": au, "licence": lic, "date": v("DateTimeOriginal")[:30], "credit": f"📷 {au} ({lic})" if lic.startswith("CC BY") else "", "page": i["descriptionurl"], "apercu": i["url"], "url": i["url"], "w": i["width"], "h": i["height"]})
    return out[:6]   # originaux : les miniatures (thumb.wikimedia.org) ne sont pas dans le réseau autorisé
if sys.argv[1] == "--prendre":
    L = json.load(open(os.path.join(sys.argv[2], "photos.json"))); f = L[int(sys.argv[3])]
    im = ImageOps.exif_transpose(Image.open(io.BytesIO(get(f["url"])))).convert("RGB")
    ImageOps.fit(im, (1600, 1200), Image.LANCZOS, centering=(.5, .45)).save(sys.argv[4], quality=93)
    json.dump(f, open(os.path.splitext(sys.argv[4])[0] + ".json", "w"), ensure_ascii=False, indent=1); print("original téléchargé :", im.size); print(json.dumps(f, ensure_ascii=False, indent=1)); sys.exit()
q, dos = sys.argv[1], sys.argv[2]; os.makedirs(dos, exist_ok=True); L = []
for f in (pixabay, commons):
    try: L += f(q)
    except Exception as e: print("⚠️", f.__name__, str(e)[:100])
def apercu(x):
    try:
        im = Image.open(io.BytesIO(get(x["apercu"], 2))); im.draft("RGB", (800, 600)); return ImageOps.fit(ImageOps.exif_transpose(im).convert("RGB"), (396, 296))
    except Exception as e: return str(e)[:60]
with ThreadPoolExecutor(6) as ex: A = list(ex.map(apercu, L))
L, A = [x for x, a in zip(L, A) if not isinstance(a, str)], [a for a in A if not isinstance(a, str)]   # sans aperçu = inutilisable
P = Image.new("RGB", (5 * 400, 300 * ((len(L) + 4) // 5 or 1)), "white"); dr = ImageDraw.Draw(P)
for n, (x, im) in enumerate(zip(L, A)):
    X, Y = n % 5 * 400, n // 5 * 300; P.paste(im, (X, Y)); dr.rectangle((X, Y, X + 50, Y + 34), fill="black"); dr.text((X + 6, Y + 3), str(n), fill="white", font_size=26)
    print(n, x["source"], x["licence"], f"{x['w']}×{x['h']}", "|", x["titre"], "|", x["credit"])
P.save(os.path.join(dos, "planche.jpg"), quality=85); json.dump(L, open(os.path.join(dos, "photos.json"), "w"), ensure_ascii=False, indent=1)
