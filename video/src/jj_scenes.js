// ---- "Johny Johny Yes Papa" Short ----
// verse line starts [L0..L4], answer times [a0,a1,a2], verse end
const JJV=[{L:[8.2,11.2,14.4,17.0,18.0],A:[9.9,12.7,15.9],E:20.3},{L:[31.4,33.8,35.7,37.5,38.6],A:[33.0,35.1,36.9],E:40.7},{L:[70.2,72.5,74.3,76.2,77.7],A:[71.3,73.5,75.1],E:79.8}];
const JJCH=[[50.9,52.7],[55.7,57.6],[60.5,62.4],[65.4,67.2]],JJCH0=50.4,JJCH1=69.6,JJCARD=80.4,JJEND=85.2,JJB=.606,JJPH=.59;
const jbt=t=>Math.abs(Math.sin(Math.PI*(t-JJPH)/JJB));
const JJCAPS=[];JJV.forEach(v=>{['Johny Johny! Yes, Papa!','Eating sugar? No, Papa!','Telling lies? No, Papa!','Open your mouth!','Ha! Ha! Ha! 😂'].forEach((s,i)=>JJCAPS.push([v.L[i]-.15,i<4?v.L[i+1]-.15:v.E,s]))});
JJCH.forEach(([a,b],i)=>JJCAPS.push([a-.2,i<3?JJCH[i+1][0]-.4:b+1.3,'Johny Johny! Yes, Papa!']));
function johny(x,y,s,t,o={}){const d=o.dir||1,f=o.face||'happy';g.save();g.translate(x,y-(o.hop||0));g.rotate(o.rot||0);
  if(o.hide){sugarCube(-70*s*d,-150*s,.8*s,.3)}
  kid(0,0,0,{s,t,happy:f==='happy'||f==='laugh',noHat:1,noScarf:1,trunk:o.trunk??.5,dir:d});
  g.scale(s*d,s);const hy=-275;
  if(f!=='happy'){ell(0,hy+16,58,40,'#F1C9A5');ell(-42,hy+24,13,8,'rgba(240,100,120,.45)');ell(42,hy+24,13,8,'rgba(240,100,120,.45)');
    if(f==='nervous'){[-24,24].forEach(ex=>{ell(ex,hy,13,15,'#fff');ell(ex+6,hy+2,7,9,'#2A1A1A')});g.strokeStyle='#9F1239';g.lineWidth=6;g.lineCap='round';g.beginPath();g.moveTo(-18,hy+30);for(let k=1;k<=4;k++)g.lineTo(-18+k*9,hy+30+(k%2?-6:0));g.stroke();
      const sw=(t*1.5)%1;g.save();g.globalAlpha=1-sw;g.fillStyle='#7DD3FC';g.beginPath();g.moveTo(62,hy-40+sw*30);g.quadraticCurveTo(78,hy-10+sw*30,62,hy-4+sw*30);g.quadraticCurveTo(46,hy-10+sw*30,62,hy-40+sw*30);g.fill();g.restore()}
    else if(f==='open'){[-24,24].forEach(ex=>{ell(ex,hy-4,13,16,'#fff');ell(ex,hy-2,7,9,'#2A1A1A')});ell(0,hy+34,26,22,'#7F1D1D');rr(-16,hy+24,14,14,3,'#fff');rr(2,hy+28,14,14,3,'#fff');rr(-7,hy+38,12,10,3,'#F8FAFC')}
    else if(f==='laugh'){g.strokeStyle='#2A1A1A';g.lineWidth=6;g.lineCap='round';[-24,24].forEach(ex=>{g.beginPath();g.arc(ex,hy+4,11,Math.PI*1.1,Math.PI*1.9);g.stroke()});g.fillStyle='#9F1239';g.beginPath();g.moveTo(-26,hy+20);g.quadraticCurveTo(0,hy+70,26,hy+20);g.closePath();g.fill();ell(0,hy+42,10,6,'#FB7185');rr(-14,hy+20,28,8,3,'#fff')}}
  g.restore()}
