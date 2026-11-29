// ================= "Name of the Insects Song" — Popcorn Productions (edited audio) =================
const GXL=2.4, GXV=[1.325,25.325,34.925,58.925,68.525,78.125,97.325,106.925,116.525,135.725], GXCH=[0,2,5,8], GXF=145.325;
const GXCARD=155.3, GXEND=159.0;
const GXI=[['ant','Ant'],['bee','Bee'],['butterfly','Butterfly'],['ladybug','Ladybug'],['grasshopper','Grasshopper'],['dragonfly','Dragonfly'],['mosquito','Mosquito'],['fly','Fly'],['beetle','Beetle'],['cricket','Cricket'],
 ['termite','Termite'],['wasp','Wasp'],['moth','Moth'],['firefly','Firefly'],['caterpillar','Caterpillar'],['cicada','Cicada'],['locust','Locust'],['mantis','Praying Mantis'],['stag','Stag Beetle'],['roach','Cockroach']];
const GXLY=[['Ant, ant, crawling on the ground,','Working hard, marching all around!','Bee, bee, buzzing in the air,','Making honey with love and care!'],
 ['Butterfly, butterfly, wings so bright,','Flying gently in the sunlight!','Ladybug, ladybug, red with dots,','Hiding in gardens and flower pots!'],
 ['Grasshopper, grasshopper, jumping high,','Leaping, hopping up to the sky!','Dragonfly, dragonfly, zoom so fast,','Over the water you fly and dash!'],
 ['Mosquito, mosquito, buzzing near,','Tiny wings that we can hear!','Fly, fly, landing on my hand,','Zooming quickly across the land!'],
 ['Beetle, beetle, shiny shell,','Living in forests where you dwell!','Cricket, cricket, chirping at night,','Singing loudly with all your might!'],
 ['Termite, termite, chewing wood,','Building homes in your neighborhood!','Wasp is flying in the sun,','Building nests, oh what fun!'],
 ['Moth, moth, gentle and shy,','Flying softly under the night sky!','Firefly, firefly, glowing light,','Shining bright in the dark night!'],
 ['Caterpillar, caterpillar, crawling slow,','Soon you\'ll change and start to grow!','Cicada, cicada, singing loud,','Your buzzing sound draws a crowd!'],
 ['Locust, locust, flying in a team,','Moving together like a dream!','Praying mantis, standing tall,','Hands together, watching all!'],
 ['Stag beetle, stag beetle, horns so wide,','Strong and bold with lots of pride!','Cockroach, cockroach, running fast,','Scurrying quickly, gone at last!']];
const GXCHL=['Insects, insects, tiny and small,','Crawling, flying, buzzing all!','Learning their names is so much fun,','Come on kids, let\'s sing as one!'];
const GXFL=['Insects, insects, we learned today,','So many names in a fun bright way!','Crawling, flying, buzzing too,','Goodbye insects, we\'ll miss you!'];
const GXCAPS=[];GXV.forEach((v,k)=>{GXLY[k].forEach((s,l)=>GXCAPS.push([v+l*GXL-.2,v+(l+1)*GXL-.2,s]));if(GXCH.includes(k))GXCHL.forEach((s,l)=>GXCAPS.push([v+(4+l)*GXL-.2,v+(5+l)*GXL-.2+(l===3?.6:0),s]))});GXFL.forEach((s,l)=>GXCAPS.push([GXF+l*GXL-.2,GXF+(l+1)*GXL-.2+(l===3?1.2:0),s]));
const gxb=t=>Math.abs(Math.sin(Math.PI*(t-1.325)/.6));
function bugFace(x,y,r,t,o={}){ell(x,y,r,r,o.head||'#1F2937');const ex=r*.42;[-1,1].forEach(d=>{ell(x+d*ex,y-r*.1,r*.36,r*.42,'#fff');ell(x+d*ex+r*.06,y-r*.04,r*.18,r*.22,'#1F2937');ell(x+d*ex+r*.12,y-r*.14,r*.07,r*.07,'#fff')});
  ell(x-r*.62,y+r*.35,r*.16,r*.1,'rgba(244,114,182,.7)');ell(x+r*.62,y+r*.35,r*.16,r*.1,'rgba(244,114,182,.7)');g.strokeStyle='#fff';g.lineWidth=r*.09;g.lineCap='round';g.beginPath();g.arc(x,y+r*.3,r*.26,.25,Math.PI-.25);g.stroke()}
