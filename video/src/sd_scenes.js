// ================= "School Days Song" — Popcorn Productions =================
const SDB=.7315, SDL=4*SDB, SDCL=8*SDB;
const SDV=[10.70,48.73,92.61], SDC=[22.40,60.43,104.31];
const SDBR=129.2, SDBYE=145.6, SDCARD=150.2, SDEND=157.4;
const SDVL=[['Wake up, wake up, it\'s a sunny new day,','Pack your bag, we\'re on our way!','Shoes are shining, lunch is neat,','Can\'t wait to see my friends I\'ll meet!'],
 ['Ring the bell, the class begins,','Teacher smiles, let\'s jump right in!','Paint and color, stories we share,','Laughter, learning everywhere!'],
 ['Recess time, we run so fast,','Slide and swing, it\'s such a blast!','And then we sing our goodbye song,','Can\'t wait to come again before long!']];
const SDCH=[['School days, hooray, hooray!','Let\'s learn, love, sing and play!','Reading, writing, numbers too,','School is fun for me and you!'],null,['School days, hooray, hooray!','Let\'s learn, love, sing and play!','Dream and grow the whole day through,','School is fun for me and you!']];SDCH[1]=SDCH[0];
const SDBRL=['Clap your hands, one, two, three!','Spin around so happily!','Jump up high, touch the sky!','School days make us fly so high!'];
const SDCAPS=[];SDV.forEach((v,i)=>SDVL[i].forEach((s,l)=>SDCAPS.push([v+l*SDL-.25,v+(l+1)*SDL-.25,s])));SDC.forEach((c,i)=>SDCH[i].forEach((s,l)=>SDCAPS.push([c+l*SDCL-.25,c+(l+1)*SDCL-.25,s])));
SDBRL.forEach((s,l)=>SDCAPS.push([SDBR+l*SDL-.25,SDBR+(l+1)*SDL-.25+(l===3?1.5:0),s]));SDCAPS.push([SDBYE-.2,SDCARD,'Bye! Bye! 👋']);
const sdb=t=>Math.abs(Math.sin(Math.PI*(t-.455)/SDB));
function backpack(x,y,s,c='#EF4444'){g.save();g.translate(x,y);g.scale(s,s);rr(-80,-200,160,200,40,c);rr(-60,-110,120,80,20,shade(c,-.2));g.strokeStyle=shade(c,-.35);g.lineWidth=12;g.beginPath();g.arc(0,-200,40,Math.PI,0);g.stroke();rr(-20,-90,40,14,6,'#FDE047');g.restore()}
function book(x,y,s,c,rot=0){g.save();g.translate(x,y);g.rotate(rot);g.scale(s,s);rr(-60,-80,120,160,10,c);rr(-50,-80,8,160,2,shade(c,-.3));rr(-30,-50,70,14,4,'rgba(255,255,255,.7)');g.restore()}
function pencil(x,y,s,rot){g.save();g.translate(x,y);g.rotate(rot);g.scale(s,s);rr(-14,-100,28,160,6,'#FACC15');g.fillStyle='#FDE68A';g.beginPath();g.moveTo(-14,60);g.lineTo(14,60);g.lineTo(0,100);g.fill();ell(0,95,4,6,'#1F2937');rr(-14,-120,28,24,8,'#F472B6');g.restore()}
function lunchbox(x,y,s){g.save();g.translate(x,y);g.scale(s,s);rr(-90,-110,180,110,18,'#3B82F6');rr(-40,-140,80,30,10,'#1D4ED8');rr(-30,-130,60,14,6,'#3B82F6');ell(-40,-55,18,18,'#EF4444');ell(10,-55,18,14,'#FDE047');ell(52,-55,16,16,'#22C55E');g.restore()}
function shoe(x,y,s,t){g.save();g.translate(x,y);g.scale(s,s);g.fillStyle='#EF4444';g.beginPath();g.moveTo(-90,0);g.lineTo(-90,-60);g.quadraticCurveTo(-60,-80,-20,-60);g.lineTo(40,-30);g.quadraticCurveTo(100,-20,100,0);g.closePath();g.fill();rr(-95,-6,200,14,6,'#fff');
  for(let k=0;k<3;k++){const a=Math.abs(Math.sin(t*4+k));starShape(-60+k*60,-90-k*14,8+a*10,t+k,'rgba(253,224,71,'+a+')')}g.restore()}