function papa(x,y,s,t,o={}){adult('dad',x,y-(o.hop||0),{s,t,pose:o.pose||'sway',dir:o.dir||1,k:1})}
function sugarFriend(x,y,s,t,k){g.save();g.translate(x,y-jbt(t+k*.3)*40);g.rotate(Math.sin(t*4+k)*.15);g.scale(s,s);rr(-40,-80,80,80,14,'#FFFFFF');g.lineWidth=5;g.strokeStyle='#CBD5E1';g.beginPath();g.roundRect(-40,-80,80,80,14);g.stroke();
  ell(-14,-48,6,8,'#1F2937');ell(14,-48,6,8,'#1F2937');g.strokeStyle='#DB2777';g.lineWidth=4;g.beginPath();g.arc(0,-34,10,.2,Math.PI-.2);g.stroke();ell(-26,-36,7,4,'rgba(244,114,182,.6)');ell(26,-36,7,4,'rgba(244,114,182,.6)');
  rr(-30,0,10,24,4,'#94A3B8');rr(20,0,10,24,4,'#94A3B8');g.restore()}
function bathroom(t){const wg=g.createLinearGradient(0,0,0,1500);wg.addColorStop(0,'#E0F2FE');wg.addColorStop(1,'#BAE6FD');g.fillStyle=wg;g.fillRect(-300,0,W+600,1500);
  g.strokeStyle='rgba(14,116,144,.15)';g.lineWidth=3;for(let x=-300;x<W+300;x+=80){g.beginPath();g.moveTo(x,1000);g.lineTo(x,1500);g.stroke()}for(let y=1000;y<1500;y+=80){g.beginPath();g.moveTo(-300,y);g.lineTo(W+300,y);g.stroke()}
  g.fillStyle='#38BDF8';g.fillRect(-300,990,W+600,14);
  // mirror
  rr(330,560,420,420,60,'#F59E0B');rr(350,580,380,380,48,'#CFFAFE');g.save();g.globalAlpha=.6;g.strokeStyle='#fff';g.lineWidth=14;g.beginPath();g.moveTo(400,700);g.lineTo(480,620);g.moveTo(420,780);g.lineTo(560,640);g.stroke();g.restore();
  // towel
  rr(860,700,30,10,4,'#94A3B8');rr(840,710,110,220,14,'#F472B6');for(let k=0;k<3;k++)rr(840,860+k*18,110,8,3,'#FBCFE8');
  // duck + plant
  ell(140,960,40,30,'#FACC15');ell(170,925,24,22,'#FACC15');g.fillStyle='#F97316';g.beginPath();g.moveTo(190,925);g.lineTo(215,932);g.lineTo(190,938);g.fill();ell(176,918,4,4,'#1F2937');
  // floor
  g.fillStyle='#F1F5F9';g.fillRect(-300,1500,W+600,800);for(let x=-300;x<W+300;x+=120)for(let y=1500;y<2300;y+=120){if(((x+y)/120)%2===0){g.fillStyle='#CBD5E1';g.fillRect(x,y,120,120)}}
  // bubbles
  for(let k=0;k<12;k++){const p=((t*.18+rnd(k))%1);g.save();g.globalAlpha=.7*(1-p);g.strokeStyle='#fff';g.lineWidth=4;g.beginPath();g.arc(rnd(k+4)*W+Math.sin(t*2+k)*40,1500-p*1000,14+rnd(k+1)*18,0,7);g.stroke();g.restore()}}
