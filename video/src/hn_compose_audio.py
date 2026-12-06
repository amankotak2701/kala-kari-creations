# Hindi Lori 1 hour: Ninni Aa Gayi (dkfilms, Pixabay) twice + five original lori tunes (hn_mb.py)
import numpy as np,soundfile as sf,subprocess,re
sr=44100;HND=260.4
def load(p):
  a,s=sf.read(p);assert s==sr;return a if a.ndim==2 else np.stack([a,a],1)
def lufs(a):
  sf.write('hn/_t.wav',a,sr);o=subprocess.run(['ffmpeg','-hide_banner','-i','hn/_t.wav','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr
  return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',o)[-1])
def norm(a,target=-18):return a*10**((target-lufs(a))/20)
def xjoin(a,b,X):
  n=int(X*sr);w=np.linspace(0,1,n)[:,None];return np.concatenate([a[:-n],a[-n:]*np.cos(w*np.pi/2)+b[:n]*np.sin(w*np.pi/2),b[n:]])
song=load('hn/src.wav')[:int(round(HND*sr))];song=norm(song,-17)
n=int(.02*sr);song[:n]*=np.linspace(0,1,n)[:,None];song[-n:]*=np.linspace(1,0,n)[:,None]
blk=lambda k:np.concatenate([song]*k)
mb=lambda nm:norm(load(f'hn/mb_{nm}.wav'))
secs=[('hn0',blk(1)),('hnmb0',mb('hchanda')),('hnmb3',mb('hnadiya')),('hn1',blk(1)),('hnmb1',mb('hhaathi')),('hnmb4',mb('hgudiya')),('hnmb2',mb('htaare'))]
X=6.0;starts=[];out=None
for m,a in secs:
  if out is None:out=a;starts.append(0.0)
  else:starts.append(len(out)/sr-X);out=xjoin(out,a,X)
pk=np.abs(out).max()
if pk>.97:out*=.97/pk
sf.write('hn/full.wav',out,sr);T=len(out)/sr;print('total',T,T/60)
open('hn/sections.txt','w').write('\n'.join(f'{m} {s:.4f}' for (m,_),s in zip(secs,starts))+f'\nEND {T:.4f}\n');print(open('hn/sections.txt').read())
