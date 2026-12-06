# Original music-box lullaby arrangements (public-domain tunes + two original tunes), fully synthesized.
import numpy as np,soundfile as sf,sys
sr=44100;rng=np.random.default_rng(1)
def mf(m):return 440*2**((m-69)/12)
def tt(d):return np.arange(int(d*sr))/sr
def mbox(m,d=3.0):
  t=tt(d);f=mf(m);x=np.sin(2*np.pi*f*t)+.35*np.sin(2*np.pi*2*f*t)*np.exp(-t*4)+.12*np.sin(2*np.pi*5.4*f*t)*np.exp(-t*9)
  return x*np.exp(-t*1.9)*np.minimum(1,t/.003)
def celesta(m,d=2.5):
  t=tt(d);f=mf(m);x=np.sin(2*np.pi*f*t)+.2*np.sin(2*np.pi*3*f*t)*np.exp(-t*6);return x*np.exp(-t*2.6)*np.minimum(1,t/.004)
def pad(ms,d):
  t=tt(d);x=np.zeros_like(t)
  for m in ms:f=mf(m);x+=np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*1.004*t)+.15*np.sin(2*np.pi*2*f*t)
  a=min(.8,d/3);return x*np.minimum(1,t/a)*np.minimum(1,(d-t)/a)/len(ms)
def bass(m,d):
  t=tt(d);return (np.sin(2*np.pi*mf(m)*t)+.2*np.sin(4*np.pi*mf(m)*t))*np.exp(-t*1.2)*np.minimum(1,t/.02)*np.minimum(1,(d-t)/.1)
CH={0:[0,4,7],5:[5,9,0],7:[7,11,2],9:[9,0,4],2:[2,5,9],4:[4,7,11]}  # degrees relative to key, as pitch classes
def harmonize(mel,beats_per_bar,key,pick=0):
  bars=[];pos=-pick;cur=[]
  for m,d in mel:
    cur.append((pos,m,d));pos+=d
  nb=int(np.ceil(pos/beats_per_bar));out=[]
  for b in range(nb):
    s0,s1=b*beats_per_bar,(b+1)*beats_per_bar;best=None
    for root,pcs in CH.items():
      sc=0
      for p,m,d in cur:
        ov=max(0,min(p+d,s1)-max(p,s0))
        if ov>0 and (m-key)%12 in pcs:sc+=ov*(1.3 if p>=s0 and p<s0+.01 else 1)
      sc+={0:.6,5:.4,7:.45}.get(root,0)
      if b==nb-1 and root==0:sc+=5
      if best is None or sc>best[0]:best=(sc,root)
    out.append(best[1])
  return out
def piece(mel,bpb,key,beat,total,pick=0,canon=None,name=''):
  L=np.zeros(int((total+6)*sr));R=np.zeros_like(L)
  def add(sig,t0,pan,g):
    i=int(t0*sr)
    if i>=len(L) or t0<0:return
    j=min(len(L),i+len(sig));s=sig[:j-i]*g;L[i:j]+=s*np.sqrt((1-pan)/2);R[i:j]+=s*np.sqrt((1+pan)/2)
  hu=2 if bpb==4 else 3;chords=harmonize(mel,hu,key,pick);theme=sum(d for _,d in mel);tlen=theme*beat;rep=0;t0=1.0+pick*beat
  while t0+tlen<total-2:
    var=rep%4;pos=0
    for m,d in mel:
      oct=12 if var==2 else 0
      add(mbox(m+12+oct),t0+pos*beat,-.15,.30)
      if var==1:add(celesta(m),t0+pos*beat+0.01,.3,.10)
      if var==3 and d>=1:add(celesta(m+24),t0+pos*beat,.35,.06)
      pos+=d
    if canon and var in (1,3):
      pos=canon
      for m,d in mel:
        if pos<theme:add(mbox(m+12),t0+pos*beat,.4,.18)
        pos+=d
    bar0=t0-pick*beat
    for b,r in enumerate(chords):
      tb=bar0+b*hu*beat;pcs=CH[r];root=key+r;ms=sorted([(key+12+((p-key)%12)) for p in [(key+x)%12 for x in []]]+[48+((key+p)%12) for p in pcs])
      add(pad([x+12 for x in ms],hu*beat+.6),tb,0,.07)
      if var!=0:add(bass(36+(root%12),hu*beat*.95),tb,0,.18)
      if var==1 and bpb==3:
        for k in (1,2):add(mbox(60+((key+pcs[k])%12),1.2),tb+k*beat,.25,.08)
    t0+=tlen+ (beat if pick else 0)*0;rep+=1
  end=t0;mix=np.stack([L,R],1)[:int((end+3)*sr)]
  # gentle reverb (multi-tap)
  rv=np.zeros_like(mix)
  for dl,g in [(.031,.35),(.047,.3),(.073,.25),(.11,.2),(.17,.15),(.23,.1)]:
    k=int(dl*sr);rv[k:]+=mix[:-k]*g
  mix=mix+.6*rv;n=len(mix);f=np.ones(n);fo=int(3*sr);f[-fo:]=np.linspace(1,0,fo);fi=int(.5*sr);f[:fi]=np.linspace(0,1,fi)
  mix*=f[:,None];mix/=np.abs(mix).max()*1.15;return mix
TW=[(60,1),(60,1),(67,1),(67,1),(69,1),(69,1),(67,2),(65,1),(65,1),(64,1),(64,1),(62,1),(62,1),(60,2),
    (67,1),(67,1),(65,1),(65,1),(64,1),(64,1),(62,2),(67,1),(67,1),(65,1),(65,1),(64,1),(64,1),(62,2),
    (60,1),(60,1),(67,1),(67,1),(69,1),(69,1),(67,2),(65,1),(65,1),(64,1),(64,1),(62,1),(62,1),(60,2)]