function parkScene(t){sky("#7DD3FC","#E0F2FE");mandalaSun(820,720,70,t);cloud(80+((t*12)%1300)-200,560,1);cloud(500+((t*8)%1400)-300,780,.8);hills(t);g.fillStyle="#7BC16A";g.fillRect(-300,1500,W+600,900);flowerBed(1470,3);g.fillStyle='#7BC16A';g.fillRect(-300,1700,W+600,700);
  // swing set
  g.strokeStyle='#DC2626';g.lineWidth=16;g.beginPath();g.moveTo(700,1520);g.lineTo(780,1180);g.lineTo(980,1180);g.lineTo(1060,1520);g.stroke();
  const sa=Math.sin(t*2.2)*.35;g.save();g.translate(880,1190);g.rotate(sa);g.strokeStyle='#78350F';g.lineWidth=5;g.beginPath();g.moveTo(-40,0);g.lineTo(-40,230);g.moveTo(40,0);g.lineTo(40,230);g.stroke();rr(-55,226,110,16,6,'#F59E0B');g.restore();
  // balloons
  [['#EF4444',120],['#3B82F6',190],['#FACC15',155]].forEach(([c,x],i)=>{const y=980+Math.sin(t*2+i)*20;g.strokeStyle='#64748B';g.lineWidth=3;g.beginPath();g.moveTo(x,y+60);g.lineTo(160,1330);g.stroke();ell(x,y,42,52,c)})}
function bubbleSay(t,t0,t1,x,y,s,col,tail){const p=backOut(prog(t,t0,t0+.35));if(t<t0||t>t1)return;g.save();g.translate(x,y);g.scale(p,p);speech(0,0,s,col,tail);g.restore()}
function jjVerse(k,t){const v=JJV[k],L=v.L,A=v.A;let li=0;for(let i=0;i<5;i++)if(t>=L[i]-.15)li=i;
  const night=k===1;kitchen(t,{night});
  const jarOpen=1;sugarJar(810,1380,1.15,t,{open:jarOpen,n:li>=3?5:9});
  if(k===2)adult('mom',870,1880,{s:.78,t,pose:li===4?'clap':'sway',dir:-1});
  const jx=k===2?620:640;
  let face='happy',hop=0,rot=0,hide=0,trunk=.5;
  if(li===0){face=t<A[0]?'open':'happy';hop=t<A[0]?Math.max(0,Math.sin((t-L[0])*6))*30*(t<L[0]+.6?1:0):jbt(t)*12;trunk=t>=A[0]?1:.5}
  else if(li===1||li===2){face='nervous';hide=1;const a=A[li];if(t>=a)rot=Math.sin(t*14)*.06}
  else if(li===3)face='open';
  else {face='laugh';hop=jbt(t)*20;trunk=1}
  johny(jx,1840,1.05,t,{face,hop,rot,hide,trunk});
  const pp=li===0?(t<A[0]?'wave':'sway'):li===3?'hold':li===4?'clap':'sway';papa(280,1880,.95,t,{pose:pp,hop:li===4?jbt(t+.2)*14:0});
  if(night)torchBeam(330,1560,-.08,420);
  if(li===0){bubbleSay(t,L[0],A[0]+.1,420,1080,'Johny Johny! 👨','#15803D',-1);bubbleSay(t,A[0],L[1]-.2,690,1160,'Yes, Papa! 😊','#2563EB',0)}
  if(li===1){bubbleSay(t,L[1],A[1]+.1,420,1080,'Eating sugar? 🍬','#15803D',-1);bubbleSay(t,A[1],L[2]-.2,690,1160,'No, Papa! 🙅','#2563EB',0)}
  if(li===2){bubbleSay(t,L[2],A[2]+.1,420,1080,'Telling lies? 🤨','#15803D',-1);bubbleSay(t,A[2],L[3]-.2,690,1160,'No, Papa! 🙅','#2563EB',0)}
  if(li===3){bubbleSay(t,L[3],L[4]-.05,440,1080,'Open your mouth! 👄','#15803D',-1)}
  if(li===4){const p=prog(t,L[4],L[4]+1.4);for(let i=0;i<6;i++){const a=-Math.PI/2+(i-2.5)*.35,dd=easeOut(p)*260;sugarCube(jx+Math.cos(a)*dd,1840-290*1.05+Math.sin(a)*dd+p*p*200,.7,t*3+i)}
    pop(t,L[4]+.05,'Ha! Ha! Ha! 😂',540,1060,72,'#fff','#F59E0B')}}