function antennae(x,y,r,t,c,len=1.4){g.strokeStyle=c;g.lineWidth=r*.1;g.lineCap='round';[-1,1].forEach(d=>{g.beginPath();g.moveTo(x+d*r*.3,y-r*.8);g.quadraticCurveTo(x+d*r*.6,y-r*(1.2*len),x+d*r*.9+Math.sin(t*4+d)*r*.1,y-r*1.5*len);g.stroke();ell(x+d*r*.9+Math.sin(t*4+d)*r*.1,y-r*1.5*len,r*.12,r*.12,c)})}
function wings(x,y,w,h,t,c,sp=20,n=1){g.save();g.globalAlpha=.75;const f=Math.sin(t*sp)*.4;for(let i=0;i<n;i++)[-1,1].forEach(d=>{g.save();g.translate(x,y);g.rotate(d*(.5+f+i*.4));ell(d*w*.6,-h*.5+i*h*.5,w*.6,h,c);g.restore()});g.restore()}
function legs(x,y,len,t,c,n=3,sp=10){g.strokeStyle=c;g.lineWidth=len*.12;g.lineCap='round';for(let i=0;i<n;i++)[-1,1].forEach(d=>{const a=Math.sin(t*sp+i+d)*.3;g.beginPath();g.moveTo(x-len*.5+i*len*.5,y);g.lineTo(x-len*.5+i*len*.5+d*len*.25,y+len*.6+a*len*.2);g.lineTo(x-len*.5+i*len*.5+d*len*.5,y+len);g.stroke()})}
function cuteBug(k,x,y,s,t,o={}){g.save();g.translate(x,y);g.scale(s*(o.dir||1),s);const T=t+(o.ph||0);
  if(k==='ant'){legs(0,10,90,T,'#1F2937',3,12);ell(-90,-10,55,45,'#374151');ell(-10,-20,38,32,'#374151');antennae(80,-60,60,T,'#1F2937');bugFace(80,-60,60,T,{head:'#4B5563'})}
  else if(k==='bee'){wings(-10,-80,50,60,T,'#E0F2FE',30);ell(-20,-10,95,70,'#FACC15');g.save();g.beginPath();g.ellipse(-20,-10,95,70,0,0,7);g.clip();for(let i=0;i<3;i++)rr(-90+i*55,-90,24,170,0,'#1F2937');g.restore();g.fillStyle='#1F2937';g.beginPath();g.moveTo(-112,-10);g.lineTo(-140,0);g.lineTo(-112,8);g.fill();antennae(80,-40,55,T,'#1F2937');bugFace(80,-40,55,T,{head:'#FACC15'})}
  else if(k==='butterfly'||k==='moth'){const c1=k==='moth'?'#D6C3A5':'#F97316',c2=k==='moth'?'#B8A07E':'#A855F7',f=Math.abs(Math.sin(T*(k==='moth'?4:8)));g.save();g.scale(.35+f*.65,1);[-1,1].forEach(d=>{ell(d*90,-60,95,75,c1);ell(d*75,40,65,55,c2);ell(d*90,-60,40,30,k==='moth'?'#EDE3D1':'#FDE047');ell(d*75,40,24,20,'#fff')});g.restore();rr(-14,-80,28,140,14,'#3F2A1E');antennae(0,-100,40,T,'#3F2A1E');bugFace(0,-100,40,T,{head:'#3F2A1E'})}
  else if(k==='ladybug'){legs(-10,30,80,T,'#1F2937',3,8);g.fillStyle='#EF4444';g.beginPath();g.arc(-10,0,100,Math.PI,0);g.quadraticCurveTo(90,60,-10,60);g.quadraticCurveTo(-110,60,-110,0);g.fill();rr(-12,-100,4,160,2,'#1F2937');[[-60,-40],[40,-40],[-50,20],[30,20],[-10,-70]].forEach(([a,b])=>ell(a,b,16,16,'#1F2937'));antennae(100,-20,50,T,'#1F2937');bugFace(100,-20,50,T,{head:'#1F2937'})}
  else if(k==='grasshopper'||k==='locust'||k==='cricket'){const C=k==='grasshopper'?'#22C55E':k==='locust'?'#A3A23A':'#92400E';ell(-30,-30,120,40,C);g.strokeStyle=shade(C,-.25);g.lineWidth=16;g.lineCap='round';g.beginPath();g.moveTo(-40,-30);g.lineTo(-100,-130+(o.jump?Math.sin(T*8)*20:0));g.lineTo(-150,20);g.stroke();legs(30,0,70,T,shade(C,-.25),2,10);
    if(k!=='cricket')wings(-20,-60,60,30,T,'rgba(255,255,255,.7)',k==='locust'?20:6);antennae(100,-50,50,T,shade(C,-.3),k==='cricket'?2.2:1.4);bugFace(100,-50,50,T,{head:C})}
  else if(k==='dragonfly'){wings(-20,-30,90,26,T,'#A5F3FC',22,2);rr(-200,-44,200,24,12,'#0D9488');for(let i=0;i<6;i++)ell(-190+i*32,-32,10,12,'#14B8A6');ell(30,-32,45,40,'#0D9488');bugFace(60,-32,42,T,{head:'#14B8A6'})}
  else if(k==='mosquito'){legs(0,0,110,T,'#64748B',3,6);wings(-10,-50,40,50,T,'#E2E8F0',35);ell(-40,-20,80,26,'#94A3B8');rr(80,-36,70,6,3,'#64748B');bugFace(50,-30,42,T,{head:'#94A3B8'})}
  else if(k==='fly'){legs(0,20,70,T,'#334155',3,10);wings(-10,-50,55,45,T,'#E0F2FE',32);ell(-20,0,75,60,'#334155');bugFace(60,-20,50,T,{head:'#475569'})}
  else if(k==='beetle'||k==='stag'||k==='roach'){const C=k==='beetle'?'#16A34A':k==='stag'?'#7C2D12':'#B45309';legs(-20,30,80,T,shade(C,-.3),3,o.run?20:8);ell(-20,0,110,65,C);rr(-22,-62,4,124,2,shade(C,-.3));ell(-50,-30,30,14,'rgba(255,255,255,.35)');
    if(k==='stag'){g.strokeStyle=shade(C,-.2);g.lineWidth=14;[-1,1].forEach(d=>{g.beginPath();g.moveTo(130,d*20-20);g.quadraticCurveTo(200,d*70-20,220,d*20-20);g.stroke()})}
    antennae(110,-20,48,T,shade(C,-.3),k==='roach'?2.2:1);bugFace(110,-20,48,T,{head:shade(C,-.15)})}
  else if(k==='termite'){legs(0,10,70,T,'#D6A16B',3,10);ell(-80,-10,60,40,'#FDE68A');ell(-10,-15,30,26,'#FCD34D');antennae(60,-40,50,T,'#D6A16B');bugFace(60,-40,50,T,{head:'#D97706'})}
  else if(k==='wasp'){wings(-10,-70,50,55,T,'#E0F2FE',30);ell(-60,-10,75,40,'#FACC15');g.save();g.beginPath();g.ellipse(-60,-10,75,40,0,0,7);g.clip();for(let i=0;i<3;i++)rr(-120+i*45,-60,18,110,0,'#1F2937');g.restore();g.fillStyle='#1F2937';g.beginPath();g.moveTo(-133,-14);g.lineTo(-165,-6);g.lineTo(-133,4);g.fill();ell(20,-12,26,22,'#1F2937');antennae(80,-40,48,T,'#1F2937');bugFace(80,-40,48,T,{head:'#FACC15'})}
  else if(k==='firefly'){glow(-80,10,150,'rgba(253,224,71,'+(.5+.4*Math.sin(T*5))+')');wings(-10,-50,50,40,T,'#E0F2FE',25);ell(-40,0,70,40,'#1F2937');ell(-90,10,40,32,'#FDE047');antennae(60,-30,48,T,'#1F2937');bugFace(60,-30,48,T,{head:'#B91C1C'})}
  else if(k==='caterpillar'){for(let i=0;i<6;i++){const yy=-Math.abs(Math.sin(T*3-i*.6))*20;ell(-200+i*55,yy-30,38,38,i%2?'#84CC16':'#65A30D');ell(-200+i*55,yy+5,8,10,'#365314')}antennae(130,-40,50,T,'#365314');bugFace(130,-40,50,T,{head:'#A3E635'})}
  else if(k==='cicada'){wings(-30,-40,80,40,T,'rgba(255,255,255,.75)',4);ell(-30,0,100,45,'#166534');for(let i=0;i<4;i++)rr(-100+i*35,-10,8,40,4,'#14532D');bugFace(85,-20,52,T,{head:'#16A34A'})}
  else if(k==='mantis'){g.strokeStyle='#16A34A';g.lineWidth=14;g.lineCap='round';legs(-40,40,90,T,'#16A34A',2,5);ell(-80,10,110,28,'#22C55E',-.15);rr(-10,-170,30,190,15,'#22C55E');[-1,1].forEach(d=>{g.beginPath();g.moveTo(10,-120);g.lineTo(50+d*10,-150);g.lineTo(40+d*12,-100+Math.sin(T*2)*5);g.stroke()});g.fillStyle='#22C55E';g.beginPath();g.moveTo(-40,-230);g.lineTo(60,-230);g.lineTo(10,-170);g.fill();bugFace(10,-235,46,T,{head:'#4ADE80'})}
  g.restore()}