function schoolBell(x,y,s,t,ring){g.save();g.translate(x,y);g.rotate(ring?Math.sin(t*20)*.35:0);g.scale(s,s);g.fillStyle='#F59E0B';g.beginPath();g.moveTo(-60,0);g.quadraticCurveTo(-60,-110,0,-110);g.quadraticCurveTo(60,-110,60,0);g.closePath();g.fill();rr(-70,-8,140,16,8,'#D97706');ell(0,14,14,14,'#B45309');rr(-6,-130,12,24,4,'#92400E');g.restore();
  if(ring)for(let k=0;k<3;k++){const p=((t*2+k/3)%1);g.save();g.globalAlpha=1-p;g.strokeStyle='#F59E0B';g.lineWidth=6;g.beginPath();g.arc(x,y-50*s,(90+p*80)*s,-.7,.7);g.stroke();g.beginPath();g.arc(x,y-50*s,(90+p*80)*s,Math.PI-.7,Math.PI+.7);g.stroke();g.restore()}}
function easel(x,y,s,t,p){g.save();g.translate(x,y);g.scale(s,s);g.strokeStyle='#92400E';g.lineWidth=12;g.beginPath();g.moveTo(-80,0);g.lineTo(0,-360);g.lineTo(80,0);g.stroke();rr(-120,-330,240,200,8,'#fff');
  g.save();g.beginPath();g.rect(-110,-320,220*p,180);g.clip();ell(-40,-230,50,50,'#FDE047');rr(-110,-180,220,40,0,'#4ADE80');ell(50,-250,40,24,'#93C5FD');ell(70,-260,30,20,'#93C5FD');g.restore();g.restore()}
function slide(x,y,s){g.save();g.translate(x,y);g.scale(s,s);rr(-160,-320,20,320,6,'#64748B');rr(-60,-320,20,320,6,'#64748B');for(let k=0;k<6;k++)rr(-160,-300+k*50,120,10,4,'#94A3B8');rr(-170,-330,140,20,6,'#EF4444');
  g.fillStyle='#FACC15';g.beginPath();g.moveTo(-40,-330);g.quadraticCurveTo(80,-200,200,-10);g.lineTo(240,-10);g.quadraticCurveTo(110,-220,-40,-300);g.closePath();g.fill();g.restore()}
function swingSet(x,y,s,t,riders){g.save();g.translate(x,y);g.scale(s,s);g.strokeStyle='#7C3AED';g.lineWidth=16;g.beginPath();g.moveTo(-260,0);g.lineTo(-200,-420);g.lineTo(200,-420);g.lineTo(260,0);g.stroke();
  [-100,100].forEach((dx,i)=>{const a=Math.sin(t*2.2+i*Math.PI)*.45;g.save();g.translate(dx,-420);g.rotate(a);g.strokeStyle='#475569';g.lineWidth=4;g.beginPath();g.moveTo(-36,0);g.lineTo(-36,300);g.moveTo(36,0);g.lineTo(36,300);g.stroke();rr(-46,296,92,14,6,'#F97316');
    if(riders)kid(riders[i],0,300,{s:.5,t,happy:1,noHat:1,noScarf:1,trunk:1});g.restore()});g.restore()}
