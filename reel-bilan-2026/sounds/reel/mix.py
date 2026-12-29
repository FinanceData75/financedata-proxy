"""Sound design « reel » du bilan 2026. python3 mix.py DOSSIER_SONS SORTIE  (sons Epidemic Sound, non versionnés)"""
import subprocess,sys,numpy as np
from scipy.signal import butter,sosfilt,sosfiltfilt
SR=48000;T=100.9;N=int(T*SR);S,OUT=sys.argv[1],sys.argv[2]
def load(f,ch=2):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ar',str(SR),'-f','f32le','-ac',str(ch)]+(['-af','pan=stereo|c0=c0|c1=c0'] if 'voix' in f else [])+['-'],capture_output=True,check=True).stdout,np.float32)
    return x.reshape(-1,ch).astype(float)
def filt(x,f,k): return sosfilt(butter(2,f,k,fs=SR,output='sos'),x,axis=0)
def rms(x,n=480): m=len(x)//n*n;return np.sqrt((x[:m].reshape(-1,n,2)**2).mean((1,2)))
raw={n:load(f'{S}/{n}.mp3') for n in 'swish whoosh-air whoosh-zoom whoosh-hit sub-drop sub-chute impact riser-clean riser-whoosh pop-verre pop-bulle glitch confirm pulse'.split()}
def cut(n,a,b): return raw[n][int(a*SR):int(b*SR)].copy()
V={'swish':[cut('swish',.15,1.3),cut('swish',3.0,3.75)],'air':[cut('whoosh-air',0,.85),cut('whoosh-air',.95,1.85),cut('whoosh-air',1.9,2.75),cut('whoosh-air',2.8,3.6)],
'zoom':[cut('whoosh-zoom',.3,1.7)],'hit':[cut('whoosh-hit',.12,1.3)],'drop':[cut('sub-drop',.1,1.0)],'chute':[cut('sub-chute',0,1.05)],'impact':[cut('impact',.05,2.6)],
'clean':[cut('riser-clean',0,4.2)],'rwhoosh':[cut('riser-whoosh',0,2.95)],'verre':[cut('pop-verre',0,.1)],'bulle':[cut('pop-bulle',0,.2)],'confirm':[cut('confirm',0,.5)],'glitch':[cut('glitch',0,.68),cut('glitch',1.17,1.9)]}
for k in('drop','chute'):            # harmoniques : l'impact s'entend aussi sur un haut-parleur de téléphone
    for i,x in enumerate(V[k]): x=x/abs(x).max(); V[k][i]=.6*x+.5*filt(np.tanh(4*x),110,'high')*.5