const GXBG={ant:'meadow',bee:'flowers',butterfly:'flowers',ladybug:'flowers',grasshopper:'meadow',dragonfly:'pond',mosquito:'pond',fly:'meadow',beetle:'forest',cricket:'night',termite:'log',wasp:'flowers',moth:'night',firefly:'night',caterpillar:'leaf',cicada:'forest',locust:'meadow',mantis:'leaf',stag:'forest',roach:'meadow'};
function gxBg(kind,t){if(kind==='night'){sky('#1E1B4B','#6D28D9');for(let i=0;i<50;i++){g.globalAlpha=.4+.6*Math.abs(Math.sin(t*1.5+i));ell(rnd(i)*W,480+rnd(i+5)*800,2.5,2.5,'#fff')}g.globalAlpha=1;moonFace(820,720,60,t,0,0);hills(t,'#4C1D95','#3B0764','#2E1065');g.fillStyle='#166534';g.fillRect(0,1500,W,420);return}
  sky('#7DD3FC','#E0F2FE');mandalaSun(860,720,56,t);cloud(((t*12)%1500)-300,760,.7);hills(t,'#A3E635','#84CC16','#65A30D');
  if(kind==='forest'){for(let i=0;i<4;i++)folkTree(100+i*290,1500,1.0,t,i)}
  g.fillStyle='#4ADE80';g.fillRect(0,1450,W,470);
  if(kind==='pond'){ell(540,1650,520,160,'#38BDF8');ell(540,1640,440,120,'#7DD3FC');for(let i=0;i<4;i++){ell(200+i*230,1560+(i%2)*120,60,20,'#22C55E')}}
  if(kind==='flowers')for(let i=0;i<12;i++){const x=60+i*88,y=1500+(i%3)*110;g.strokeStyle='#16A34A';g.lineWidth=6;g.beginPath();g.moveTo(x,y+80);g.lineTo(x,y);g.stroke();for(let p=0;p<5;p++){const a=p/5*Math.PI*2+t*.3;ell(x+Math.cos(a)*22,y+Math.sin(a)*22,16,16,['#F472B6','#FBBF24','#A78BFA','#F87171'][i%4])}ell(x,y,12,12,'#FDE047')}
  if(kind==='log'){rr(140,1500,800,170,80,'#92400E');ell(940,1585,70,85,'#D6A16B');for(let r=1;r<4;r++){g.strokeStyle='#B45309';g.lineWidth=4;g.beginPath();g.ellipse(940,1585,r*18,r*22,0,0,7);g.stroke()}}
  if(kind==='leaf'){g.save();g.translate(540,1600);g.rotate(-.1);ell(0,0,480,150,'#22C55E');g.strokeStyle='#15803D';g.lineWidth=10;g.beginPath();g.moveTo(-460,0);g.lineTo(460,0);g.stroke();for(let i=0;i<6;i++){g.beginPath();g.moveTo(-300+i*120,0);g.lineTo(-240+i*120,-100);g.moveTo(-300+i*120,0);g.lineTo(-240+i*120,100);g.stroke()}g.restore()}
  if(kind==='meadow')for(let i=0;i<10;i++)marigold(60+rnd(i)*960,1520+rnd(i+3)*330,.7,['#F472B6','#FBBF24','#F87171','#A78BFA'][i%4])}
