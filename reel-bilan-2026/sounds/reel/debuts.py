import subprocess,numpy as np
SR=48000;T=6.6;N=int(T*SR);R='/home/user/financedata-proxy/reel-bilan-2026/'
def ld(f,v=0): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f]+(['-af','pan=stereo|c0=c0|c1=c0'] if v else [])+['-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2).astype(float)
rm=lambda x:np.sqrt((x[:len(x)//480*480].reshape(-1,480,2)**2).mean((1,2)))
for n in('scratch','erreur'):
    x=ld(f'ep8/{n}.mp3');e=20*np.log10(rm(x)+1e-6);print(n,round(len(x)/SR,2),' '.join(str(int(-v)) for v in e[::3]))
v=ld(R+'assets/voix.mp3',1)[:N]
def put(b,f,a,z,t,db,anchor='peak'):
    x=ld(f'ep8/{f}.mp3')[int(a*SR):int(z*SR)];e=rm(x);x=x*10**(db/20)/e.max();g=min(len(x)//3,int(.1*SR));x[:96]*=np.linspace(0,1,96)[:,None];x[-g:]*=np.linspace(1,0,g)[:,None]
    i=int(t*SR)-(e.argmax()*480 if anchor=='peak' else 0);s=max(0,-i);x=x[s:];i=max(0,i);b[i:i+len(x)]+=x[:N-i]
for k,(f,a,z,t,db,an) in {'1-whoosh':('zoom',.3,1.7,.85,-27,'peak'),'2-scratch':('scratch',0,2,.6,-29,'start'),'3-erreur':('erreur',0,1.2,1.08,-31,'start')}.items():
    b=np.zeros((N,2));put(b,f,a,z,t,db,an);put(b,'swish',.15,1.3,2.95,-30);m=v+b;m[-9600:]*=np.linspace(1,0,9600)[:,None]
    subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-b:a','256k',f'{R}bilan-2026-debut-{k}.mp3'],input=m.astype(np.float32).tobytes(),check=True)
    q=b[:int(2.6*SR)];w=rm(q);p=w.argmax()/100;print(k,'max',round(20*np.log10(w.max()),1),'a',p,'s | duree audible',round((w>10**(-50/20)).sum()/100,2),'s | crete mix',round(abs(m).max(),2))
