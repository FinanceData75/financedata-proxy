"""Plus gros achats d'initiés US depuis 30 jours (OpenInsider). Montants à vérifier : certains dépôts sont mal saisis (dates, prix aberrants)."""
import re,html,collections,subprocess
from concurrent.futures import ThreadPoolExecutor
from cours import _yahoo
s=subprocess.run(["curl","-s","-m","55","-A","Mozilla/5.0","http://openinsider.com/screener?s=&o=&pl=5&fd=30&td=0&xp=1&vl=500&sic1=-1&sicl=100&sich=9999&grp=0&sortcol=8&cnt=200&page=1"],capture_output=True,text=True,errors="ignore").stdout
m=re.search(r'<table[^>]*class="tinytable".*?</table>',s,re.S)[0]
A=collections.defaultdict(list);n=0
for r in re.findall(r'<tr.*?</tr>',m,re.S)[1:]:
    c=[re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>','',x))).strip() for x in re.findall(r'<td.*?</td>',r,re.S)]
    if len(c)<13: continue
    n+=1;t=c[3].split('>')[-1];q=int(re.sub(r'[^\d]','',c[9]) or 0);v=int(re.sub(r'[^\d]','',c[12]) or 0);A[t].append((c[2],c[4],c[5],c[6],float(re.sub(r'[^\d.]','',c[8])),q,v))
print(n,"lignes")
def px(t):
    try: d=_yahoo(t,"interval=1d&range=1mo");return [x for x in d["indicators"]["quote"][0]["close"] if x][-1]
    except Exception: return None
T=sorted(A,key=lambda t:-sum(x[6] for x in A[t]))[:32]
with ThreadPoolExecutor(8) as e: P=dict(zip(T,e.map(px,T)))
for t in T:
    L=A[t];q=sum(x[5] for x in L);v=sum(x[6] for x in L)
    print(t,L[0][1][:28],"%.1fM$"%(v/1e6),"prix moy %.2f"%(v/q),"cours",P[t] and round(P[t],2),"|",{(x[2][:22],x[3][:14]) for x in L},L[0][0],L[-1][0],len(L))
