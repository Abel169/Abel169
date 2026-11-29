"""Voice (Bakumba) + discreet pro SFX (reused) for the Toguna explainer."""
import numpy as np, sys
from scipy.io import wavfile
SR=44100; DUR=70.0; N=int(DUR*SR); O=0.3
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
for t in [5.1,10,13.7,20,24,33.9,43.6,49.55,57.2,65.3]: put('whoosh',t+O,.45)
for t in [13.7,24,33.9,43.6,49.55,57.2]:
    for k in range(3): put('click',t+O+.15+k*.12,.3)
for t in [52.1,53.6,56.0]: put('click',t+O,.45)
put('logo',65.6+O,.6)
sr,v=wavfile.read(sys.argv[1]); v=v.astype(float)/32768
if v.ndim==1: v=np.stack([v,v],1)
v=v[:N]; v=np.pad(v,((0,N-len(v)),(0,0)))
mix=v+fx*0.2; mix=mix/np.max(np.abs(mix))*.89
wavfile.write(sys.argv[2],SR,(mix*32767).astype(np.int16)); print('ok')
