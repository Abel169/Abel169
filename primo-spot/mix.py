"""Voice (Bakumba) + reused pro SFX for the PRIMO teaser."""
import numpy as np, sys
from scipy.io import wavfile
SR=44100; DUR=25.6; N=int(DUR*SR); O=0.3; W=lambda t:t+O
def load(p):
    sr,a=wavfile.read(p); a=a.astype(float)/32768
    if a.ndim==1: a=np.stack([a,a],1)
    return a
S={n:load(f'sfx/{n}.wav') for n in ['whoosh','click','logo']}; S={k:v/np.max(np.abs(v)) for k,v in S.items()}
PK={'whoosh':.139,'click':.103,'logo':.826}
fx=np.zeros((N,2))
def put(n,tp,g):
    a=S[n]; i=int((tp-PK[n])*SR)
    if i<0: a=a[-i:]; i=0
    a=a[:N-i]; fx[i:i+len(a)]+=a*g
for t in [W(3.1),W(5.75),W(7.7),W(12.35),W(14.85),W(17.95)]: put('whoosh',t-.15,.55)
for t in [W(7.92)+.5,W(9.12)+.5,W(13.4),W(17.05)]: put('click',t,.5)
for t in [W(18.77),W(19.75),W(20.4),W(20.88)]: put('click',t,.35)
put('logo',W(21.75),.75)
sr,v=wavfile.read(sys.argv[1]); v=v.astype(float)/32768
if v.ndim==1: v=np.stack([v,v],1)
v=v[:N]; v=np.pad(v,((0,N-len(v)),(0,0)))
mix=v+fx*0.22
mix=mix/np.max(np.abs(mix))*.89
wavfile.write(sys.argv[2],SR,(mix*32767).astype(np.int16)); print('ok')