function sdSchool(x,y,s,t){g.save();g.translate(x,y);g.scale(s,s);
  rr(-300,-320,600,320,12,'#F59E0B');for(let j=0;j<8;j++)for(let k=0;k<10;k++)rr(-300+k*60+(j%2)*30,-320+j*40,56,36,4,'rgba(0,0,0,.05)');
  g.fillStyle='#DC2626';g.beginPath();g.moveTo(-340,-320);g.lineTo(0,-470);g.lineTo(340,-320);g.closePath();g.fill();
  rr(-70,-560,140,170,10,'#FDE68A');g.fillStyle='#DC2626';g.beginPath();g.moveTo(-90,-560);g.lineTo(0,-640);g.lineTo(90,-560);g.fill();schoolBell(0,-430,.55,t,0);
  rr(-6,-720,8,90,3,'#475569');g.fillStyle='#22C55E';g.beginPath();g.moveTo(2,-720);g.lineTo(80,-695+Math.sin(t*4)*6);g.lineTo(2,-670);g.fill();
  rr(-170,-300,340,60,14,'#2563EB');txt('SCHOOL',0,-268,48,'#fff',null);
  [[-240,-210],[150,-210],[-240,-110],[150,-110]].forEach(([wx,wy])=>{rr(wx,wy,90,70,8,'#BAE6FD');g.strokeStyle='#fff';g.lineWidth=6;g.strokeRect(wx,wy,90,70)});
  rr(-60,-170,120,170,16,'#7C2D12');ell(40,-85,8,8,'#FDE047');for(let k=0;k<6;k++)marigold(-280+k*110,0,.6,['#F472B6','#FBBF24','#A78BFA'][k%3]);g.restore()}
function sdClass(t){const w=g.createLinearGradient(0,0,0,1460);w.addColorStop(0,'#E0F2FE');w.addColorStop(1,'#BAE6FD');g.fillStyle=w;g.fillRect(-300,0,W+600,1460);
  for(let k=0;k<14;k++)txt('ABC123'[k%6],(k*97)%W,520+(k*137)%800,60,'rgba(255,255,255,.5)',null);
  rr(190,900,700,330,16,'#92400E');rr(212,922,656,286,8,'#1F4E3D');rr(230,1222,620,16,6,'#B45309');
  ['#EF4444','#F97316','#FACC15','#22C55E','#3B82F6','#8B5CF6'].forEach((c,i)=>{g.fillStyle=c;g.beginPath();g.moveTo(160+i*140,860);g.lineTo(220+i*140,860);g.lineTo(190+i*140,905);g.fill()});
  const fl=g.createLinearGradient(0,1440,0,1920);fl.addColorStop(0,'#D97706');fl.addColorStop(1,'#92400E');g.fillStyle=fl;g.fillRect(-300,1440,W+600,600);
  for(let k=0;k<12;k++){g.strokeStyle='rgba(0,0,0,.1)';g.lineWidth=4;g.beginPath();g.moveTo(k*100,1440);g.lineTo(k*100-80,1920);g.stroke()}
  g.save();g.translate(980,1300);rr(-40,-200,80,200,6,'#94A3B8');ell(0,-220,50,50,'#22C55E');g.restore()}
function schoolYard(t,o={}){if(o.dusk)sky('#FB923C','#FDE68A');else sky('#7DD3FC','#E0F2FE');mandalaSun(860,1000,56,t,o.dusk?'#FDBA74':'#FFC94A');cloud(((t*12)%1500)-300,1060,.7);cloud(((t*8+700)%1500)-300,1180,.55);
  hills(t,'#A3E635','#84CC16','#65A30D');g.fillStyle='#4ADE80';g.fillRect(-300,1500,W+600,900);if(!o.noSchool){sdSchool(540,1560,.85,t)}
  g.fillStyle='#E5E7EB';g.beginPath();g.moveTo(420,1560);g.lineTo(660,1560);g.lineTo(760,1920);g.lineTo(320,1920);g.closePath();g.fill()}