BR=[(64,.5),(64,.5),(67,2),(64,.5),(64,.5),(67,2),(64,.5),(67,.5),(72,1),(71,1.5),(69,.5),(69,1),(67,1),(62,.5),(64,.5),(65,1),(62,1),(62,.5),(64,.5),
    (65,2),(62,.5),(65,.5),(71,.5),(69,.5),(67,1),(71,1),(72,2),(60,.5),(60,.5),(72,2),(69,.5),(65,.5),(67,2),(64,.5),(60,.5),(65,1),(67,1),(69,1),
    (67,2),(60,.5),(60,.5),(72,2),(69,.5),(65,.5),(67,2),(65,.5),(64,.5),(62,1.5),(64,.5),(62,1),(60,3)]
FJ=[(60,1),(62,1),(64,1),(60,1)]*2+[(64,1),(65,1),(67,2)]*2+[(67,.5),(69,.5),(67,.5),(65,.5),(64,1),(60,1)]*2+[(60,1),(55,1),(60,2)]*2
MO=[(69,1),(67,1),(65,1),(60,2),(65,1),(64,1),(65,1),(67,1),(69,3),(70,1),(69,1),(67,1),(65,2),(62,1),(60,1),(62,1),(64,1),(65,3),
    (72,1),(70,1),(69,1),(67,2),(69,1),(70,1),(69,1),(67,1),(65,3),(67,1),(69,1),(70,1),(72,2),(69,1),(67,1),(64,1),(67,1),(65,3)]
SD=[(67,1),(71,1),(74,2),(72,1),(71,1),(69,2),(67,1),(69,1),(71,1),(72,1),(71,4),(71,1),(69,1),(67,2),(64,1),(66,1),(67,2),(69,1),(67,1),(66,1),(64,1),(67,4),
    (74,1),(72,1),(71,2),(72,1),(71,1),(69,2),(67,1),(66,1),(64,1),(66,1),(67,4)]
LC=[(64,2),(67,1),(69,2),(67,1),(64,2),(62,1),(60,3),(62,2),(64,1),(67,2),(64,1),(62,3),(62,3),
    (64,2),(67,1),(69,2),(72,1),(71,2),(69,1),(67,3),(69,2),(67,1),(64,2),(62,1),(64,2),(62,1),(60,3)]
SB=[(67,1),(64,1),(67,2),(69,1),(67,1),(64,2),(65,1),(64,1),(62,1),(60,1),(62,4),(67,1),(64,1),(67,2),(69,1),(72,1),(69,2),(67,1),(64,1),(62,1),(64,1),(60,4),
    (69,1),(69,1),(72,2),(67,1),(67,1),(64,2),(65,1),(64,1),(62,1),(65,1),(64,4),(67,1),(64,1),(67,2),(69,1),(67,1),(64,2),(62,1),(64,1),(65,1),(62,1),(60,4)]
FF=[(67,2),(64,1),(65,2),(62,1),(64,2),(60,1),(62,3),(64,2),(67,1),(69,2),(65,1),(67,3),(67,3),
    (69,2),(65,1),(67,2),(64,1),(65,2),(62,1),(64,3),(62,2),(64,1),(65,2),(59,1),(60,3),(60,3)]
OD=[(60,1),(64,1),(67,2),(69,1),(67,1),(64,2),(62,1),(64,1),(67,1),(64,1),(62,4),(60,1),(64,1),(67,2),(69,1),(72,1),(71,1),(69,1),(67,1),(64,1),(62,1),(64,1),(60,4),
    (64,1),(65,1),(67,2),(69,1),(67,1),(65,2),(64,1),(62,1),(60,1),(62,1),(64,4),(67,1),(69,1),(67,1),(64,1),(62,1),(64,1),(67,2),(64,1),(62,1),(62,1),(59,1),(60,4)]
SL=[(60,2),(64,1),(67,3),(65,2),(64,1),(62,3),(64,2),(65,1),(67,2),(69,1),(67,3),(64,3),
    (69,2),(67,1),(65,3),(64,2),(62,1),(60,3),(62,2),(64,1),(62,2),(59,1),(60,3),(60,3)]
TI=[(64,1),(62,1),(60,1),(62,1),(64,2),(67,2),(65,1),(64,1),(62,1),(64,1),(60,4),(64,1),(65,1),(67,1),(69,1),(67,2),(64,2),(65,1),(64,1),(62,1),(59,1),(62,4),
    (64,1),(62,1),(60,1),(62,1),(64,2),(69,2),(67,1),(65,1),(64,1),(62,1),(64,4),(65,1),(64,1),(62,1),(60,1),(62,2),(67,2),(64,1),(62,1),(62,1),(59,1),(60,4)]
P={'sloth':(SL,3,60,.7,0,None),'tide':(TI,4,60,.82,0,None),'firefly':(FF,3,60,.68,0,None),'ocean':(OD,4,60,.84,0,None),'cloud':(LC,3,60,.72,0,None),'boat':(SB,4,60,.82,0,None),'twinkle':(TW,4,60,.85,0,None),'brahms':(BR,3,60,.62,1,None),'jacques':(FJ,4,60,.8,0,8),'moon':(MO,3,65,.7,0,None),'dreams':(SD,4,67,.8,0,None)}
name=sys.argv[1];total=float(sys.argv[2]);mel,bpb,key,beat,pick,can=P[name]
mix=piece(mel,bpb,key,beat,total,pick,can,name);sf.write(f'mb_{name}.wav',mix,sr);print(name,round(len(mix)/sr,1))
