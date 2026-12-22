"""Cours + moyenne 200 + RSI d'une valeur, et issue de TOUS les précédents.
Usage : precedents.py TICKER w|d sortie.json [dernière séance AAAA-MM-JJ]   (w = semaines, d = séances)"""
import sys,json,datetime as D
from cours import _yahoo
def g(t,iv,p1):
    # semaines construites à partir des séances quotidiennes : lundi-dimanche, semaine en cours incluse
    d=_yahoo(t,f"interval=1d&period1={p1}&period2=4000000000");q=d["indicators"]["quote"][0];o=d["meta"].get("gmtoffset",0);W={}
    for a,b,h,l,c,v in zip(d["timestamp"],q["open"],q["high"],q["low"],q["close"],q["volume"]):
        if None in (b,h,l,c):continue
        x=D.datetime.fromtimestamp(a+o,D.timezone.utc).date()
        if len(sys.argv)>4 and str(x)>sys.argv[4]:continue
        k=x if iv=="d" else x-D.timedelta(days=x.weekday())
        if k in W:w=W[k];w[2]=max(w[2],h);w[3]=min(w[3],l);w[4]=c;w[5]+=v or 0
        else:W[k]=[str(k),b,h,l,c,v or 0]
    return [W[k] for k in sorted(W)]
def rsi(c):
    R=[None]*len(c);a=b=0
    for i in range(1,len(c)):
        x=c[i]-c[i-1];u=max(x,0);v=max(-x,0)
        if i<=14:a+=u/14;b+=v/14
        else:a=(a*13+u)/14;b=(b*13+v)/14
        if i>=14:R[i]=100-100/(1+a/b)
    return R
mm=lambda c,n:[None if i<n-1 else sum(c[i-n+1:i+1])/n for i in range(len(c))]
def fw(b,i,n):return round(100*(b[i+n][4]/b[i][4]-1)) if i+n<len(b) else None
t,iv,o=sys.argv[1:4];b=g(t,iv,0 if t!="BTC-USD" else 1410000000);c=[x[4] for x in b];R=rsi(c);M=mm(c,200);an=52 if iv=="w" else 252;ec=an//2
print(t,b[-1][0],"clôture",round(c[-1],2),"MM200",M[-1] and round(M[-1],2),"RSI",round(R[-1]),"record",round(max(c),2))
def cas(nom,test):
    hors=999;print("#",nom)
    for i in range(14,len(b)):
        if not test(i):hors+=1;continue
        if hors>=ec:print("  ",b[i][0],round(c[i],2),"6 mois",fw(b,i,ec),"1 an",fw(b,i,an),"2 ans",fw(b,i,2*an),"pire sur 1 an",round(100*(min(x[3] for x in b[i:i+an+1])/c[i]-1)))
        hors=0
cas("RSI sous 30",lambda i:R[i]<30);cas("Contact avec la MM200",lambda i:M[i] and b[i][3]<=M[i])
json.dump(dict(b=b,rsi=R,mm=M),open(o,"w"))
