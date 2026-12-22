"""Tendance de ~157 grandes actions (MM50, MM200, RSI, records). Usage : tendance.py sortie.json [dernière clôture AAAA-MM-JJ]"""
import sys,json,datetime as D
from cours import _yahoo
from concurrent.futures import ThreadPoolExecutor
FR="AC AI AIR MT.AS CS BNP EN CAP CA ACA BN DSY FGR ENGI EL RMS KER OR LR MC ML ORA RI PUB RNO SAF SGO SAN SU GLE STLAP STMPA HO TTE VIE DG BVI ERF ENX SOI UBI AF GTT RXL EDEN TEP NEX FDJU ALO VK".split()
FR=[c if '.' in c else c+'.PA' for c in FR]
US="AAPL MSFT NVDA AMZN GOOGL META AVGO TSLA BRK-B LLY JPM V MA UNH XOM COST WMT PG JNJ HD ABBV NFLX CRM ORCL AMD ADBE KO PEP MRK TMO CSCO ACN MCD DIS ABT INTC QCOM TXN INTU IBM NOW UBER PYPL NKE SBUX BA CAT GE HON LMT RTX GS MS BAC WFC C BLK SCHW AXP CVX COP SLB PFE BMY AMGN GILD VRTX REGN ISRG TGT LOW TJX CMG LULU MU AMAT LRCX KLAC PANW CRWD SNOW PLTR SHOP SPOT ABNB BKNG FDX UPS DE T VZ TMUS CMCSA F GM DELL ANET MRVL COIN HOOD NEM FCX ASML TSM NVO BABA SAP".split()
def f(t):
    try:
        d=_yahoo(t,"interval=1d&range=5y");q=d["indicators"]["quote"][0]
        p=[(a,c,v or 0) for a,c,v in zip(d["timestamp"],q["close"],q["volume"]) if c and (len(sys.argv)<3 or str(D.datetime.fromtimestamp(a,D.timezone.utc).date())<=sys.argv[2])]
        c=[x[1] for x in p]
        if len(c)<260: return None
        m=lambda n,k=0: sum(c[len(c)-n-k:len(c)-k])/n
        g=l=0
        for i in range(1,15): x=c[i]-c[i-1]; g+=max(x,0)/14; l+=max(-x,0)/14
        for i in range(15,len(c)): x=c[i]-c[i-1]; g=(g*13+max(x,0))/14; l=(l*13+max(-x,0))/14
        cross=None
        for k in range(0,60):
            a=m(50,k)>m(200,k); b=m(50,k+1)>m(200,k+1)
            if a!=b: cross=("dorée" if a else "mort",k); break
        h=max(c[-252:]);r5=max(c)
        return dict(t=t,n=d["meta"].get("shortName"),date=str(D.datetime.fromtimestamp(p[-1][0],D.timezone.utc).date()),c=round(c[-1],2),mm50=round(m(50),2),mm200=round(m(200),2),e200=round((c[-1]/m(200)-1)*100,1),pente=round((m(200)/m(200,21)-1)*100,1),rsi=round(100-100/(1+g/l)),h52=round((c[-1]/h-1)*100,1),r5=round((c[-1]/r5-1)*100),a1=round((c[-1]/c[-252]-1)*100),m3=round((c[-1]/c[-63]-1)*100),cross=cross)
    except Exception as e: return dict(t=t,err=str(e)[:60])
with ThreadPoolExecutor(8) as e: R=[x for x in e.map(f,FR+US) if x]
json.dump(R,open(sys.argv[1],'w'))
print("erreurs",[x['t'] for x in R if 'err' in x]);R=[x for x in R if 'err' not in x];print(len(R),set(x['date'] for x in R))
sh=lambda T,L:print("\n#",T,*[f"{x['t']} c{x['c']} e200 {x['e200']} pente {x['pente']} rsi {x['rsi']} h52 {x['h52']} r5 {x['r5']} 1an {x['a1']} 3m {x['m3']} {x['cross'] or ''}" for x in L],sep="\n")
U=[x for x in R if x['c']>x['mm50']>x['mm200'] and x['pente']>0]
sh("tendance haussière, <3% du plus haut 52s",sorted([x for x in U if x['h52']>-3],key=lambda x:-x['a1'])[:22])
sh("repli dans tendance haussière",sorted([x for x in R if x['pente']>0.5 and 0<x['e200']<6 and x['rsi']<45],key=lambda x:x['rsi'])[:12])
sh("survendu RSI<32",sorted([x for x in R if x['rsi']<32],key=lambda x:x['rsi'])[:20])
sh("croix récentes",sorted([x for x in R if x['cross'] and x['cross'][1]<=20],key=lambda x:x['cross'][1])[:24])
sh("pire tendance",sorted([x for x in R if x['c']<x['mm50']<x['mm200'] and x['pente']<0],key=lambda x:x['e200'])[:18])