function sdKids(t,o={}){const ids=o.ids||[0,1,2,3],sp=o.sp||190,x0=(o.x0??540)-(ids.length-1)*sp/2;ids.forEach((k,i)=>{const h=o.jump?Math.abs(Math.sin(Math.PI*(t-.455)/(SDB*2)+i*.3))*140:sdb(t+i*.18)*(o.h??25);
  const x=x0+i*sp;if(o.spin){g.save();g.translate(x,o.y||1860);g.scale(Math.cos(t*4+i),1);kid(k,0,-h,{s:o.s||.85,t,happy:1,noHat:1,noScarf:1,trunk:1});g.restore()}
  else{kid(k,x,(o.y||1860)-h,{s:o.s||.85,t,happy:1,noHat:1,noScarf:1,trunk:o.cheer?1:.5,dir:o.dir||(i<ids.length/2?1:-1)});if(o.bags)backpack(x+(i<ids.length/2?-1:1)*-40*(o.s||.85),(o.y||1860)-h-140*(o.s||.85),.35*(o.s||.85)/.85,['#EF4444','#3B82F6','#22C55E','#A855F7'][k%4])}})}
function floatIcons(t,list,y0=1300){list.forEach((e,i)=>{const p=((t*.35+i/list.length)%1);g.save();g.globalAlpha=Math.sin(p*Math.PI);txt(e,140+i*(800/(list.length-1||1)),y0-p*400,80,null,null);g.restore()})}
function claps(x,y,t){const p=sdb(t);if(p>.7)for(let k=0;k<6;k++){const a=k/6*Math.PI*2;g.strokeStyle='#FDE047';g.lineWidth=6;g.beginPath();g.moveTo(x+Math.cos(a)*40,y+Math.sin(a)*40);g.lineTo(x+Math.cos(a)*70,y+Math.sin(a)*70);g.stroke()}}
function sdVerse(i,t,v){const L=Math.floor((t-v+.25)/SDL),lt=t-v-L*SDL;
  if(i===0){if(L===0){bedroom(t,1);g.fillStyle='#93C5FD';g.fillRect(-300,1400,W+600,900);rr(160,1560,760,200,30,'#F472B6');rr(160,1520,240,90,30,'#fff');kid(0,540,1700,{s:1.0,t,happy:1,noHat:1,noScarf:1,trunk:1});clockFace(860,1300,.55,t);pop(t,v+.2,'Good morning! ☀️',540,1000,66,'#fff','#EA580C')}
    else if(L===1){bedroom(t,1);g.fillStyle='#93C5FD';g.fillRect(-300,1400,W+600,900);backpack(620,1820,1.4,'#EF4444');const q=prog(t,v+SDL,v+SDL+2);[['#3B82F6',0],['#22C55E',.25],['#F59E0B',.5]].forEach(([c,o],k)=>{const p=clamp((q-o)/.4);if(p<1)book(lerp(200,620,p),lerp(1300,1600,p)-Math.sin(p*Math.PI)*200,.7,c,p*6)});pencil(780,1450,.8,.4+Math.sin(t*3)*.1);kid(1,300,1880,{s:.95,t,happy:1,noHat:1,noScarf:1,trunk:1});pop(t,v+SDL+.2,'Pack your bag! 🎒',540,1000,66,'#fff','#DC2626')}
    else if(L===2){bedroom(t,1);g.fillStyle='#93C5FD';g.fillRect(-300,1400,W+600,900);shoe(330,1800,1.6,t);lunchbox(760,1800,1.4);pop(t,v+2*SDL+.2,'Shiny shoes! ✨',540,1000,62,'#fff','#2563EB')}
    else{townBg(t,t*120,{});const q=easeOut(prog(t,v+3*SDL,v+3*SDL+1.8));bus(lerp(-500,520,q),1700,.75,t,{wheelRot:t*8});sdKids(t,{ids:[2,3],x0:820,s:.75,cheer:1,bags:1});pop(t,v+3*SDL+.2,'Here comes the bus! 🚌',540,1000,60,'#fff','#CA8A04')}}
  else if(i===1){sdClass(t);
    if(L===0){schoolBell(540,1420,1.1,t,1);sdKids(t,{ids:[0,1,2,3],s:.8,y:1880});pop(t,v+.2,'Ding-a-ling! 🔔',540,1330,66,'#fff','#D97706')}
    else if(L===1){txt('Hello, class! 😊',540,1065,62,'#fff',null);adult('teacher',540,1840,{s:.95,t,pose:'wave',happy:1});sdKids(t,{ids:[0,3],s:.75,sp:640,cheer:1});pop(t,v+SDL+.2,'Let\'s jump right in! 🙌',540,1330,60,'#fff','#16A34A')}
    else if(L===2){txt('Art time 🎨',540,1065,70,'#FDE047',null);easel(300,1860,1.1,t,clamp(lt/2.5));easel(780,1860,1.1,t,clamp((lt-.5)/2.5));kid(1,180,1890,{s:.75,t,happy:1,noHat:1,noScarf:1});kid(2,920,1890,{s:.75,t,happy:1,noHat:1,noScarf:1,dir:-1});pop(t,v+2*SDL+.2,'Paint and color! 🖍️',540,1330,62,'#fff','#DB2777')}
    else{txt('A B C   1 2 3',540,1065,70,'#fff',null);sdKids(t,{s:.85,cheer:1,h:40});floatIcons(t,['📚','✏️','⭐','🎨','🔢'],1500);for(let k=0;k<4;k++){const p=((t*.8+k/4)%1);g.save();g.globalAlpha=1-p;txt('ha ha!',230+k*200,1360-p*200,46,'#fff','#EA580C');g.restore()}pop(t,v+3*SDL+.2,'Learning is fun! 🌟',540,1330,62,'#fff','#7C3AED')}}
  else{schoolYard(t,{noSchool:L<2});
    if(L===0){sdKids(t,{ids:[0,1,2],s:.8,h:50,x0:lerp(-200,700,clamp(lt/SDL)),dir:1});for(let k=0;k<4;k++){g.save();g.globalAlpha=.7;g.strokeStyle='#fff';g.lineWidth=6;const x=lerp(-200,700,clamp(lt/SDL))-330-k*30;g.beginPath();g.moveTo(x,1600+k*60);g.lineTo(x+80,1600+k*60);g.stroke();g.restore()}pop(t,v+.2,'Recess! 🏃',540,1000,66,'#fff','#16A34A')}
    else if(L===1){slide(260,1860,1.0);const p=((lt/1.4)%1);kid(3,lerp(220,470,p),1530+p*320,{s:.55,t,happy:1,noHat:1,noScarf:1,trunk:1,rot:.5});swingSet(760,1880,.95,t,[0,1]);pop(t,v+SDL+.2,'Wheee! 🛝',540,1000,66,'#fff','#EA580C')}
    else if(L===2){sdKids(t,{s:.8,h:20});for(let j=0;j<6;j++){const p=((t*.5+j/6)%1);g.save();g.globalAlpha=1-p;txt(j%2?'♫':'♪',200+j*130,1350-p*260,58,['#FDE047','#F472B6','#60A5FA'][j%3],null);g.restore()}pop(t,v+2*SDL+.2,'Goodbye song! 🎶',540,1000,64,'#fff','#2563EB')}
    else{sdKids(t,{s:.8,cheer:1,h:30,bags:1});pop(t,v+3*SDL+.2,'See you tomorrow! 👋',540,1000,62,'#fff','#DB2777')}}}