function explorer(x,y,s,t,o={}){kid(o.k||0,x,y,{s,t,happy:1,noHat:1,noScarf:1,trunk:o.cheer?1:.5,dir:o.dir||1});if(!o.cheer){g.save();g.translate(x+(o.dir||1)*70*s,y-230*s);g.rotate((o.dir||1)*-.6);g.strokeStyle='#92400E';g.lineWidth=12*s;g.beginPath();g.moveTo(0,0);g.lineTo(0,70*s);g.stroke();g.lineWidth=10*s;g.strokeStyle='#64748B';g.beginPath();g.arc(0,-30*s,32*s,0,7);g.stroke();ell(0,-30*s,28*s,28*s,'rgba(186,230,253,.6)');g.restore()}}
function gxStrip(t,n){const w=W-60,sp=w/10;for(let i=0;i<20;i++){const r=Math.floor(i/10),c=i%10,x=30+sp*(c+.5),y=1790+r*80;ell(x,y,36,36,i<n?'#FFFFFF':'rgba(255,255,255,.35)');g.lineWidth=4;g.strokeStyle=i<n?'#16A34A':'rgba(255,255,255,.5)';g.beginPath();g.arc(x,y,36,0,7);g.stroke();if(i<n){g.save();g.globalAlpha=i===n-1?.6+.4*Math.abs(Math.sin(t*6)):1;cuteBug(GXI[i][0],x,y+8,.17,t);g.restore()}}}
function gxVerse(k,t,v){const L=Math.floor((t-v+.2)/GXL),half=L<2?0:1,idx=k*2+half,[key,name]=GXI[idx],lt=t-v-(half*2)*GXL;
  gxBg(GXBG[key],t);const ent=easeOut(clamp(lt/1.0));let x=lerp(1400,560,ent),y=1300,s=1.65;
  if(key==='bee'||key==='butterfly'||key==='moth'||key==='firefly'||key==='dragonfly'||key==='fly'||key==='wasp'||key==='mosquito'||key==='locust'){x+=Math.sin(t*1.6)*90;y=1130+Math.sin(t*2.3)*60}
  if((key==='grasshopper')&&L%2===1){y=1300-Math.abs(Math.sin(t*Math.PI/.6))*260}
  if(key==='ant'&&L===1){for(let i=0;i<4;i++)cuteBug('ant',((t*120+i*260)%1500)-200,1600,.55,t,{ph:i})}
  if(key==='locust'&&L===1)for(let i=0;i<5;i++)cuteBug('locust',((t*160+i*240)%1500)-200,850+i*70,.4,t,{ph:i});
  if(key==='firefly')for(let i=0;i<8;i++){const a=Math.abs(Math.sin(t*3+i));glow(100+rnd(i)*880,1000+rnd(i+3)*500,30,'rgba(253,224,71,'+a+')')}
  if(key==='bee'&&L===3){g.save();g.translate(250,1560);rr(-80,-90,160,90,20,'#F59E0B');txt('🍯',0,-140,90,null,null);g.restore()}
  if(key==='fly'&&L===3)explorer(300,1700,1.0,t,{k:1,cheer:1});
  cuteBug(key,x,y,s,t,{dir:-1,jump:key==='grasshopper',run:key==='roach'&&L===3});
  if(key==='cricket'||key==='cicada')for(let i=0;i<5;i++){const p=((t*.8+i/5)%1);g.save();g.globalAlpha=1-p;txt(i%2?'♪':'♫',x+80+p*200,y-120-p*200,56,'#FDE047',null);g.restore()}
  if(key==='caterpillar'&&L===3){cuteBug('butterfly',820,900,.6,t)}
  g.save();g.translate(540,860);const p=backOut(prog(t,v+half*2*GXL,v+half*2*GXL+.4));g.scale(p,p);rr(-260,-55,520,110,55,'#16A34A');g.lineWidth=7;g.strokeStyle='#FDE047';g.stroke();txt(name.toUpperCase(),0,4,name.length>10?54:66,'#fff',null);g.restore();
  if(!(key==='fly'&&L===3))explorer(180,1720,.85,t,{k:k%4});gxStrip(t,idx+1)}
