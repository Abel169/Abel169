"""Voice (Bakumba) + discreet pro SFX (reused) for the Toguna explainer."""
import numpy as np, sys
from scipy.io import wavfile
SR=44100; DUR=84; N=int(DUR*SR); O=0.3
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
for t in [6.4, 11.12, 17.04, 24.96, 32.88, 39.68, 42.8, 52.24, 62.32, 73.12, 79.04]: put('whoosh',t-.15+O,.45)
for t in [11.12, 24.96, 42.8, 62.32, 73.12]:
    for k in range(3): put('click',t+O+.15+k*.12,.3)
pass
put('logo',79.04+.3+O,.6)
sr,v=wavfile.read(sys.argv[1]); v=v.astype(float)/32768
if v.ndim==1: v=np.stack([v,v],1)
v=v[:N]; v=np.pad(v,((0,N-len(v)),(0,0)))
mix=v+fx*0.2; mix=mix/np.max(np.abs(mix))*.89
wavfile.write(sys.argv[2],SR,(mix*32767).astype(np.int16)); print('ok')
