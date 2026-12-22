# Recherche d'images sur Pinterest (sans compte). Usage : python3 pin.py "<requête>"
# Affiche : largeur hauteur url | titre | vidéo. Télécharger ensuite depuis i.pinimg.com/originals/…
import json,sys,urllib.request,urllib.parse
q=sys.argv[1]
data=json.dumps({"options":{"query":q,"scope":"pins","page_size":50},"context":{}})
u="https://www.pinterest.com/resource/BaseSearchResource/get/?source_url="+urllib.parse.quote("/search/pins/?q="+q)+"&data="+urllib.parse.quote(data)
r=urllib.request.Request(u,headers={"User-Agent":"Mozilla/5.0","Accept":"application/json","X-Pinterest-PWS-Handler":"www/search/[scope].js"})
j=json.load(urllib.request.urlopen(r,timeout=30))
res=j["resource_response"]["data"]["results"]
for p in res:
    im=p.get("images",{}).get("orig") or {}
    v=p.get("videos")
    vu=""
    if v and v.get("video_list"):
        vl=v["video_list"]; k=next((k for k in ["V_720P","V_EXP7","V_HLSV4"] if k in vl),list(vl)[0]); vu=vl[k]["url"]
    print(im.get("width"),im.get("height"),im.get("url"),"|",str(p.get("grid_title") or p.get("title") or "")[:50],"|",vu)