function jjIntro(t){kitchen(t);sugarJar(810,1380,1.15,t,{open:clamp((t-5.5)/.5)});const p=easeOut(prog(t,.5,5.0));
  const jx=lerp(-80,650,p),tip=p<1?Math.abs(Math.sin(t*6))*18:0;johny(jx,1840,1.05,t,{face:t>5.5?'open':'happy',hop:tip});
  pop(t,1.2,'Shh... 🤫',540,1000,64,'#fff','#7C3AED');if(t>6)pop(t,6.0,'Yummy sugar! 🍬',560,1100,58,'#fff','#DB2777')}
function jjDance(t,t0){kitchen(t);sugarJar(810,1380,1.15,t,{open:1});
  for(let i=0;i<4;i++)sugarFriend(250+i*180,1380-10,1.05,t,i);
  johny(650,1840,1.05,t,{face:'laugh',hop:jbt(t)*30,trunk:1,rot:Math.sin(t*Math.PI/JJB)*.06});papa(280,1880,.95,t,{pose:Math.floor((t-JJPH)/(JJB*2))%2?'up':'clap',hop:jbt(t+.3)*20});
  notes&&notes(540,1150,t,t0,6);pop(t,t0+.2,'Dance time! 🎵',540,1000,70,'#fff','#2563EB');if(t>t0+5)pop(t,t0+5,'Sugar cubes dance too! 🧊',540,1100,52,'#fff','#DB2777')}
function jjBrush(t,t0){bathroom(t);rr(330,1560,260,56,28,'#fff');rr(420,1610,80,240,20,'#F8FAFC');ell(460,1572,100,18,'#E2E8F0');rr(452,1520,16,46,6,'#94A3B8');
  const br=Math.sin(t*16)*12;johny(650,1840,1.05,t,{face:'happy',hop:jbt(t)*6});toothbrush(650-110+br,1840-246*1.05,.75,0);
  for(let k=0;k<5;k++){ell(650+Math.sin(t*5+k)*40,1840-250*1.05+Math.cos(t*4+k)*14,10,10,'rgba(255,255,255,.9)')}
  papa(280,1880,.95,t,{pose:'clap'});pop(t,t0+.4,'Brush your teeth! 🪥',540,1000,62,'#fff','#0EA5E9');if(t>t0+5)pop(t,t0+5,'Shiny teeth! ✨😁',540,1100,58,'#fff','#16A34A')}
function jjChant(t){parkScene(t);let ci=0;JJCH.forEach(([a],i)=>{if(t>=a-.3)ci=i});const [a,b]=JJCH[ci];
  const call=t>=a-.3&&t<b,ans=t>=b;
  papa(280,1880,.95,t,{pose:call?'wave':'clap'});johny(650,1840,1.05,t,{face:ans?'laugh':'happy',hop:ans?Math.max(0,Math.sin((t-b)*7))*60*(t<b+1.4?1:0)+jbt(t)*8:jbt(t)*8,trunk:ans?1:.5});
  if(t>=JJCH[0][0]-.3&&t<JJCH[3][1]+1.6){bubbleSay(t,a-.2,b,420,1080,'Johny Johny! 👨','#15803D',-1);bubbleSay(t,b,b+1.5,690,1160,'Yes, Papa! 😊','#2563EB',0)}
  if(ans){for(let j=0;j<5;j++){const p=((t-b)*.8+j/5)%1;g.save();g.globalAlpha=1-p;txt('♥',640+Math.sin(j*2)*120,1350-p*220,46,'#F472B6',null);g.restore()}}}
