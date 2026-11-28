// ---- friendly Halloween helpers ----
function pumpkin(x,y,s,t,o={}){g.save();g.translate(x,y-(o.hop||0));g.scale(s,s);g.rotate(o.rot||0);
  if(o.glow)glow(0,-90,200,'rgba(251,191,36,.35)');
  [[-70,52,'#EA580C'],[70,52,'#EA580C'],[-35,60,'#F97316'],[35,60,'#F97316'],[0,64,'#FB923C']].forEach(([dx,rx,c])=>ell(dx,-90,rx,90,c));
  rr(-12,-200,24,40,8,'#166534');ell(28,-190,24,10,'#22C55E',-.4);
  const f=o.face??1;if(f){g.fillStyle=o.lit?'#FDE047':'#7C2D12';
    g.beginPath();g.moveTo(-52,-120);g.lineTo(-22,-120);g.lineTo(-37,-150);g.fill();g.beginPath();g.moveTo(22,-120);g.lineTo(52,-120);g.lineTo(37,-150);g.fill();
    g.beginPath();g.moveTo(-55,-80);g.quadraticCurveTo(0,-20,55,-80);g.quadraticCurveTo(0,-50,-55,-80);g.fill();rr(-14,-74,12,14,2,o.lit?'#EA580C':'#F97316');rr(6,-74,12,14,2,o.lit?'#EA580C':'#F97316')}
  g.restore()}
function ghost(x,y,s,t,o={}){g.save();g.translate(x,y+Math.sin(t*2.5+(o.k||0))*20);g.scale(s,s);g.globalAlpha=o.a??.95;
  g.fillStyle='#FFFFFF';g.beginPath();g.moveTo(-80,0);g.lineTo(-80,-110);g.arc(0,-110,80,Math.PI,0);g.lineTo(80,0);
  for(let k=0;k<4;k++){const xx=80-k*40;g.quadraticCurveTo(xx-20,20+Math.sin(t*6+k)*8,xx-40,0)}g.closePath();g.fill();
  const arm=Math.sin(t*5+(o.k||0))*.4;g.save();g.translate(-78,-80);g.rotate(-.6+(o.wave?arm:0));ell(-20,0,28,14,'#fff');g.restore();g.save();g.translate(78,-80);g.rotate(.6-(o.wave?arm:0));ell(20,0,28,14,'#fff');g.restore();
  ell(-26,-120,12,16,'#1F2937');ell(26,-120,12,16,'#1F2937');ell(-22,-126,4,4,'#fff');ell(30,-126,4,4,'#fff');ell(-44,-96,12,7,'rgba(244,114,182,.6)');ell(44,-96,12,7,'rgba(244,114,182,.6)');
  if(o.boo)ell(0,-82,14,18,'#1F2937');else{g.strokeStyle='#1F2937';g.lineWidth=5;g.beginPath();g.arc(0,-96,14,.2,Math.PI-.2);g.stroke()}
  g.restore()}
function bat(x,y,s,t,k=0){g.save();g.translate(x,y);g.scale(s,s);const f=Math.sin(t*16+k);
  g.fillStyle='#4C1D95';[-1,1].forEach(d=>{g.save();g.scale(d,1);g.rotate(f*.35);g.beginPath();g.moveTo(10,0);g.quadraticCurveTo(60,-60,110,-20);g.quadraticCurveTo(90,0,95,20);g.quadraticCurveTo(70,0,60,20);g.quadraticCurveTo(40,0,10,10);g.fill();g.restore()});
  ell(0,0,26,30,'#5B21B6');g.beginPath();g.moveTo(-18,-18);g.lineTo(-10,-46);g.lineTo(-2,-22);g.moveTo(18,-18);g.lineTo(10,-46);g.lineTo(2,-22);g.fill();
  ell(-9,-4,6,7,'#FDE047');ell(9,-4,6,7,'#FDE047');ell(-9,-4,3,4,'#1F2937');ell(9,-4,3,4,'#1F2937');g.fillStyle='#fff';g.beginPath();g.moveTo(-6,10);g.lineTo(-3,18);g.lineTo(0,10);g.moveTo(0,10);g.lineTo(3,18);g.lineTo(6,10);g.fill();g.restore()}
function witchHat(x,y,s,c='#4C1D95'){g.save();g.translate(x,y);g.scale(s,s);ell(0,0,90,20,c);g.fillStyle=c;g.beginPath();g.moveTo(-50,-6);g.quadraticCurveTo(-10,-90,10,-150);g.quadraticCurveTo(30,-120,50,-6);g.closePath();g.fill();rr(-50,-24,100,18,4,'#F97316');rr(-12,-28,24,24,4,'#FDE047');g.restore()}
function blackCat(x,y,s,t,o={}){const save=g.fillStyle;g.save();g.translate(x,y-(o.hop||0));g.scale(s*(o.dir||1),s);const C='#1F2937';
  g.save();g.translate(-80,-70);g.rotate(Math.sin(t*5)*.4);g.strokeStyle=C;g.lineWidth=18;g.lineCap='round';g.beginPath();g.moveTo(0,0);g.quadraticCurveTo(-60,-40,-40,-130);g.stroke();g.restore();
  ell(0,-60,85,52,C);rr(-60,-30,22,36,10,C);rr(36,-30,22,36,10,C);ell(70,-120,58,52,C);g.fillStyle=C;[[30,-160,40,-205,62,-165],[78,-165,104,-205,110,-150]].forEach(([a,b,c,d,e,f])=>{g.beginPath();g.moveTo(a,b);g.lineTo(c,d);g.lineTo(e,f);g.fill()});
  ell(50,-125,12,14,'#A3E635');ell(92,-125,12,14,'#A3E635');ell(50,-125,4,10,'#1F2937');ell(92,-125,4,10,'#1F2937');ell(72,-104,7,5,'#F472B6');
  g.strokeStyle='#9CA3AF';g.lineWidth=3;[-1,1].forEach(k=>{g.beginPath();g.moveTo(72+k*12,-100);g.lineTo(72+k*50,-108);g.moveTo(72+k*12,-96);g.lineTo(72+k*50,-92);g.stroke()});
  rr(20,-80,100,14,7,'#F97316');g.restore()}
