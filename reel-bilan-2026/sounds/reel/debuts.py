"""Essais de compteur sur la chute de l'or (0,6 -> 2,35 s). python3 debuts.py DOSSIER_SONS"""
import subprocess,sys,numpy as np
from scipy.signal import butter,sosfilt
SR=48000;N=int(6.6*SR);S=sys.argv[1]
def ld(f,v=0): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f]+(['-af','pan=stereo|c0=c0|c1=c0'] if v else [])+['-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).astype(float)
rm=lambda x:np.sqrt((x[:len(x)//480*480].reshape(-1,480,2)**2).mean((1,2)))
v=ld('assets/voix.mp3',1)[:N]
def put(b,f,a,z,t,db,pitch=1,lp=None,peak=False):
    x=ld(f'{S}/{f}.mp3')[int(a*SR):int(z*SR)]
    if pitch!=1: j=np.arange(0,len(x)-1,pitch);x=np.stack([np.interp(j,np.arange(len(x)),x[:,c]) for c in(0,1)],1)
    if lp: x=sosfilt(butter(2,lp,fs=SR,output='sos'),x,axis=0)
    e=rm(x);x=x*10**(db/20)/e.max();x[:96]*=np.linspace(0,1,96)[:,None];x[-2400:]*=np.linspace(1,0,2400)[:,None]
    i=int(t*SR)-(e.argmax()*480 if peak else 0);b[i:i+len(x)]+=x
for k,a in {'4-compteur-rouleaux':('rouleaux',2.95,5.29,.592,-31,1.25,7000),'5-compteur-doux':('score',0,1.79,.6,-33,1,5000)}.items():
    b=np.zeros((N,2));put(b,*a);w=rm(b[:int(2.8*SR)]);put(b,'swish',.15,1.3,2.95,-30,peak=True);m=v+b;m[-9600:]*=np.linspace(1,0,9600)[:,None]
    subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-b:a','256k',f'bilan-2026-debut-{k}.mp3'],input=m.astype(np.float32).tobytes(),check=True)
    h=w>w.max()*.4;on=np.flatnonzero(h[1:]&~h[:-1])+1;print(k,len(on),'clics',(on/100).round(2).tolist(),'max dB',round(20*np.log10(w.max()),1))
