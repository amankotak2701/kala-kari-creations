# Bouncy nursery-rhyme backing for Baa Baa Black Sheep (D major, 145 BPM),
# locked to the singer's original beat grid. Soft kick/clap/shaker, oom-pah
# bass + piano, ukulele strum, glockenspiel sparkles. Kept quiet under vocals.
import numpy as np,soundfile as sf
sr=44100;T=90.0;n=int(T*sr);L=np.zeros(n);R=np.zeros(n);rng=np.random.default_rng(3)
B=.4138;BAR=4*B;G0=4.226            # chord grid origin (bar line)
def mf(m):return 440*2**((m-69)/12)
def add(sig,t0,pan=0.,gain=1.):
  if t0<0 or int(t0*sr)>=n:return
  i=int(t0*sr);j=min(n,i+len(sig));s=sig[:j-i]*gain;L[i:j]+=s*np.sqrt((1-pan)/2);R[i:j]+=s*np.sqrt((1+pan)/2)
def tt(d):return np.arange(int(d*sr))/sr
def kick():
  t=tt(.25);f=55+90*np.exp(-t*40);return np.sin(2*np.pi*np.cumsum(f)/sr)*np.exp(-t*14)
def clap():
  t=tt(.18);x=rng.normal(0,1,len(t));x=np.diff(np.r_[0,x]);e=np.exp(-t*30)+.5*np.exp(-np.maximum(0,t-.012)*40)*(t>.012);return x*e*.5
def shaker():
  t=tt(.06);x=np.diff(np.r_[0,np.diff(np.r_[0,rng.normal(0,1,len(t))])]);return x*np.exp(-t*70)*.25
def bass(m,d=.38):
  t=tt(d);f=mf(m);x=np.sin(2*np.pi*f*t)+.35*np.sin(4*np.pi*f*t)+.1*np.sin(6*np.pi*f*t);return x*np.exp(-t*4)*np.minimum(1,t/.006)*np.minimum(1,(d-t)/.03)
def piano(m,d=.3):
  t=tt(d);f=mf(m);x=sum(a*np.sin(2*np.pi*f*h*t)*np.exp(-t*(5+h*3)) for h,a in [(1,1),(2,.5),(3,.25),(4,.12)]);return x*np.minimum(1,t/.003)*np.minimum(1,(d-t)/.04)
def uke(m,d=.6):
  N=int(d*sr);p=max(2,int(sr/mf(m)));buf=rng.uniform(-1,1,p);out=np.zeros(N)
  for i in range(N):out[i]=buf[i%p];buf[i%p]=.496*(buf[i%p]+buf[(i+1)%p])
  return out*np.minimum(1,np.arange(N)/40)
def glock(m,d=1.2):
  t=tt(d);f=mf(m);return (np.sin(2*np.pi*f*t)+.25*np.sin(2*np.pi*f*2.76*t)*np.exp(-t*8))*np.exp(-t*3.5)*np.minimum(1,t/.002)
CH={'D':(50,[62,66,69]),'G':(43,[62,67,71]),'A':(45,[61,64,69]),'Bm':(47,[62,66,71]),'Em':(40,[64,67,71])}
VERSE=['D','G','D','A','D','G','D','A',('G','A'),'D']
BRIDGE=['A','D','Bm','D','G','A','D']
# bar list over the original 0..90s timeline (continuous grid: verses at bars 0,17,34; bridge at 44)
bars={}
for v0 in (0,17,34):
  for i,c in enumerate(VERSE):bars[v0+i]=c
for i,c in enumerate(BRIDGE):bars[44+i]=c
kmin=int(np.floor(-G0/BAR));kmax=int((T-G0)/BAR)+1
end_t=G0+51*BAR   # final D chord bar end (~88.6)
for k in range(kmin,kmax):
  t0=G0+k*BAR;c=bars.get(k,'D')
  if t0>end_t:break
  halves=c if isinstance(c,tuple) else (c,c)
  last=(k==50)
  for b in range(4):
    tb=t0+b*B;ch=halves[b//2];root,tri=CH[ch]
    if last and b>0:continue
    # drums
    if b in (0,2):add(kick(),tb,gain=.55)
    if b in (1,3):add(clap(),tb,pan=.1,gain=.30)
    add(shaker(),tb+B/2,pan=.35,gain=.35);add(shaker(),tb,pan=.35,gain=.18)
    # oom-pah: bass on beat (root / fifth), piano chord on the off-beat
    add(bass(root if b%2==0 else root+7),tb,gain=.42)
    if not last:
      for m in tri:add(piano(m+12,.22),tb+B/2,pan=-.25,gain=.11)
  # ukulele strum on beat 1 and 3 (down-up feel)
  for b,(gn,dl) in enumerate([(.10,0),(.07,2)]):
    ch=halves[0] if dl==0 else halves[1];root,tri=CH[ch]
    for i,m in enumerate(sorted(tri+[tri[0]+12])):add(uke(m,.7),t0+dl*B+i*.012,pan=.3,gain=gn)
    if last:break
  # glockenspiel twinkle on the last beat of every 2nd bar (line ends)
  if k%2==1 and not last:
    root,tri=CH[halves[1]];add(glock(tri[2]+24),t0+3*B,pan=.4,gain=.10);add(glock(tri[1]+24),t0+3.5*B,pan=.4,gain=.07)
# final ding
add(glock(86,2.5),end_t-BAR,gain=.14)
mix=np.stack([L,R],1)
# gentle low-cut of rumble + normalize to -1 dBFS peak
mix/=np.abs(mix).max()*1.12
sf.write('bb/backing2.wav',mix,sr);print('ok',round(end_t,2))
