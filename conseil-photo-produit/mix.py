"""Voix off Dahlia + effets sonores pro réutilisés pour le conseil photo produit."""
import json, numpy as np, sys
from scipy.io import wavfile
SR=44100; DUR=37.5; N=int(DUR*SR); O=0.3
W=json.loads(open('assets/words.js').read()[len('window.WORDS='):-1]); W=[w for w in W if w['t'] not in ('?','!',':')]
T=lambda i:W[i]['s']+O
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
for i in [19,30,45,56,65,79]: put('whoosh',T(i)-.12,.55)
put('scroll',O+.1,.3)
put('stop',T(5)+.05,.35)
for i in [25,27,28,35,39,44,51,60,73]: put('click',T(i),.3)
put('whoosh',T(41),.35); put('whoosh',T(46),.4); put('scroll',T(68),.25)
put('click',T(79)+.02,.9); put('stop',T(79)+.06,.35)
for i in [83,84]: put('click',T(i)+.05,.35)
put('logo',T(86)+.2,.7)
sr,v=wavfile.read(sys.argv[1]); v=v.astype(float)/32768
if v.ndim==1: v=np.stack([v,v],1)
v=v[:N]; v=np.pad(v,((0,N-len(v)),(0,0)))
mix=v+fx*0.2; mix=mix/np.max(np.abs(mix))*.89
wavfile.write(sys.argv[2],SR,(mix*32767).astype(np.int16)); print('ok')