function gxChorus(t,c0,learned,final){const L=Math.floor((t-c0+.2)/GXL);gxBg('flowers',t);const n=Math.min(learned,8);
  for(let i=0;i<n;i++){const id=learned-1-i,a=t*.8+i/n*Math.PI*2;cuteBug(GXI[id][0],540+Math.cos(a)*330,1150+Math.sin(a)*230,.75,t,{dir:Math.sin(a)>0?-1:1})}
  [0,1,2,3].forEach(i=>kid(i,180+i*240,1720-gxb(t+i*.2)*30,{s:.8,t,happy:1,noHat:1,noScarf:1,trunk:L%2?1:.5,dir:i<2?1:-1}));gxStrip(t,learned);
  pop(t,c0+L*GXL+.15,final?['We learned 20! 🎉','So many names! 🐞','Crawl, fly, buzz! 🐝','Bye-bye insects! 👋'][L]:['Insects! 🐛','Crawl, fly, buzz! 🐝','So much fun! 🎉','Sing along! 🎤'][L],540,860,64,'#fff','#16A34A');if(final)confetti(t,c0,50)}
function drawInsects(t){g.setTransform(1,0,0,1,0,0);g.fillStyle='#000';g.fillRect(0,0,W,H);
  const vk=GXV.findIndex(v=>t>=v-.2&&t<v+4*GXL-.2);
  if(t<GXV[0]-.2){gxBg('flowers',t);cuteBug('ladybug',560,1300,1.6,t);explorer(180,1720,.85,t)}
  else if(vk>=0)gxVerse(vk,t,GXV[vk]);
  else if(t>=GXF-.2)gxChorus(t,GXF,20,1);
  else{const prev=GXV.filter(v=>v<=t).length-1,c0=GXV[prev]+4*GXL;if(t<c0+4*GXL-.2)gxChorus(t,c0,prev*2+2,0);
    else{gxBg('meadow',t);const nk=GXI[(prev+1)*2];g.save();g.globalAlpha=.35;g.filter='brightness(0)';cuteBug(nk[0],560,1300,1.6,t);g.restore();txt('❓',540,1000,140,null,null);explorer(180,1720,.85,t);gxStrip(t,prev*2+2);pop(t,c0+4*GXL,'Who\'s next? 🔍',540,860,64,'#fff','#7C3AED')}}
  if(t>=GXCARD){const q=easeOut(prog(t,GXCARD,GXCARD+.6));g.save();g.globalAlpha=q*.75;g.fillStyle='#14532D';g.fillRect(0,0,W,H);g.restore();g.save();g.globalAlpha=q;
    popcornLogo(W/2,520,.85*backOut(prog(t,GXCARD,GXCARD+.8)),0);txt('A Popcorn Productions video',W/2,880,46,'#FFE14D',null,'center',600);txt('Bug explorers, well done! 🐞',W/2,990,58,'#fff','#16A34A');
    const sp=backOut(prog(t,GXCARD+.3,GXCARD+1.0));g.save();g.translate(W/2,1140);g.scale(sp,sp);rr(-250,-58,500,116,58,'#E11D48');g.lineWidth=6;g.strokeStyle='#fff';g.stroke();txt('▶  SUBSCRIBE',0,0,54,'#fff',null);g.restore();g.restore()}
  if(t<GXCARD){gxtitle(t);gxcap(t);g.save();g.globalAlpha=.9;popcornLogo(92,172,.24,0);g.restore()}
  if(t<.3){g.fillStyle=`rgba(0,0,0,${1-t/.3})`;g.fillRect(0,0,W,H)}
  const f=prog(t,GXEND-.8,GXEND);if(f>0){g.fillStyle=`rgba(0,0,0,${f})`;g.fillRect(0,0,W,H)}
}
function gxtitle(t){g.save();g.translate(615,170);const p=backOut(prog(t,.1,.9));g.scale(p,p);g.fillStyle='#16A34A';g.beginPath();g.roundRect(-330,-66,660,132,66);g.fill();g.lineWidth=8;g.strokeStyle='#FDE047';g.stroke();txt('Insects Song 🐞🐝🦋',0,2,56,'#FFFFFF',null);g.restore()}
function gxcap(t){const i=GXCAPS.findIndex(([a,b])=>t>=a&&t<b);if(i<0)return;const [a,b,s]=GXCAPS[i];
  const al=Math.min(clamp((t-a)/.1),clamp((b-t)/.1));g.save();g.globalAlpha=al;let fs=62;g.font=`700 ${fs}px Fredoka, Baloo2`;let w=g.measureText(s).width;
  if(w>920){fs=Math.floor(fs*920/w);g.font=`700 ${fs}px Fredoka, Baloo2`;w=g.measureText(s).width}
  const h=120,y0=395;g.fillStyle='rgba(21,128,61,.92)';g.beginPath();g.roundRect(W/2-w/2-45,y0-h/2,w+90,h,40);g.fill();g.lineWidth=6;g.strokeStyle='#FDE047';g.stroke();
  const prg=clamp((t-a)/(GXL*.9));const x=W/2-w/2;g.textAlign='left';g.textBaseline='middle';g.fillStyle='#fff';g.fillText(s,x,y0+2);
  g.save();g.beginPath();g.rect(x,y0-60,w*prg,120);g.clip();g.fillStyle='#FFE14D';g.fillText(s,x,y0+2);g.restore();g.restore()}
window.draw=drawInsects;