function sdChorus(i,t,c){const L=Math.floor((t-c+.25)/SDCL);schoolYard(t,{dusk:i===2});
  if(L===0){sdKids(t,{cheer:1,jump:1,s:.85});confetti(t,c,40);pop(t,c+.2,'Hooray! 🎉',540,1000,76,'#fff','#DB2777')}
  else if(L===1){sdKids(t,{cheer:1,h:40,s:.85});for(let j=0;j<6;j++){const p=((t*.5+j/6)%1);g.save();g.globalAlpha=1-p;txt(j%2?'♫':'♥',200+j*130,1350-p*260,58,j%2?'#FDE047':'#F472B6',null);g.restore()}pop(t,c+SDCL+.2,'Learn and play! 🎶',540,1000,62,'#fff','#16A34A')}
  else if(L===2){sdKids(t,{h:20,s:.85});if(i===2){floatIcons(t,['🌱','🌻','🌈','⭐','🚀'],1450);pop(t,c+2*SDCL+.2,'Dream big! 🌟',540,1000,64,'#fff','#7C3AED')}else{floatIcons(t,['📖','✏️','🔢','🔤','📏'],1450);pop(t,c+2*SDCL+.2,'Read! Write! Count! ✏️',540,1000,58,'#fff','#2563EB')}}
  else{sdKids(t,{cheer:1,h:30,s:.85});for(let j=0;j<5;j++){const p=((t*.6+j/5)%1);g.save();g.globalAlpha=1-p;txt('♥',540+Math.sin(j*2.2)*300,1500-p*300,56,'#F472B6',null);g.restore()}pop(t,c+3*SDCL+.2,'Fun for me and you! 💕',540,1000,60,'#fff','#DB2777')}}