function drawJJ(t){g.setTransform(1,0,0,1,0,0);g.fillStyle='#000';g.fillRect(0,0,W,H);
  g.save();g.translate(540,1900);g.scale(1.4,1.4);g.translate(-540,-1890);
  if(t<JJV[0].L[0]-.15)jjIntro(t);
  else if(t<JJV[0].E)jjVerse(0,t);
  else if(t<JJV[1].L[0]-.15)jjDance(t,JJV[0].E);
  else if(t<JJV[1].E)jjVerse(1,t);
  else if(t<JJCH0)jjBrush(t,JJV[1].E);
  else if(t<JJV[2].L[0]-.15)jjChant(t);
  else jjVerse(2,t);
  g.restore();
  // cut flash
  [JJV[0].L[0]-.15,JJV[0].E,JJV[1].L[0]-.15,JJV[1].E,JJCH0,JJV[2].L[0]-.15].forEach(c=>{const f=1-clamp(Math.abs(t-c)/.18);if(f>0){g.fillStyle=`rgba(255,255,255,${f*.8})`;g.fillRect(0,0,W,H)}});
  if(t>=JJCARD){const q=easeOut(prog(t,JJCARD,JJCARD+.6));g.save();g.globalAlpha=q*.78;g.fillStyle='#1E3A8A';g.fillRect(0,0,W,H);g.restore();g.save();g.globalAlpha=q;
    popcornLogo(W/2,520,.85*backOut(prog(t,JJCARD,JJCARD+.8)),0);txt('A Popcorn Productions video',W/2,880,46,'#FFE14D',null,'center',600);txt('Always tell the truth! 🌟',W/2,990,62,'#fff','#2563EB');
    const sp=backOut(prog(t,JJCARD+.3,JJCARD+1.0));g.save();g.translate(W/2,1140);g.scale(sp,sp);rr(-250,-58,500,116,58,'#E11D48');g.lineWidth=6;g.strokeStyle='#fff';g.stroke();txt('▶  SUBSCRIBE',0,0,54,'#fff',null);g.restore();g.restore()}
  if(t<JJCARD){jjtitle(t);jjcap(t);g.save();g.globalAlpha=.9;popcornLogo(92,172,.24,0);g.restore()}
  const f=prog(t,JJEND-.6,JJEND);if(f>0){g.fillStyle=`rgba(0,0,0,${f})`;g.fillRect(0,0,W,H)}}
function jjtitle(t){g.save();g.translate(615,170);g.fillStyle='#2563EB';g.beginPath();g.roundRect(-340,-66,680,132,66);g.fill();g.lineWidth=8;g.strokeStyle='#FDE047';g.stroke();txt('Johny Johny Yes Papa 👦',0,2,54,'#FFFFFF',null);g.restore()}
function jjcap(t){const i=JJCAPS.findIndex(([a,b])=>t>=a&&t<b);if(i<0)return;const [a,b,s]=JJCAPS[i];
  const al=Math.min(clamp((t-a)/.1),clamp((b-t)/.1));g.save();g.globalAlpha=al;let fs=62;g.font=`700 ${fs}px Fredoka, Baloo2`;let w=g.measureText(s).width;
  if(w>920){fs=Math.floor(fs*920/w);g.font=`700 ${fs}px Fredoka, Baloo2`;w=g.measureText(s).width}
  const h=120,y0=395;g.fillStyle='rgba(30,64,175,.92)';g.beginPath();g.roundRect(W/2-w/2-45,y0-h/2,w+90,h,40);g.fill();g.lineWidth=6;g.strokeStyle='#FDE047';g.stroke();
  const prg=clamp((t-a)/((b-a)*.85));const x=W/2-w/2;g.textAlign='left';g.textBaseline='middle';g.fillStyle='#fff';g.fillText(s,x,y0+2);
  g.save();g.beginPath();g.rect(x,y0-60,w*prg,120);g.clip();g.fillStyle='#FFE14D';g.fillText(s,x,y0+2);g.restore();g.restore()}
window.draw=drawJJ;
window.ready=Promise.all([document.fonts.load('700 40px Baloo2','हा'),document.fonts.load('700 40px Fredoka'),document.fonts.load('600 40px Fredoka')]);
