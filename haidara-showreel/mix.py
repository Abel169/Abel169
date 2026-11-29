"""Voix off Tony découpée phrase par phrase et posée sur chaque scène + effets sonores pro réutilisés."""
import json, numpy as np, sys
from scipy.io import wavfile
SR=44100; DUR=30; N=int(DUR*SR)
CUT=[0,2.5,6.55,10.45,17.4,22.5,25.2]
LAG=[.3,.1,.15,.55,.15,.15,.15]   # retard de chaque phrase après sa coupe
def load(p):
    sr,a=wavfile.read(p); a=a.astype(float)/32768
    if a.ndim==1: a=np.stack([a,a],1)
    return a
W=json.loads(open('assets/words.js').read()[len('window.WORDS='):-1])
# phrases = découpage sur ! . en fin de mot
sent=[];cur=[]
for w in W:
    cur.append(w)
    if w['t'].endswith(('!','.')) : sent.append(cur);cur=[]
assert len(sent)==7,len(sent)
V=load(sys.argv[1]); voice=np.zeros((N,2))
for k,sn in enumerate(sent):
    a=max(0,sn[0]['s']-.06); b=sn[-1]['e']+.12; seg=V[int(a*SR):int(b*SR)]
    i=int((CUT[k]+LAG[k])*SR); seg=seg[:N-i]; voice[i:i+len(seg)]+=seg
    print(k,round(CUT[k]+LAG[k],2),'->',round(CUT[k]+LAG[k]+b-a,2))
S={n:load(f'assets/{n}.wav') for n in ['whoosh','click','logo','stop','scroll']}; S={k:v/np.max(np.abs(v)) for k,v in S.items()}
PK={k:np.argmax(np.abs(v[:,0]))/SR for k,v in S.items()}
fx=np.zeros((N,2))
def put(n,tp,g):
    a=S[n]; i=int((tp-PK[n])*SR)
    if i<0: a=a[-i:]; i=0
    a=a[:N-i]; fx[i:i+len(a)]+=a*g
for c in CUT[1:]: put('whoosh',c,.8)
for a in [.4,1.15]: put('stop',a+.22,.7)
put('scroll',1.3,.2)
for k in range(4): put('whoosh',10.95+k*1.6-.05,.4); put('click',10.95+k*1.6+1.15,.5)
for k in range(3): put('click',17.4+.05+[.83,2.24,3.72][k]+.8,.45)
for k in range(3): put('click',22.5+.35+k*.5+.2,.4)
put('logo',25.3,.8)
mix=voice+fx*0.22; mix=mix/np.max(np.abs(mix))*.89
wavfile.write(sys.argv[2],SR,(mix*32767).astype(np.int16)); print('ok')
