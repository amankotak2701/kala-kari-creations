# Hindi Lori v2: six ORIGINAL loris (hn_mb.py), no sung song, no title card. -18 LUFS, 6 s equal-power crossfades.
import numpy as np,soundfile as sf,subprocess,re,sys
D=sys.argv[1] if len(sys.argv)>1 else 'hn2';sr=44100
def load(p):
  a,s=sf.read(p);assert s==sr;return a if a.ndim==2 else np.stack([a,a],1)
def lufs(a):
  sf.write(f'{D}/_t.wav',a,sr);o=subprocess.run(['ffmpeg','-hide_banner','-i',f'{D}/_t.wav','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr
  return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',o)[-1])
def norm(a,target=-18):return a*10**((target-lufs(a))/20)
def xjoin(a,b,X):
  n=int(X*sr);w=np.linspace(0,1,n)[:,None];return np.concatenate([a[:-n],a[-n:]*np.cos(w*np.pi/2)+b[:n]*np.sin(w*np.pi/2),b[n:]])
secs=[('hv0','hjhoola'),('hv1','hchanda'),('hv2','hnadiya'),('hv3','hhaathi'),('hv4','hgudiya'),('hv5','htaare')]
X=6.0;starts=[];out=None
for m,nm in secs:
  a=norm(load(f'{D}/mb_{nm}.wav'))
  if out is None:out=a;starts.append(0.0)
  else:starts.append(len(out)/sr-X);out=xjoin(out,a,X)
pk=np.abs(out).max()
if pk>.97:out*=.97/pk
sf.write(f'{D}/full.wav',out,sr);T=len(out)/sr;print('total',T,T/60)
open(f'{D}/sections.txt','w').write('\n'.join(f'{m} {s:.4f}' for (m,_),s in zip(secs,starts))+f'\nEND {T:.4f}\n');print(open(f'{D}/sections.txt').read())