function drawSchool(t){g.setTransform(1,0,0,1,0,0);g.fillStyle='#000';g.fillRect(0,0,W,H);
  g.save();g.translate(540,1765);g.scale(1.25,1.25);g.translate(-540,-1860);
  const vi=SDV.findIndex(v=>t>=v-.25&&t<v+4*SDL-.25),ci=SDC.findIndex(c=>t>=c-.25&&t<c+4*SDCL-.25);
  if(vi>=0)sdVerse(vi,t,SDV[vi]);else if(ci>=0)sdChorus(ci,t,SDC[ci]);
  else if(t<SDV[0]-.25){schoolYard(t,{});const q=easeOut(prog(t,1,8));g.save();g.globalAlpha=1-q*.0;sdKids(t,{x0:lerp(-300,540,q),s:.85,bags:1,dir:1});g.restore();pop(t,2,'It\'s a school day! 🏫',540,1000,64,'#fff','#EA580C')}
  else if(t<SDV[1]-.25){townBg(t,t*150,{});bus(540,1700,.75,t,{wheelRot:t*8,bounce:sdb(t)*8});pop(t,SDC[0]+4*SDCL-.1,'Off to school! 🚌',540,1000,64,'#fff','#CA8A04')}
  else if(t<SDV[2]-.25){schoolYard(t,{noSchool:1});swingSet(300,1880,.8,t,null);slide(720,1880,.8);sdKids(t,{s:.75,jump:1,cheer:1});pop(t,SDC[1]+4*SDCL,'Playtime! 🛝',540,1000,66,'#fff','#16A34A')}
  else if(t<SDBYE-.2){ // action bridge
    schoolYard(t,{dusk:1});const L=Math.max(0,Math.floor((t-SDBR+.25)/SDL));
    if(t<SDBR-.25){sdKids(t,{cheer:1,s:.85})}
    else if(L===0){sdKids(t,{s:.85,cheer:sdb(t)>.6});[0,1,2,3].forEach(i=>claps(540-285+i*190,1520,t));pop(t,SDBR+.2,'Clap! 1, 2, 3 👏',540,1000,66,'#fff','#EA580C')}
    else if(L===1){sdKids(t,{s:.85,spin:1});pop(t,SDBR+SDL+.2,'Spin around! 🌀',540,1000,66,'#fff','#2563EB')}
    else if(L===2){sdKids(t,{s:.85,jump:1,cheer:1});for(let k=0;k<10;k++){const a=Math.abs(Math.sin(t*3+k));starShape(100+rnd(k)*880,1100+rnd(k+3)*300,10+a*16,t+k,'rgba(253,224,71,'+(.4+a*.6)+')')}pop(t,SDBR+2*SDL+.2,'Jump up high! ⬆️',540,1000,66,'#fff','#16A34A')}
    else{const f=prog(t,SDBR+3*SDL,SDBR+4*SDL+1.5);sdKids(t,{s:.85,cheer:1,y:1860-Math.sin(f*Math.PI)*260});for(let k=0;k<10;k++){const a=Math.abs(Math.sin(t*3+k));starShape(100+rnd(k)*880,1100+rnd(k+3)*400,10+a*16,t+k,'rgba(253,224,71,'+(.4+a*.6)+')')}pop(t,SDBR+3*SDL+.2,'We can fly! 🚀',540,1000,66,'#fff','#7C3AED')}}
  else{schoolYard(t,{dusk:1});sdKids(t,{cheer:1,s:.85,h:20,bags:1});confetti(t,SDBYE,50);pop(t,SDBYE+.1,'Bye! Bye! 👋',540,1000,76,'#fff','#DB2777')}
  g.restore();
  if(t>=SDCARD){const q=easeOut(prog(t,SDCARD,SDCARD+.8));g.save();g.globalAlpha=q*.75;g.fillStyle='#1E3A8A';g.fillRect(0,0,W,H);g.restore();g.save();g.globalAlpha=q;
    popcornLogo(W/2,520,.85*backOut(prog(t,SDCARD,SDCARD+1)),0);txt('A Popcorn Productions video',W/2,880,46,'#FFE14D',null,'center',600);txt('School is fun! 🏫🎒',W/2,990,64,'#fff','#2563EB');
    const sp=backOut(prog(t,SDCARD+.5,SDCARD+1.3));g.save();g.translate(W/2,1140);g.scale(sp,sp);rr(-250,-58,500,116,58,'#E11D48');g.lineWidth=6;g.strokeStyle='#fff';g.stroke();txt('▶  SUBSCRIBE',0,0,54,'#fff',null);g.restore();g.restore()}
  if(t<SDCARD){sdtitle(t);sdcap(t);g.save();g.globalAlpha=.9;popcornLogo(92,172,.24,0);g.restore()}
  if(t<.6){g.fillStyle=`rgba(0,0,0,${1-t/.6})`;g.fillRect(0,0,W,H)}
  const f=prog(t,SDEND-1.2,SDEND);if(f>0){g.fillStyle=`rgba(0,0,0,${f})`;g.fillRect(0,0,W,H)}
}
function sdtitle(t){g.save();g.translate(615,170);const p=backOut(prog(t,.3,1.3));g.scale(p,p);g.fillStyle='#2563EB';g.beginPath();g.roundRect(-320,-66,640,132,66);g.fill();g.lineWidth=8;g.strokeStyle='#FDE047';g.stroke();txt('School Days Song 🎒',0,2,56,'#FFFFFF',null);g.restore()}
function sdcap(t){const i=SDCAPS.findIndex(([a,b])=>t>=a&&t<b);if(i<0)return;const [a,b,s]=SDCAPS[i];
  const al=Math.min(clamp((t-a)/.12),clamp((b-t)/.12));g.save();g.globalAlpha=al;let fs=62;g.font=`700 ${fs}px Fredoka, Baloo2`;let w=g.measureText(s).width;
  if(w>920){fs=Math.floor(fs*920/w);g.font=`700 ${fs}px Fredoka, Baloo2`;w=g.measureText(s).width}
  const h=120,y0=395;g.fillStyle='rgba(30,64,175,.92)';g.beginPath();g.roundRect(W/2-w/2-45,y0-h/2,w+90,h,40);g.fill();g.lineWidth=6;g.strokeStyle='#FDE047';g.stroke();
  const prg=clamp((t-a)/(Math.min(b-a,SDCL)*.9));const x=W/2-w/2;g.textAlign='left';g.textBaseline='middle';g.fillStyle='#fff';g.fillText(s,x,y0+2);
  g.save();g.beginPath();g.rect(x,y0-60,w*prg,120);g.clip();g.fillStyle='#FFE14D';g.fillText(s,x,y0+2);g.restore();g.restore()}
window.draw=drawSchool;
