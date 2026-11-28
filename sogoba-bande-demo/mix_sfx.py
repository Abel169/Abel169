"""Builds the pro SFX track for the showreel from ElevenLabs sound effects in sfx/."""
import numpy as np, sys
from scipy.io import wavfile
SR=44100; DUR=15.0; N=int(DUR*SR); out=np.zeros((N,2))
def load(n,maxlen=None):
    sr,a=wavfile.read(f'sfx/{n}.wav'); a=a.astype(float)/32768
    if maxlen: a=a[:int(maxlen*SR)]; f=int(.08*SR); a[-f:]*=np.linspace(1,0,f)[:,None]
    return a/np.max(np.abs(a))
S={'scroll':load('scroll'),'stop':load('stop',1.7),'whoosh':load('whoosh'),'click':load('click'),'logo':load('logo')}
PK={'scroll':0,'stop':.293,'whoosh':.139,'click':.103,'logo':.826}   # peak offset in each file
def put(n,t_peak,g):
    a=S[n]; i=int((t_peak-PK[n])*SR)
    if i<0: a=a[-i:]; i=0
    a=a[:N-i]; out[i:i+len(a)]+=a*g
put('scroll',0.0,.55)
put('stop',1.2,.95)
put('whoosh',1.95,.7); put('whoosh',3.1,.45)
for k in range(1,6): put('click',3.3+k*1.2,.5)          # clip changes
for t in (3.6,4.9,6.2,7.5): put('click',t+.15,.32)      # floating UI cards
put('whoosh',10.45,.55)
for i in range(4): put('click',10.7+.15+i*.22+.12,.45)   # checklist ticks
put('click',11.95,.6)                                     # "Tout est prêt."
put('whoosh',12.35,.4)
put('logo',12.6,.85)
for t in (13.75,13.95): put('click',t,.35)               # contact chips
out=np.tanh(out*1.1)/np.tanh(1.1); out=out/np.max(np.abs(out))*.89
wavfile.write(sys.argv[1],SR,(out*32767).astype(np.int16)); print('ok')
