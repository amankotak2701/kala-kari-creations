import numpy as np,soundfile as sf,subprocess,re
sr=44100
def load(p):
  a,s=sf.read(p);assert s==sr;return a if a.ndim==2 else np.stack([a,a],1)
def lufs(a):
  sf.write('bs/_t.wav',a,sr);o=subprocess.run(['ffmpeg','-hide_banner','-i','bs/_t.wav','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr
  return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',o)[-1])
def norm(a,target=-18):return a*10**((target-lufs(a))/20)
def xjoin(parts,X):
  out=parts[0]
  for p in parts[1:]:
    n=int(X*sr);w=np.linspace(0,1,n)[:,None];fo=np.cos(w*np.pi/2);fi=np.sin(w*np.pi/2)
    out=np.concatenate([out[:-n],out[-n:]*fo+p[:n]*fi,p[n:]])
  return out
tr=load('bs/src.wav');tr=norm(tr)
loop=lambda k:xjoin([tr]*k,4.0)
mb=lambda n:norm(load(f'hr/mb_{n}.wav'))
secs=[('bs0',loop(4)),('bsmb0',mb('brahms')),('bs1',loop(4)),('bsmb1',mb('twinkle')),('bs0',loop(4))]
X=6.0;starts=[];out=None;t=0
for i,(m,a) in enumerate(secs):
  if out is None:out=a;starts.append(0.0)
  else:starts.append(len(out)/sr-X);out=xjoin([out,a],X)
n=int(2*sr);out[:n]*=np.linspace(0,1,n)[:,None]
n=int(8*sr);out[-n:]*=np.cos(np.linspace(0,1,n)*np.pi/2)[:,None]
sf.write('bs/full.wav',out,sr)
T=len(out)/sr;print('total',T,T/60)
open('bs/sections.txt','w').write('\n'.join(f'{m} {s:.3f}' for (m,_),s in zip(secs,starts))+f'\nEND {T:.3f}\n')
print(open('bs/sections.txt').read())
