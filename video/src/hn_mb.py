# Hindi Lullaby (1 hour): three ORIGINAL lori tunes in Bhupali-style pentatonic,
# bansuri-like flute + music box + soft tanpura drone. Usage: python hn_mb.py name seconds
import numpy as np,soundfile as sf,sys
sys.argv,_a=[sys.argv[0]],sys.argv
from mb import mf,tt,mbox,celesta,tr
sys.argv=_a;sr=44100;rng=np.random.default_rng(7)
def bansuri(m,d):
  dd=d+.5;t=tt(dd);f=mf(m);vib=1+.006*np.sin(2*np.pi*5.2*t)*np.clip((t-.35)/.4,0,1)
  ph=2*np.pi*np.cumsum(f*vib)/sr;x=np.sin(ph)+.18*np.sin(2*ph)+.06*np.sin(3*ph)
  n=rng.standard_normal(len(t));n=np.convolve(n,np.ones(6)/6,'same')*.05
  env=np.minimum(1,t/.09)*np.clip((dd-t)/.45,0,1)*(1-.15*t/dd);return (x+n)*env
def tanpura_note(m,d=3.2):
  t=tt(d);f=mf(m);x=sum((1/k**.9)*np.sin(2*np.pi*f*k*t)*(1+.5*np.sin(2*np.pi*(.3+.11*k)*t)) for k in range(1,12))
  return x*np.exp(-t*.9)*np.minimum(1,t/.01)/4
def hpiece(mel,bpb,sa,beat,total):
  L=np.zeros(int((total+8)*sr));R=np.zeros_like(L)
  def add(sig,t0,pan,g):
    i=int(t0*sr)
    if i>=len(L) or t0<0:return
    j=min(len(L),i+len(sig));s=sig[:j-i]*g;L[i:j]+=s*np.sqrt((1-pan)/2);R[i:j]+=s*np.sqrt((1+pan)/2)
  theme=sum(d for _,d in mel);tlen=theme*beat;t0=1.5;rep=0
  # tanpura: Pa Sa' Sa' Sa (low), cycling the whole piece
  tp=[sa-5,sa,sa,sa-12];k=0;tc=0.0
  while tc<total:add(tanpura_note(tp[k%4]+0),tc,(-.4,.1,.3,-.1)[k%4],.05);tc+=1.15;k+=1
  while t0+tlen<total-3:
    var=rep%4;pos=0
    for m,d in mel:
      tb=t0+pos*beat
      if var in (0,2):add(mbox(m+12+(12 if var==2 else 0)),tb,-.15,.28)
      if var==1:add(bansuri(m,d*beat),tb,.05,.20);add(mbox(m+24,2.),tb+beat*.5,.4,.05) if d>=2 else None
      if var==3:add(bansuri(m,d*beat),tb,-.05,.17);add(celesta(m+12),tb,.3,.10)
      if var==2 and d>=2:add(mbox(m+12,2.),tb+beat,.35,.08)   # soft echo
      pos+=d
    for b in range(int(round(theme/bpb))):add(mbox(sa-12,3.),t0+b*bpb*beat,0,.10 if var else .06)
    t0+=tlen;rep+=1
  mix=np.stack([L,R],1)[:int((t0+4)*sr)];rv=np.zeros_like(mix)
  for dl,gn in [(.029,.35),(.043,.3),(.067,.26),(.101,.22),(.157,.17),(.233,.12),(.31,.08)]:
    kk=int(dl*sr);rv[kk:]+=mix[:-kk]*gn
  mix=mix+.7*rv;n=len(mix);f=np.ones(n);fo=int(4*sr);f[-fo:]=np.linspace(1,0,fo);fi=int(1*sr);f[:fi]=np.linspace(0,1,fi)
  mix*=f[:,None];mix/=np.abs(mix).max()*1.15;return mix
HA=[(67,2),(69,1),(67,2),(64,1),(62,3),(60,3),(62,2),(64,1),(67,2),(64,1),(62,6),
    (64,2),(67,1),(69,2),(72,1),(69,3),(67,3),(64,2),(62,1),(64,2),(62,1),(60,6),
    (72,2),(74,1),(72,2),(69,1),(67,3),(69,3),(67,2),(64,1),(62,2),(64,1),(67,6),
    (69,2),(67,1),(64,2),(62,1),(64,3),(62,3),(60,2),(62,1),(64,2),(62,1),(60,6)]
HB=[(60,1),(62,1),(64,2),(67,2),(64,2),(62,1),(64,1),(62,1),(60,1),(57,4),
    (60,1),(62,1),(64,2),(69,2),(67,2),(64,1),(67,1),(64,1),(62,1),(64,4),
    (67,1),(69,1),(72,2),(69,2),(67,2),(64,1),(67,1),(69,1),(67,1),(64,4),
    (62,1),(64,1),(67,2),(64,2),(62,2),(60,1),(62,1),(57,1),(55,1),(60,4)]
HC=[(64,1),(67,1),(69,1),(67,3),(64,1),(62,1),(60,1),(62,3),(64,1),(67,1),(69,1),(72,2),(69,1),(67,6),
    (69,1),(72,1),(74,1),(72,3),(69,1),(67,1),(64,1),(67,3),(64,1),(62,1),(60,1),(62,2),(64,1),(60,6)]
HD=[(64,2),(66,1),(67,1),(69,2),(67,2),(66,1),(64,1),(62,1),(64,1),(60,4),
    (59,1),(62,1),(64,2),(66,2),(64,2),(62,1),(64,1),(66,1),(64,1),(62,4),
    (64,2),(66,1),(69,1),(71,2),(72,2),(71,1),(69,1),(66,1),(69,1),(67,4),
    (66,1),(64,1),(62,2),(64,2),(66,1),(64,1),(62,1),(59,1),(62,2),(60,4)]
HE=[(60,1),(62,1),(65,1),(67,3),(69,2),(67,1),(65,3),(62,3),(65,1),(67,1),(69,1),(72,3),(69,2),(67,1),(65,6),
    (67,1),(69,1),(72,1),(74,3),(72,2),(69,1),(67,3),(65,3),(62,1),(65,1),(67,1),(65,2),(62,1),(60,6)]
HF=[(64,3),(62,2),(60,1),(62,3),(64,3),(67,3),(69,2),(67,1),(64,6),
    (67,3),(69,2),(72,1),(69,3),(67,3),(64,3),(62,2),(64,1),(62,6),
    (64,3),(67,2),(69,1),(72,3),(74,3),(72,3),(69,2),(67,1),(64,6),
    (62,3),(64,2),(67,1),(64,3),(62,3),(60,3),(62,2),(64,1),(60,6)]
P={'hjhoola':(HF,3,60,.74),'hnadiya':(tr(HD,-2),4,58,.86),'hgudiya':(tr(HE,2),3,62,.66),'hchanda':(HA,3,60,.64),'hhaathi':(tr(HB,2),4,62,.8),'htaare':(tr(HC,-3),3,57,.68)}
if __name__=='__main__':
  nm=sys.argv[1];total=float(sys.argv[2]);mel,bpb,sa,beat=P[nm];mix=hpiece(mel,bpb,sa,beat,total)
  sf.write(f'mb_{nm}.wav',mix,sr);print(nm,round(len(mix)/sr,1))
