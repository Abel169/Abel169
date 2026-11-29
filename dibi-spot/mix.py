"""Voix (Tony) + effets sonores pro réutilisés pour le spot Festival du Dibi."""
import json, numpy as np, sys
from scipy.io import wavfile
SR=44100; DUR=29; N=int(DUR*SR); O=0.3
W=json.loads(open('assets/words.js').read()[len('window.WORDS='):-1]); W=[w for w in W if w['t'] not in ('?','!',':')]
T=lambda i:W[i]['s']+O
def load(p):
    sr,a=wavfile.read(p); a=a.astype(float)/32768
    if a.ndim==1: a=np.stack([a,a],1)
    return a/np.max(np.abs(a))
S={n:load(f'assets/{n}.wav') for n in ['whoosh','click','logo','stop']}
PK={k:np.argmax(np.abs(v[:,0]))/SR for k,v in S.items()}
fx=np.zeros((N,2))
def put(n,tp,g):
    a=S[n]; i=int((tp-PK[n])*SR)
    if i<0: a=a[-i:]; i=0
    a=a[:N-i]; fx[i:i+len(a)]+=a*g
for i in [5,14,22,31,36,49,54,60]: put('whoosh',T(i)-.15,.5)
for i in [5,12,35,53]: put('stop',T(i)+(.25 if i==5 else 0),.6)
for i in [23,26,55,56,58,59,37,40,42]: put('click',T(i),.4)
put('logo',T(60)+.4,.7)
sr,v=wavfile.read(sys.argv[1]); v=v.astype(float)/32768
if v.ndim==1: v=np.stack([v,v],1)
v=v[:N]; v=np.pad(v,((0,N-len(v)),(0,0)))
mix=v+fx*0.24; mix=mix/np.max(np.abs(mix))*.89
wavfile.write(sys.argv[2],SR,(mix*32767).astype(np.int16)); print('ok')
