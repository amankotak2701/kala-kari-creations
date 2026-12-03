import numpy as np,soundfile as sf
sr=44100;T=90.0;n=int(T*sr);L=np.zeros(n);R=np.zeros(n);rng=np.random.default_rng(7)
def mf(m):return 440*2**((m-69)/12)
def add(sig,t0,pan=0.0,gain=1.0):
  i=int(t0*sr);j=min(n,i+len(sig));s=sig[:j-i]*gain;L[i:j]+=s*np.sqrt((1-pan)/2);R[i:j]+=s*np.sqrt((1+pan)/2)
def pad_note(m,dur):
  t=np.arange(int(dur*sr))/sr;f=mf(m);x=np.zeros_like(t)
  for k,(h,a) in enumerate([(1,1),(2,.35),(3,.15),(4,.06)]):
    x+=a*np.sin(2*np.pi*f*h*t+0.002*np.sin(2*np.pi*5*t))+a*.6*np.sin(2*np.pi*f*h*1.003*t)
  env=np.minimum(1,t/1.2)*np.minimum(1,(dur-t)/1.2);return x*env
def bell(m,dur=1.6):
  t=np.arange(int(dur*sr))/sr;f=mf(m);x=np.sin(2*np.pi*f*t)+.4*np.sin(2*np.pi*f*2.76*t)*np.exp(-t*6)+.25*np.sin(2*np.pi*f*5.4*t)*np.exp(-t*9)
  return x*np.exp(-t*3.2)*np.minimum(1,t/.004)
def pluck(m,dur=.9):
  N=int(dur*sr);p=int(sr/mf(m));buf=rng.uniform(-1,1,p);out=np.zeros(N)
  for i in range(N):out[i]=buf[i%p];buf[i%p]=.497*(buf[i%p]+buf[(i+1)%p])
  return out*np.minimum(1,np.arange(N)/30)
def bass(m,dur):
  t=np.arange(int(dur*sr))/sr;f=mf(m);x=np.sin(2*np.pi*f*t)+.3*np.sin(2*np.pi*2*f*t);return x*np.exp(-t*1.8)*np.minimum(1,t/.01)
def shaker(dur=.08):
  t=np.arange(int(dur*sr))/sr;x=rng.normal(0,1,len(t));x=np.diff(np.r_[0,x]);return x*np.exp(-t*60)
# chord loop (each 4 slow beats of .828s = 3.312s): Dadd9, Bm7, Gmaj7/D, Asus2/D -> all over D pedal-friendly tones
P=.828;ph=.625
chords=[[50,57,62,64,66],[47,54,62,57,66],[43,55,62,59,66],[45,57,64,59,62]]
bassn=[38,35,31,33]
t=ph-4*P;k=0
while t<T:
  c=chords[k%4];dur=4*P+1.0
  for m in c:add(pad_note(m+12,dur),max(0,t),pan=rng.uniform(-.4,.4),gain=.055)
  add(bass(bassn[k%4],2*P),max(0,t),gain=.16);add(bass(bassn[k%4]+7 if k%4!=2 else bassn[k%4]+12,2*P),max(0,t+2*P),gain=.12)
  # ukulele-like gentle arpeggio, pentatonic chord tones
  arp=[m for m in sorted(c) if (m%12) in (2,4,6,9,11)]
  for i in range(8):
    tt=t+i*P/2
    if tt>=0:add(pluck(arp[i%len(arp)]+12,.8),tt,pan=-.3,gain=.10)
  t+=4*P;k+=1
# music-box sparkles on pentatonic D E F# A B, sparse
pent=[74,76,78,81,83,86,88,90]
t=ph
while t<T:
  if rng.random()<.45:add(bell(int(rng.choice(pent))),t,pan=.35,gain=.07)
  t+=P
# soft pulse: shaker on .414 offbeats and soft tap on .828
t=ph
while t<T:
  add(shaker(),t+P/2,pan=.2,gain=.05);add(shaker(.05),t,pan=-.2,gain=.03);t+=P
mix=np.stack([L,R],1);mix/=np.abs(mix).max()*1.25
sf.write('bb/backing.wav',mix,sr)
print('ok',mix.shape)
