"""Prévisions de bénéfices, révisions sur 90 jours et dette (Yahoo). Usage : valorisation.py tendance.json sortie.json"""
import sys,subprocess,tempfile,urllib.request as U,http.cookiejar as C,json,re,time
from concurrent.futures import ThreadPoolExecutor
o=U.build_opener(U.HTTPCookieProcessor(C.CookieJar()));o.addheaders=[("User-Agent","Mozilla/5.0")]
Y="https://query1.finance.yahoo.com/"
ua="Mozilla/5.0";J=tempfile.mktemp()
for essai in range(2):
    subprocess.run(["curl","-s","-m","15","-A",ua,"-c",J,"-o","/dev/null","https://fc.yahoo.com/"])
    k=subprocess.run(["curl","-s","-m","15","-A",ua,"-b",J,Y+"v1/test/getcrumb"],capture_output=True,text=True).stdout.strip()
    if k and " " not in k: break
    if not essai: time.sleep(45)
if not k or " " in k: sys.exit("Jeton Yahoo refusé (débit limité) : attendre 1 minute et relancer une fois")
ck=[l.rstrip("\n").replace("#HttpOnly_","").split("\t") for l in open(J)];ck=[c for c in ck if len(c)==7]
o.addheaders+=[("Cookie","; ".join(c[5]+"="+c[6] for c in ck))]
T=[x['t'] for x in json.load(open(sys.argv[1]))]
def f(t):
    for a in range(2):
        try:
            r=json.load(o.open(Y+f"v10/finance/quoteSummary/{t}?modules=defaultKeyStatistics,financialData,earningsTrend,price,summaryDetail&crumb="+U.quote(k),timeout=15))["quoteSummary"]["result"][0]
            g=lambda m,x:(r.get(m,{}).get(x) or {}).get("raw") if isinstance(r.get(m,{}).get(x),dict) else r.get(m,{}).get(x)
            e={x["period"]:x for x in r["earningsTrend"]["trend"]};n=lambda p,a,b="avg":(e.get(p,{}).get(a,{}).get(b) or {}).get("raw")
            return dict(t=t,px=g("price","regularMarketPrice"),cur=g("price","currency"),fcur=g("financialData","financialCurrency"),peg=g("defaultKeyStatistics","pegRatio"),fpe=g("summaryDetail","forwardPE"),e0=n("0y","earningsEstimate"),e1=n("+1y","earningsEstimate"),n1=n("+1y","earningsEstimate","numberOfAnalysts"),fin=e.get("+1y",{}).get("endDate"),r90=n("+1y","epsTrend","90daysAgo"),rc=n("+1y","epsTrend","current"),s1=n("+1y","revenueEstimate","growth"),dette=g("financialData","totalDebt"),cash=g("financialData","totalCash"),ebitda=g("financialData","ebitda"),fcf=g("financialData","freeCashflow"))
        except Exception as x: err=str(x)[:60];time.sleep(1)
    return dict(t=t,err=err)
with ThreadPoolExecutor(4) as p: R=list(p.map(f,T))
json.dump(R,open(sys.argv[2],'w'));E=[x for x in R if 'err' in x];print("erreurs",len(E),E[:4]);R=[x for x in R if 'err' not in x];print(len(R),'actions')
