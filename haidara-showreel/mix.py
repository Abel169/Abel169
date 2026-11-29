"""Effets sonores pro réutilisés, calés sur les coupes du showreel Haïdara (pas de voix ; musique ajoutée par Abel)."""
import numpy as np, sys
from scipy.io import wavfile
SR=44100; DUR=30; N=int(DUR*SR)
def load(p):
    sr,a=wavfile.read(p); a=a.astype(float)/32768
    if a.ndim==1: a=np.stack([a,a],1)
    return a/np.max(np.abs(a))
S={n:load(f'assets/{n}.wav') for n in ['whoosh','click','logo','stop','scroll']}
PK={k:np.argmax(np.abs(v[:,0]))/SR for k,v in S.items()}
fx=np.zeros((N,2))
def put(n,tp,g):
    a=S[n]; i=int((tp-PK[n])*SR)
    if i<0: a=a[-i:]; i=0
    a=a[:N-i]; fx[i:i+len(a)]+=a*g
for c in [2.7,5.4,9.3,19.6,23.4,26.0]: put('whoosh',c,.8)
for a in [.25,.85]: put('stop',a+.22,.75)
put('scroll',1.0,.25)
for k in range(5): put('whoosh',10+k*1.9-.05,.45); put('click',10+k*1.9+1.15,.55)
for k in range(3): put('click',19.6+.6+k*.75+.8,.5)
for k in range(3): put('click',23.4+.35+k*.5+.2,.45)
put('logo',26.1,.9); put('click',27.0,.5)
mix=fx/np.max(np.abs(fx))*.89
wavfile.write(sys.argv[1],SR,(mix*32767).astype(np.int16)); print('ok')