fx=np.zeros((N,2));cnt={};log=[]
def put(t,k,db,anchor='peak',pitch=1.0,length=None,lp=None):
    """place le son : son maximum (ou son début / sa fin) tombe sur t ; db = niveau RMS max"""
    i=cnt.get(k,0);cnt[k]=i+1;x=V[k][i%len(V[k])]
    if length: x=x[-int(length*SR):] if anchor=='end' else x[:int(length*SR)]
    if pitch!=1: j=np.arange(0,len(x)-1,pitch);x=np.stack([np.interp(j,np.arange(len(x)),x[:,c]) for c in(0,1)],1)
    x=x.copy()
    if lp: x=filt(x,lp,'low')
    e=rms(x);x*=10**(db/20)/e.max();f=min(int(.004*SR) if anchor!='end' else int(.35*len(x)),len(x)//2);g=min(int(.12*SR) if anchor!='end' else int(.02*SR),len(x)//2)
    x[:f]*=np.linspace(0,1,f)[:,None]**(2 if anchor=='end' else 1);x[-g:]*=np.linspace(1,0,g)[:,None]
    p={'peak':(e.argmax()+.5)*480,'start':0,'end':len(x)}[anchor];a=int(t*SR-p);s=max(0,-a);b=min(N,a+len(x))
    fx[a+s:b]+=x[s:s+b-a-s];log.append((t,k,db))
def ticks(a,b,db=-31):
    """compteur : petits ticks qui ralentissent à l'arrivée du chiffre"""
    t,n=a,0
    while t<b: put(t,'bulle',db-(n%2)*3,pitch=2.4,length=.09);n+=1;u=(t-a)/(b-a);t+=.07+.09*u**3
# aucun impact ni chute grave (retour utilisateur) ; seul le générique garde son impact doux
put(.6,'clean',-23,'end',length=.6);ticks(.75,2.3)                # l'or
put(2.95,'swish',-23);ticks(3.0,5.4)                              # Nvidia
put(16.7,'rwhoosh',-23,'end',length=1.6);put(16.74,'impact',-20)  # générique : adoré, ne pas toucher
put(20.0,'zoom',-23)                                              # début du récit : adoré, ne pas toucher
ticks(22.3,24.4)                                                  # l'argent, +64 %
put(28.75,'zoom',-24,pitch=.94)                                   # tout s'effondre : whoosh, puis silence de la pulsation
put(34.2,'zoom',-25,pitch=.88,lp=5000)                            # la guerre en Iran
put(58.14,'zoom',-24)                                             # en Asie
ticks(62.5,64.05)                                                 # la Corée, -48 %
put(68.62,'air',-26)                                              # la surprise vient de l'Europe
put(80.77,'air',-24)                                              # la leçon
put(96.75,'zoom',-25,pitch=.94)                                   # abonnement
put(99.93,'confirm',-21)                                          # clic
# --- pulsation : 100 bpm, coupée avant les moments forts
p=raw['pulse'][:int(19.2*SR)];bed=np.tile(p,(6,1))[:N];bed=filt(filt(bed,2200,'low'),70,'high');bed*=10**(-41/20)/np.sqrt((bed**2).mean())
g=np.ones(N)
for a,b in((28.55,29.47),(44.35,45.45),(77.7,80.77)): g[int(a*SR):int(b*SR)]=0
g=np.convolve(g,np.hanning(int(.12*SR))/np.hanning(int(.12*SR)).sum(),'same');g[:SR//2]*=np.linspace(0,1,SR//2);g[-SR:]*=np.linspace(1,0,SR);bed*=g[:,None]
# --- la voix reste intacte ; les effets s'effacent un peu dessous
v=load('assets/voix.mp3');v=np.vstack([v,np.zeros((max(0,N-len(v)),2))])[:N]
env=np.sqrt(sosfiltfilt(butter(2,6,'low',fs=SR,output='sos'),(v**2).mean(1)).clip(0));duck=1-.32*np.clip(env/10**(-22/20),0,1)
sfx=(fx+bed)*duck[:,None];m=v+sfx;pk=abs(m).max();print('crete',round(pk,3),'evenements',len(log))
if pk>.89:                          # on ne baisse que les effets, jamais la voix
    lim=np.minimum(1,((.89-abs(v))/np.maximum(abs(sfx),1e-9)).min(1).clip(0));lim=-np.convolve(-lim,np.ones(1)/1,'same')
    from scipy.ndimage import minimum_filter1d,uniform_filter1d
    lim=uniform_filter1d(minimum_filter1d(lim,960),480);sfx*=lim[:,None];m=v+sfx;print('apres limiteur',round(abs(m).max(),3))
def save(x,f): subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-c:a','pcm_s24le',f],input=x.astype(np.float32).tobytes(),check=True)
save(m,OUT+'/bilan-2026-audio-complet-v5.wav');save(sfx,OUT+'/bilan-2026-sound-design-seul-v5.wav')
db=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9)
for t,k,_ in log:
    if k in('clean','rwhoosh') or _<-30:continue
    a=max(0,int((t-.05)*SR));b=a+int(.25*SR);print(f'{t:6.2f} {k:8} fx {db(sfx[a:b]):.0f} voix {db(v[a:b]):.0f}',end=' | ')
print('\nfond',round(db((bed*duck[:,None])[SR:16*SR]),1),'voix',round(db(v),1))
