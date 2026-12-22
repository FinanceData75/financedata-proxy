"""Configurations hebdomadaires rares (MM200 semaines, RSI). Usage : configurations.py tendance.json"""
import sys,json,datetime as D
from cours import _yahoo
from concurrent.futures import ThreadPoolExecutor
T=[x['t'] for x in json.load(open(sys.argv[1]))]+["^GSPC","^NDX","^FCHI","BTC-USD","GC=F"]
def f(t):
    try:
        d=_yahoo(t,"interval=1wk&period1=0&period2=4000000000");q=d["indicators"]["quote"][0]
        p=[(a,l,c) for a,l,c in zip(d["timestamp"],q["low"],q["close"]) if c and l];c=[x[2] for x in p];n=len(c)
        if n<320: return None
        dt=lambda i:str(D.datetime.fromtimestamp(p[i][0],D.timezone.utc).date())
        cs=[0]
        for x in c: cs.append(cs[-1]+x)
        m=lambda i:(cs[i+1]-cs[i-199])/200
        # RSI 14 hebdo
        g=l=0;R=[None]*n
        for i in range(1,n):
            x=c[i]-c[i-1];u=max(x,0);v=max(-x,0)
            if i<=14: g+=u/14;l+=v/14
            else: g=(g*13+u)/14;l=(l*13+v)/14
            if i>=14:R[i]=100-100/(1+g/l) if l else 100
        # épisodes : clôture sous MM200s après au moins 26 semaines au-dessus
        E=[];ab=0
        for i in range(199,n):
            if c[i]<m(i):
                if ab>=26:E.append((dt(i),round(100*(c[min(i+52,n-1)]/c[i]-1)) if i+52<n else None))
                ab=0
            else: ab+=1
        rec=min(R[max(14,n-1040):]);below=[dt(i) for i in range(14,n) if R[i]<=R[-1]]
        return dict(t=t,e=round(100*(c[-1]/m(n-1)-1),1),rsi=round(R[-1]),n=n,deb=dt(0),E=E[-7:],nE=len(E),rar=len(below),last=below[-2] if len(below)>1 else None,bas=min(range(n-520 if n>520 else 0,n),key=lambda i:c[i])==n-1,d=dt(-1))
    except Exception as e: return None
with ThreadPoolExecutor(8) as e:R=[x for x in e.map(f,T) if x]
print(len(R),set(x['d'] for x in R))
print("# près MM200s");[print(x['t'],x['e'],'rsi',x['rsi'],x['deb'],x['nE'],x['E']) for x in sorted(R,key=lambda x:abs(x['e'])) if abs(x['e'])<4]
print("# RSI hebdo rare");[print(x['t'],'rsi',x['rsi'],'semaines aussi basses',x['rar'],'/',x['n'],'dernière',x['last'],x['e']) for x in sorted(R,key=lambda x:x['rar']/x['n'])[:14]]
print("# plus bas 10 ans",[x['t'] for x in R if x['bas']])
