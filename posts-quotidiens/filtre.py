"""Croise valorisation et tendance. Usage : filtre.py tendance.json valorisation.json
PEG = PER sur bénéfice de l'exercice suivant / croissance attendue du bénéfice entre l'exercice en cours et le suivant."""
import json,sys
T={x["t"]:x for x in json.load(open(sys.argv[1])) if "err" not in x};L=[]
for x in json.load(open(sys.argv[2])):
    t=T.get(x["t"])
    if "err" in x or not t or not x["e0"] or not x["e1"] or x["e0"]<=0 or x["cur"]!=x["fcur"]: continue
    g=(x["e1"]/x["e0"]-1)*100;pe=t["c"]/x["e1"]
    x.update(c=t["c"],e200=t["e200"],g=g,pe=pe,pg=pe/g if g>0 else None,rev=(x["rc"]/x["r90"]-1)*100 if x["r90"] and x["rc"] else 0,lev=((x["dette"] or 0)-(x["cash"] or 0))/x["ebitda"] if x["ebitda"] else 99,up=t["c"]>t["mm50"]>t["mm200"] and t["pente"]>0)
    x["ok"]=bool(x["pg"] and x["pg"]<1 and (x["s1"] or 0)>.1 and x["rev"]>0 and x["lev"]<2 and x["n1"]>=10);L.append(x)
f=lambda x:print(f"{x['t']:9} cours {x['c']} PER {x['pe']:.1f} croissance {x['g']:.0f}% PEG {x['pg'] and round(x['pg'],2)} CA {100*(x['s1'] or 0):.0f}% révisions {x['rev']:+.1f}% dette/EBITDA {x['lev']:.1f} écart MM200 {x['e200']}% {'TENDANCE OK' if x['up'] else ''}")
S=sorted([x for x in L if x["pg"] and x["pg"]<1],key=lambda x:x["pg"])
print(len(L),"actions comparables,",len(S),"avec PEG < 1")
print("\n# PEG<1 + ventes +10 % + révisions en hausse + dette nette < 2 x EBITDA + 10 analystes");[f(x) for x in S if x["ok"]]
print("\n# Faux bons PEG : PEG < 1 mais bénéfices révisés de -4 % ou pire");[f(x) for x in S if x["rev"]<=-4]
print("\n# Pires révisions sur 90 jours");[f(x) for x in sorted(L,key=lambda x:x["rev"])[:10]]
