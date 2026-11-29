"""Voice (Bakumba) + discreet pro SFX (reused) for the Toguna explainer."""
import numpy as np, sys
from scipy.io import wavfile
SR=44100; DUR=57.0; N=int(DUR*SR); O=0.3
def load(p):
    sr,a=wavfile.read(p); a=a.astype(float)/32768
    if a.ndim==1: a=np.stack([a,a],1)
    return a/np.max(np.abs(a))
S={n:load(f'assets/{n}.wav') for n in ['whoosh','click','logo']}; PK={'whoosh':.139,'click':.103,'logo':.826}
fx=np.zeros((N,2))
def put(n,tp,g):
    a=S[n]; i=int((tp-PK[n])*SR)
    if i<0: a=a[-i:]; i=0
    a=a[:N-i]; fx[i:i+len(a)]+=a*g
for t in [5.05, 9.05, 11.76, 19.51, 25.03, 29.55, 33.87, 39.34, 46.7, 52.65]: put('whoosh',t-.15+O,.45)
for t in [11.76, 19.51, 29.55, 39.34, 46.7]:
    for k in range(3): put('click',t+O+.15+k*.12,.3)
pass
put('logo',52.65+.3+O,.6)
sr,v=wavfile.read(sys.argv[1]); v=v.astype(float)/32768
if v.ndim==1: v=np.stack([v,v],1)
v=v[:N]; v=np.pad(v,((0,N-len(v)),(0,0)))
mix=v+fx*0.2; mix=mix/np.max(np.abs(mix))*.89
wavfile.write(sys.argv[2],SR,(mix*32767).astype(np.int16)); print('ok')
