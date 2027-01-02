"""Recolle les « % », « ? » et milliers perdus par la coupe des pauses : mots.js + voix.txt -> assets/vo-words.js"""
import json,re
w=json.loads(re.search(r'\[.*\]',open('audio/mots.js').read(),re.S)[0]);T=open('audio/voix.txt').read().replace('« ','').replace(' »','').split();i=0;out=[]
for t in T:
    if re.match(r'^[%?][.,]?$',t): out[-1]['w']+=' '+t;out[-1]['e']=round(max(out[-1]['e'],w[i]['s']-.1),2) if t[0]=='%' else out[-1]['e'];continue
    assert w[i]['w']==t,(t,w[i])
    if re.match(r'^000[.,]?$',t): out[-1]['w']+='\u00a0'+t;out[-1]['e']=w[i]['e']
    elif re.match(r'^millions[.,]?$',t): out[-1]['w']+='\u00a0'+t;out[-1]['e']=w[i]['e']
    else: out.append(dict(w[i]))
    i+=1
assert i==len(w);open('assets/vo-words.js','w').write('window.VO={words:'+json.dumps(out,ensure_ascii=False)+'};\n')
print([(o['w'],o['s'],o['e']) for o in out if re.search(r'\d',o['w'])])
