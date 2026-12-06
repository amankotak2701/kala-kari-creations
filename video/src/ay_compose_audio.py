import numpy as np,soundfile as sf,subprocess,re
sr=44100;AYD=124.0333
def load(p):
  a,s=sf.read(p);assert s==sr;return a if a.ndim==2 else np.stack([a,a],1)
def lufs(a):
  sf.write('ay/_t.wav',a,sr);o=subprocess.run(['ffmpeg','-hide_banner','-i','ay/_t.wav','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr
  return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',o)[-1])
def norm(a,target=-17):return a*10**((target-lufs(a))/20)
def xjoin(a,b,X):
  n=int(X*sr);w=np.linspace(0,1,n)[:,None];return np.concatenate([a[:-n],a[-n:]*np.cos(w*np.pi/2)+b[:n]*np.sin(w*np.pi/2),b[n:]])
song=load('ay/src.wav')[:int(round(AYD*sr))];song=norm(song)
n=int(.02*sr);song[:n]*=np.linspace(0,1,n)[:,None];song[-n:]*=np.linspace(1,0,n)[:,None]
blk=lambda k:np.concatenate([song]*k)
mb=lambda nm:norm(load(f'hr/mb_{nm}.wav'))
secs=[('ay0',blk(7)),('aymb0',mb('sloth')),('ay1',blk(7)),('aymb1',mb('tide')),('ay0',blk(6))]
X=6.0;starts=[];out=None
for m,a in secs:
  if out is None:out=a;starts.append(0.0)
  else:starts.append(len(out)/sr-X);out=xjoin(out,a,X)
n=int(8*sr);out[-n:]*=np.cos(np.linspace(0,1,n)*np.pi/2)[:,None]
sf.write('ay/full.wav',out,sr);T=len(out)/sr;print('total',T,T/60)
open('ay/sections.txt','w').write('\n'.join(f'{m} {s:.4f}' for (m,_),s in zip(secs,starts))+f'\nEND {T:.4f}\n');print(open('ay/sections.txt').read())
