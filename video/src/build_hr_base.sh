# Rebuild hr.html (the 1920x1080 base page used by build_bs/gl/ay/xl/hn.sh) from anim.html + nini_scenes.js + jbthumb_extra.js + hr_frame.js
python3 - <<'PY'
s=open('anim.html').read().replace('const W=1080,H=1920','const W=1920,H=1080').replace('<canvas id="c" width="1080" height="1920">','<canvas id="c" width="1920" height="1080">')
L=s.rstrip('\n').split('\n');assert L[-1]=='</script></body></html>'
open('hr.html','w').write('\n'.join(L[:-1])+'\n'+''.join(open(f).read()+'\n' for f in ['nini_scenes.js','jbthumb_extra.js','hr_frame.js'])+'</script></body></html>\n')
PY
