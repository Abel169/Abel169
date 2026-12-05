"""Voix off Tony + effets sonores pro réutilisés pour le spot final Djinè Sokala (musique ajoutée par Abel)."""
import numpy as np, sys
from scipy.io import wavfile
SR=44100; DUR=31; N=int(DUR*SR); O=0.3
WT=[float(x) for x in open('assets/words.js').read().split('[')[1].split(']')[0].split(',')]
T=lambda i:WT[i]+O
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
for i in [4,14,32,48,60,65]: put('whoosh',T(i)-.1,.6)
put('stop',T(3)+.05,.5); put('logo',T(4)+.3,.6); put('logo',T(65)+.2,.75)
for i in [15,21,27,34,37,38,41,43,45,49,54,61,62,63,64]: put('click',T(i),.35)
sr,v=wavfile.read(sys.argv[1]); v=v.astype(float)/32768
if v.ndim==1: v=np.stack([v,v],1)
v=v[:N]; v=np.pad(v,((0,N-len(v)),(0,0)))
mix=v+fx*0.22; mix=mix/np.max(np.abs(mix))*.89
wavfile.write(sys.argv[2],SR,(mix*32767).astype(np.int16)); print('ok')