function candyBucket(x,y,s,t){g.save();g.translate(x,y);g.scale(s,s);pumpkin(0,0,.55,t,{});g.strokeStyle='#1F2937';g.lineWidth=5;g.beginPath();g.arc(0,-90,62,Math.PI*1.1,Math.PI*1.9);g.stroke();
  [['#EF4444',-25],['#22C55E',0],['#3B82F6',25]].forEach(([c,dx])=>{ell(dx,-110,14,10,c)});g.restore()}
function candy(x,y,s,rot,c){g.save();g.translate(x,y);g.rotate(rot);g.scale(s,s);ell(0,0,26,18,c);g.fillStyle=c;g.beginPath();g.moveTo(-24,0);g.lineTo(-46,-16);g.lineTo(-46,16);g.fill();g.beginPath();g.moveTo(24,0);g.lineTo(46,-16);g.lineTo(46,16);g.fill();g.strokeStyle='rgba(255,255,255,.6)';g.lineWidth=4;g.beginPath();g.moveTo(-10,-14);g.lineTo(10,14);g.stroke();g.restore()}
function hauntedHouse(x,y,s,t){g.save();g.translate(x,y);g.scale(s,s);
  rr(-200,-300,400,300,10,'#6D28D9');g.fillStyle='#4C1D95';g.beginPath();g.moveTo(-240,-290);g.lineTo(0,-470);g.lineTo(240,-290);g.closePath();g.fill();
  rr(110,-500,70,200,6,'#5B21B6');g.fillStyle='#4C1D95';g.beginPath();g.moveTo(90,-490);g.lineTo(145,-580);g.lineTo(200,-490);g.fill();
  [[-130,-220],[50,-220],[-130,-120],[130,-400]].forEach(([wx,wy],i)=>{const on=(Math.floor(t*1.5)+i)%3;rr(wx,wy,80,70,8,on?'#FDE047':'#FBBF24');g.strokeStyle='#4C1D95';g.lineWidth=6;g.strokeRect(wx,wy,80,70)});
  rr(-40,-150,90,150,40,'#3B0764');ell(30,-75,7,7,'#FDE047');g.restore()}
function nightSkyH(t){const sk=g.createLinearGradient(0,0,0,H);sk.addColorStop(0,'#1E1B4B');sk.addColorStop(.7,'#6D28D9');sk.addColorStop(1,'#A855F7');g.fillStyle=sk;g.fillRect(0,0,W,H);
  for(let k=0;k<60;k++){g.globalAlpha=.4+.6*Math.abs(Math.sin(t*1.5+k));ell(rnd(k)*W,480+rnd(k+5)*900,2.5,2.5,'#fff')}g.globalAlpha=1;
  glow(820,880,260,'rgba(253,230,138,.35)');ell(820,880,110,110,'#FEF3C7');ell(780,850,18,14,'#FDE68A');ell(850,920,14,10,'#FDE68A');
  for(let k=0;k<3;k++)bat(((t*90+k*420)%1500)-200,1000+k*90+Math.sin(t*3+k)*40,.55,t,k);
  g.fillStyle='#3B0764';g.beginPath();g.moveTo(0,1500);for(let x=0;x<=W;x+=40)g.lineTo(x,1440+Math.sin(x*.01)*50);g.lineTo(W,H);g.lineTo(0,H);g.fill();
  g.fillStyle='#14532D';g.fillRect(0,1650,W,H-1650);for(let k=0;k<10;k++){g.strokeStyle='#166534';g.lineWidth=6;const xx=rnd(k)*W;g.beginPath();g.moveTo(xx,1700);g.lineTo(xx+8,1660);g.stroke()}}
function costumeKid(i,x,y,s,t,o={}){kid(i,x,y-(o.hop||0),{s,t,happy:1,noHat:1,noScarf:1,trunk:o.cheer?1:.5,dir:o.dir||1});const hy=y-(o.hop||0)-245*s;
  if(o.c==='witch')witchHat(x,hy-20*s,s*.75);else if(o.c==='pumpkin'){pumpkin(x,hy+60*s,s*.32,t,{face:0,rot:0})}else if(o.c==='cat'){g.fillStyle='#1F2937';[[-1],[1]].forEach(([d])=>{g.beginPath();g.moveTo(x+d*30*s,hy-30*s);g.lineTo(x+d*55*s,hy-85*s);g.lineTo(x+d*70*s,hy-20*s);g.fill()})}
  else if(o.c==='ghost'){g.save();g.globalAlpha=.85;ghost(x,y-(o.hop||0)+10*s,s*1.15,t,{k:i});g.restore()}}
