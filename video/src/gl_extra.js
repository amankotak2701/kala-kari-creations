// ---- Gentle Lullaby (1 hour): four new night scenes, every motion loops every 12 s ----
function glCorner(){g.save();g.globalAlpha=.9;popcornLogo(100,100,.2,0);txt('Gentle Lullaby · 1 Hour 🌙',1650,64,32,'#F5F3FF',null);g.restore()}
function glLabel(s,col){g.save();g.font='700 40px Fredoka, Baloo2';const w=g.measureText(s).width+120;g.translate(60+w/2,1000);g.globalAlpha=.92;
  g.fillStyle=col;g.beginPath();g.moveTo(-w/2,-38);g.lineTo(w/2,-38);g.lineTo(w/2-24,0);g.lineTo(w/2,38);g.lineTo(-w/2,38);g.closePath();g.fill();g.strokeStyle='#FDE68A';g.lineWidth=3;g.setLineDash([10,8]);g.strokeRect(-w/2+10,-28,w-40,56);g.setLineDash([]);g.globalAlpha=1;g.fillStyle='#000';txt(s,-12,2,40,'#FFF7ED',null);g.restore()}
function fullMoon(x,y,r){glow(x,y,r*3,'rgba(255,247,214,.28)');ell(x,y,r,r,'#FFF7D6');ell(x-r*.3,y-r*.2,r*.18,r*.15,'rgba(234,220,170,.7)');ell(x+r*.25,y+r*.3,r*.12,r*.1,'rgba(234,220,170,.7)');ell(x+r*.35,y-r*.35,r*.08,r*.07,'rgba(234,220,170,.7)')}
function puppy(x,y,s,t){g.save();g.translate(x,y);g.scale(s,s*(1+Math.sin(ph(t,4))*.025));const C='#F5E1C8',D='#C08552';
  rr(-40,-40,260,90,45,'#A5B4FC');for(let i=0;i<5;i++)starShape(-10+i*50,5,10,0,'#FEF3C7'); // blanket
  ell(-90,-30,70,62,C);ell(-150,-20,26,52,D,.25);ell(-30,-20,26,52,D,-.25);ell(-90,0,34,24,'#FFF7ED');ell(-90,-10,12,9,'#3F2A1D');ell(-60,-60,20,16,D);
  g.strokeStyle='#3F2A1D';g.lineWidth=5;g.lineCap='round';[-112,-68].forEach(ex=>{g.beginPath();g.arc(ex,-36,10,.3,Math.PI-.3);g.stroke()});ell(-122,-14,10,6,'rgba(244,114,182,.5)');ell(-58,-14,10,6,'rgba(244,114,182,.5)');
  ell(-30,40,22,16,C);g.restore()}
// A: puppy asleep in a little sailboat on a starry lake, paper lanterns drifting up
function starBoat(t){const sk=g.createLinearGradient(0,0,0,700);sk.addColorStop(0,'#1A1040');sk.addColorStop(1,'#3B2A78');g.fillStyle=sk;g.fillRect(0,0,W,700);
  for(let i=0;i<130;i++){const a=.25+.6*Math.abs(Math.sin(ph(t,6)+i*1.9));ell(rnd(i+3)*W,rnd(i+33)*640,1.4+rnd(i)*2,1.4+rnd(i)*2,`rgba(255,255,255,${a})`)}
  fullMoon(1500,210,95);
  g.fillStyle='#24195A';g.beginPath();g.moveTo(0,700);for(let x=0;x<=W;x+=60)g.lineTo(x,640-Math.sin(x/260)*40-Math.sin(x/97)*12);g.lineTo(W,700);g.fill();
  const lk=g.createLinearGradient(0,700,0,H);lk.addColorStop(0,'#2E2470');lk.addColorStop(1,'#120C33');g.fillStyle=lk;g.fillRect(0,700,W,380);
  for(let i=0;i<70;i++){const a=.15+.35*Math.abs(Math.sin(ph(t,4)+i*1.3));ell(rnd(i+3)*W+Math.sin(ph(t,3)+i)*4,700+(700-rnd(i+33)*640)*.55,2,1,`rgba(255,255,255,${a})`)}
  g.save();g.translate(1500,860);g.scale(1,.25);glow(0,0,240,'rgba(255,247,214,.35)');g.restore();
  for(let r=0;r<7;r++)for(let i=0;i<12;i++){const x=(i*180+r*90+(t/LP)*180)%(W+180)-90;g.strokeStyle=`rgba(196,181,253,${.18-r*.02})`;g.lineWidth=2.5;g.beginPath();g.moveTo(x-40,730+r*48);g.quadraticCurveTo(x,722+r*48,x+40,730+r*48);g.stroke()}
  // lanterns (fade in/out so the loop is seamless)
  for(let i=0;i<9;i++){const p=((t/LP)+i/9)%1,x=150+rnd(i+70)*1600+Math.sin(ph(t,6)+i)*20,y=760-p*700,a=Math.sin(Math.PI*p);g.save();g.globalAlpha=a*.9;glow(x,y,60,'rgba(251,191,36,.45)');rr(x-16,y-22,32,40,8,'#FDBA74');rr(x-16,y-22,32,10,5,'#FB923C');g.restore()}
  // boat
  const bob=Math.sin(ph(t,6))*12,rk=Math.sin(ph(t))*.035;g.save();g.translate(820,800+bob);g.rotate(rk);
  g.fillStyle='rgba(18,12,51,.45)';g.beginPath();g.ellipse(0,95,330,30,0,0,TAU);g.fill();
  g.strokeStyle='#E7E5E4';g.lineWidth=10;g.beginPath();g.moveTo(40,20);g.lineTo(40,-380);g.stroke();
  g.fillStyle='#F5F3FF';g.beginPath();g.moveTo(52,-370);g.quadraticCurveTo(230+Math.sin(ph(t,4))*10,-200,250,-20);g.lineTo(52,-20);g.fill();
  [[110,-260,16],[150,-150,20],[95,-90,13]].forEach(([x,y,r])=>starShape(x,y,r,0,'#FDE047'));
  g.fillStyle='#F9A8D4';g.beginPath();g.moveTo(44,-380);g.lineTo(110,-360);g.lineTo(44,-340);g.fill();
  g.fillStyle='#B45309';g.beginPath();g.moveTo(-300,0);g.lineTo(300,0);g.quadraticCurveTo(260,90,150,95);g.lineTo(-150,95);g.quadraticCurveTo(-260,90,-300,0);g.fill();
  g.fillStyle='#92400E';g.fillRect(-290,0,580,18);for(let i=-3;i<=3;i++)ell(i*80,52,9,9,'#FCD34D');
  g.restore();
  g.save();g.translate(820,800+bob);g.rotate(rk);g.save();g.beginPath();g.rect(-400,-300,800,302);g.clip();puppy(80,-20,.95,t);g.restore();g.restore();
  zz(700,620+bob,t,1.1)}
// B: penguin chicks asleep by an igloo under the northern lights, soft snowfall
function chick(x,y,s,t,i){g.save();g.translate(x,y+Math.sin(ph(t,4)+i)*2);g.scale(s,s);ell(0,0,70,64,'#9CA3AF');ell(0,-58,52,48,'#9CA3AF');ell(0,-52,36,30,'#F3F4F6');
  g.strokeStyle='#1F2937';g.lineWidth=5;g.lineCap='round';[-14,14].forEach(ex=>{g.beginPath();g.arc(ex,-56,8,.3,Math.PI-.3);g.stroke()});
  g.fillStyle='#F59E0B';g.beginPath();g.moveTo(-8,-42);g.lineTo(8,-42);g.lineTo(0,-32);g.fill();ell(-26,-44,8,5,'rgba(244,114,182,.5)');ell(26,-44,8,5,'rgba(244,114,182,.5)');ell(-26,58,16,8,'#F59E0B');ell(26,58,16,8,'#F59E0B');g.restore()}
function penguin(x,y,s,t){g.save();g.translate(x,y);g.scale(s,s);ell(0,0,95,150,'#1F2937');ell(0,25,70,120,'#F9FAFB');ell(0,-120,62,58,'#1F2937');ell(-20,-112,18,14,'#F9FAFB');ell(20,-112,18,14,'#F9FAFB');
  g.strokeStyle='#111827';g.lineWidth=5;g.lineCap='round';[-20,20].forEach(ex=>{g.beginPath();g.arc(ex,-114,8,.3,Math.PI-.3);g.stroke()});
  g.fillStyle='#F59E0B';g.beginPath();g.moveTo(-12,-96);g.lineTo(12,-96);g.lineTo(0,-78);g.fill();ell(-90,10,25,80,'#1F2937',.25);ell(90,10,25,80,'#1F2937',-.25);ell(-35,148,30,12,'#F59E0B');ell(35,148,30,12,'#F59E0B');
  ell(-6,-128,32,10,'#FCA5A5',.1);ell(-36,-138,14,14,'#FCA5A5');g.restore()} // little pink scarf-hat bobble
function igloo(t){const sk=g.createLinearGradient(0,0,0,H);sk.addColorStop(0,'#03101F');sk.addColorStop(.6,'#0B2742');sk.addColorStop(1,'#16395A');g.fillStyle=sk;g.fillRect(0,0,W,H);
  for(let i=0;i<120;i++){const a=.25+.55*Math.abs(Math.sin(ph(t,6)+i*1.1));ell(rnd(i+9)*W,rnd(i+90)*560,1.3+rnd(i)*1.8,1.3+rnd(i)*1.8,`rgba(255,255,255,${a})`)}
  // aurora ribbons
  [['rgba(52,211,153,',260,0],['rgba(45,212,191,',330,1.7],['rgba(244,114,182,',200,3.1]].forEach(([c,y0,o])=>{for(let k=0;k<26;k++){const x=k*80-40,y=y0+Math.sin(k*.35+ph(t)+o)*50+Math.sin(k*.17+ph(t,6)+o)*25,h=160+Math.sin(k*.5+ph(t,4)+o)*50;
    const gr=g.createLinearGradient(0,y-h,0,y+30);gr.addColorStop(0,c+'0)');gr.addColorStop(.7,c+'.28)');gr.addColorStop(1,c+'0)');g.fillStyle=gr;g.fillRect(x,y-h,82,h+30)}});
  g.fillStyle='#DBEAFE';g.beginPath();g.moveTo(0,760);g.quadraticCurveTo(500,700,1000,770);g.quadraticCurveTo(1500,830,W,740);g.lineTo(W,H);g.lineTo(0,H);g.fill();
  g.fillStyle='#BFDBFE';g.beginPath();g.moveTo(0,900);g.quadraticCurveTo(900,850,W,920);g.lineTo(W,H);g.lineTo(0,H);g.fill();
  // igloo
  const IX=1380,IY=830;g.fillStyle='#F8FAFC';g.beginPath();g.arc(IX,IY,260,Math.PI,0);g.fill();g.strokeStyle='#CBD5E1';g.lineWidth=4;
  for(let r=1;r<5;r++){const y=IY-r*55,hw=Math.sqrt(Math.max(0,260*260-(r*55)**2));g.beginPath();g.moveTo(IX-hw,y);g.lineTo(IX+hw,y);g.stroke();for(let k=-4;k<=4;k++){const x=IX+k*70+(r%2)*35;if(Math.abs(x-IX)<hw-10){g.beginPath();g.moveTo(x,y);g.lineTo(x,y+55);g.stroke()}}}
  const fl=.8+.2*Math.sin(ph(t,3))*Math.sin(ph(t,2));glow(IX+120,IY-40,200*fl,'rgba(251,191,36,.45)');g.fillStyle='#E2E8F0';g.beginPath();g.arc(IX+120,IY,95,Math.PI,0);g.fill();g.fillStyle='#F59E0B';g.beginPath();g.arc(IX+120,IY,70,Math.PI,0);g.fill();g.fillStyle=`rgba(254,243,199,${.6*fl})`;g.beginPath();g.arc(IX+120,IY,50,Math.PI,0);g.fill();
  penguin(640,760,.9,t);[[470,880,.85],[620,905,.95],[790,885,.8]].forEach(([x,y,s],i)=>chick(x,y,s,t,i));zz(700,560,t,1.1);
  for(let i=0;i<90;i++){const k=1+(i%3),p=((t/LP)*k+rnd(i+5))%1,x=(rnd(i+17)*W+Math.sin(ph(t,4)+i)*25)%W,y=p*(H+40)-20;ell(x,y,2+rnd(i+3)*3,2+rnd(i+3)*3,'rgba(255,255,255,.85)')}}
// C: kitten asleep in a basket by a crackling fireplace, rain on the window
function kitten(x,y,s,t){g.save();g.translate(x,y);g.scale(s,s*(1+Math.sin(ph(t,4))*.025));const C='#F5D0A9',D='#E8A87C';
  ell(0,0,120,70,C);for(let i=-2;i<=2;i++)ell(i*40,-30,10,22,D);ell(110,20,80,24,C,-.3);ell(170,0,22,18,D);
  ell(-95,-20,62,55,C);g.fillStyle=C;[[-135,-55],[-60,-62]].forEach(([a,b])=>{g.beginPath();g.moveTo(a-22,b+20);g.lineTo(a,b-30);g.lineTo(a+22,b+20);g.fill()});ell(-135,-50,9,12,'#FBCFE8');ell(-60,-56,9,12,'#FBCFE8');
  g.strokeStyle='#7C4A2D';g.lineWidth=5;g.lineCap='round';[-118,-72].forEach(ex=>{g.beginPath();g.arc(ex,-22,11,.3,Math.PI-.3);g.stroke()});ell(-95,-4,7,5,'#F472B6');ell(-132,2,11,6,'rgba(244,114,182,.45)');ell(-58,2,11,6,'rgba(244,114,182,.45)');
  g.lineWidth=2;[[-150,-6],[-150,4]].forEach(([a,b])=>{g.beginPath();g.moveTo(a+10,b);g.lineTo(a-30,b-4);g.stroke()});g.restore()}
function fireplace(t){const gr=g.createLinearGradient(0,0,0,H);gr.addColorStop(0,'#2A1838');gr.addColorStop(1,'#3B2340');g.fillStyle=gr;g.fillRect(0,0,W,H);
  for(let y=0;y<900;y+=90)for(let x=(y/90%2)*45;x<W;x+=90)ell(x,y+40,4,4,'rgba(251,207,232,.08)');
  // window with rain
  rr(150,140,460,500,24,'#1E1B4B');const ws=g.createLinearGradient(0,160,0,620);ws.addColorStop(0,'#0F172A');ws.addColorStop(1,'#1E3A5F');g.fillStyle=ws;g.fillRect(172,162,416,456);
  g.save();g.beginPath();g.rect(172,162,416,456);g.clip();fullMoon(470,260,46);for(let i=0;i<60;i++){const p=((t/1.5)+rnd(i+4))%1,x=180+rnd(i+40)*400,y=150+p*500;g.strokeStyle='rgba(191,219,254,.45)';g.lineWidth=2;g.beginPath();g.moveTo(x,y);g.lineTo(x-6,y+26);g.stroke()}g.restore();
  g.fillStyle='#E9D5FF';g.fillRect(375,162,10,456);g.fillRect(172,385,416,10);g.lineWidth=14;g.strokeStyle='#C4B5FD';g.strokeRect(165,155,430,470);rr(130,630,500,30,12,'#A78BFA');
  // fireplace
  const FX=1270;rr(FX-380,330,760,40,12,'#7C2D12');rr(FX-340,370,680,560,20,'#9A3412');for(let r=0;r<10;r++)for(let k=0;k<8;k++){g.strokeStyle='rgba(67,20,7,.35)';g.lineWidth=3;g.strokeRect(FX-340+k*85+(r%2)*42,370+r*56,85,56)}
  rr(FX-220,520,440,410,200,'#1C0A05');
  const fl=k=>.75+.25*Math.sin(ph(t,2)*k+k)*Math.sin(ph(t,3)+k*2);glow(FX,780,420*fl(1),'rgba(251,146,60,.35)');
  [[-70,'#F97316',1],[60,'#FB923C',2],[0,'#FDE047',3],[-20,'#FEF08A',1.5]].forEach(([dx,c,k],i)=>{const h=(i===3?120:220)*fl(k+1);g.fillStyle=c;g.beginPath();g.moveTo(FX+dx-60,880);g.quadraticCurveTo(FX+dx-70+Math.sin(ph(t,1.5)+i)*14,880-h*.6,FX+dx+Math.sin(ph(t,2)+i)*16,880-h);g.quadraticCurveTo(FX+dx+70,880-h*.5,FX+dx+60,880);g.fill()});
  rr(FX-150,870,300,34,17,'#78350F');rr(FX-120,890,240,30,15,'#92400E');
  [[FX-250,320,'#FDE68A'],[FX+250,320,'#BAE6FD']].forEach(([x,y,c],i)=>{rr(x-14,y-60,28,60,6,'#F8FAFC');const f=fl(i+4);glow(x,y-75,60*f,'rgba(253,224,71,.4)');ell(x,y-74,8,14*f,'#FDE047')});
  g.fillStyle='#4C1D95';g.fillRect(0,930,W,150);ell(700,985,460,60,'#7C3AED');ell(700,985,380,44,'#8B5CF6');
  // basket + kitten
  ell(620,950,250,46,'rgba(0,0,0,.25)');g.fillStyle='#B45309';g.beginPath();g.moveTo(400,840);g.lineTo(840,840);g.quadraticCurveTo(820,950,720,950);g.lineTo(520,950);g.quadraticCurveTo(420,950,400,840);g.fill();
  for(let i=0;i<9;i++){g.strokeStyle='#92400E';g.lineWidth=4;g.beginPath();g.moveTo(420+i*50,845);g.lineTo(440+i*45,945);g.stroke()}
  ell(620,840,225,36,'#F9A8D4');kitten(620,800,1.1,t);rr(395,825,450,24,12,'#D97706');
  // yarn ball
  ell(980,930,48,46,'#60A5FA');g.strokeStyle='#3B82F6';g.lineWidth=4;[-20,0,20].forEach(d=>{g.beginPath();g.arc(980+d,930,40,-.8,1.5);g.stroke()});g.beginPath();g.moveTo(1020,950);g.quadraticCurveTo(1080,990,1150,960);g.stroke();
  zz(520,690,t,1.1)}
// D: mother duck and ducklings asleep on a moonlit pond, cattails swaying
function duck(x,y,s,t,i,baby){g.save();g.translate(x,y+Math.sin(ph(t,6)+i)*6);g.scale(s,s);const C=baby?'#FDE047':'#F8FAFC',W2=baby?'#FACC15':'#E5E7EB';
  ell(0,0,110,58,C);ell(60,-18,50,30,W2,.3);ell(-80,-60,48,44,C);g.fillStyle='#F59E0B';g.beginPath();g.ellipse(-130,-52,26,11,0,0,TAU);g.fill();
  g.strokeStyle='#374151';g.lineWidth=5;g.lineCap='round';g.beginPath();g.arc(-88,-66,9,.3,Math.PI-.3);g.stroke();ell(-72,-46,10,6,'rgba(244,114,182,.5)');g.restore()}
function duckPond(t){const sk=g.createLinearGradient(0,0,0,640);sk.addColorStop(0,'#0B1630');sk.addColorStop(1,'#1F3F5C');g.fillStyle=sk;g.fillRect(0,0,W,640);
  for(let i=0;i<110;i++){const a=.25+.6*Math.abs(Math.sin(ph(t,6)+i*1.4));ell(rnd(i+21)*W,rnd(i+12)*560,1.3+rnd(i)*2,1.3+rnd(i)*2,`rgba(255,255,255,${a})`)}
  fullMoon(420,200,85);
  g.fillStyle='#14304A';g.beginPath();g.moveTo(0,640);for(let x=0;x<=W;x+=40)g.lineTo(x,600-Math.abs(Math.sin(x/140))*50-Math.sin(x/53)*10);g.lineTo(W,640);g.fill();
  const pw=g.createLinearGradient(0,640,0,H);pw.addColorStop(0,'#1E4664');pw.addColorStop(1,'#0E2A3F');g.fillStyle=pw;g.fillRect(0,640,W,440);
  g.save();g.translate(420,760);g.scale(1,.3);glow(0,0,260,'rgba(255,247,214,.4)');g.restore();
  for(let i=0;i<6;i++){const w=110-i*12+Math.sin(ph(t,4)+i)*15;g.save();g.globalAlpha=.35-i*.05;ell(420,690+i*26,w,4,'#FFF7D6');g.restore()}
  // lily pads + flowers + sleeping frog
  [[260,980,90],[1650,960,110],[1450,1030,70],[900,1040,80]].forEach(([x,y,r],i)=>{g.save();g.translate(x,y+Math.sin(ph(t,6)+i)*4);ell(0,0,r,r*.35,'#15803D');g.fillStyle='#0E2A3F';g.beginPath();g.moveTo(0,0);g.lineTo(r,-r*.1);g.lineTo(r,r*.12);g.fill();g.restore()});
  [[300,960],[1430,1010]].forEach(([x,y])=>{for(let k=0;k<6;k++){g.save();g.translate(x,y);g.rotate(k*TAU/6);ell(0,-18,9,20,'#F9A8D4');g.restore()}ell(x,y,8,8,'#FDE047')});
  g.save();g.translate(1650,930);ell(0,0,62,42,'#4ADE80');ell(-30,-34,18,18,'#4ADE80');ell(30,-34,18,18,'#4ADE80');g.strokeStyle='#14532D';g.lineWidth=4;g.lineCap='round';[-30,30].forEach(ex=>{g.beginPath();g.arc(ex,-34,8,.3,Math.PI-.3);g.stroke()});ell(0,8,30,18,'#BBF7D0');g.restore();
  // cattails
  for(let i=0;i<9;i++){const x=1720+i*24-(i%3)*10,h=320+rnd(i+2)*120,sw=Math.sin(ph(t,6)+i*.7)*14;g.strokeStyle='#166534';g.lineWidth=7;g.beginPath();g.moveTo(x,860);g.quadraticCurveTo(x+sw*.3,860-h/2,x+sw,860-h);g.stroke();rr(x+sw-9,860-h-6,18,70,9,'#7C2D12')}
  for(let i=0;i<7;i++){const x=40+i*26,h=280+rnd(i+30)*100,sw=Math.sin(ph(t,6)+i)*12;g.strokeStyle='#166534';g.lineWidth=7;g.beginPath();g.moveTo(x,880);g.quadraticCurveTo(x+sw*.3,880-h/2,x+sw,880-h);g.stroke();rr(x+sw-9,880-h-6,18,64,9,'#7C2D12')}
  // ripples around ducks
  for(let i=0;i<3;i++){const p=((t/LP)*2+i/3)%1;g.strokeStyle=`rgba(191,219,254,${.35*(1-p)})`;g.lineWidth=3;g.beginPath();g.ellipse(1000,860,200+p*260,40+p*50,0,0,TAU);g.stroke()}
  duck(900,830,1.1,t,0,0);duck(1120,870,.5,t,1,1);duck(1240,850,.45,t,2,1);duck(1160,800,.42,t,3,1);zz(780,690,t,1.1)}
const GLMB={glmb0:'🎶 Music Box: Little Cloud Lullaby',glmb1:'🎶 Music Box: Starry Boat Lullaby'};
window.draw=function(t){g.setTransform(1,0,0,1,0,0);const m=window.LMODE;
  if(m==='gl0'){starBoat(t);glCorner();glLabel('⛵ Drifting off to dreamland…','rgba(76,29,149,.85)')}
  else if(m==='gl1'){igloo(t);glCorner();glLabel('❄️ Snuggle up, little one','rgba(12,74,110,.85)')}
  else if(m==='glmb0'){fireplace(t);glCorner();glLabel(GLMB[m],'rgba(124,45,18,.85)')}
  else if(m==='glmb1'){duckPond(t);glCorner();glLabel(GLMB[m],'rgba(20,83,45,.85)')}
  else if(m==='glintro'||m==='gloutro'){starBoat(t);g.fillStyle='rgba(18,12,51,.5)';g.fillRect(0,0,W,H);const p=m==='glintro'?backOut(clamp(t/1.0)):1;g.save();g.translate(W/2,H/2);g.scale(p,p);g.translate(-W/2,-H/2);popcornLogo(W/2,190,.4,0);
    if(m==='glintro'){title3d('GENTLE',W/2,430,160,'#DDD6FE','#7C3AED',26,'#2E1065');title3d('LULLABY',W/2,610,160,'#FBCFE8','#EC4899',26,'#831843');txt('1 Hour of soft music for baby sleep 🌙💤',W/2,790,54,'#fff',null)}
    else{title3d('GOOD NIGHT!',W/2,450,150,'#DDD6FE','#7C3AED',26,'#2E1065');txt('A Popcorn Productions video',W/2,620,52,'#FDE68A',null);const sp=backOut(clamp((t-.6)/.8));g.save();g.translate(W/2,780);g.scale(sp,sp);rr(-300,-70,600,140,70,'#E11D48');g.lineWidth=7;g.strokeStyle='#fff';g.stroke();txt('▶  SUBSCRIBE',0,2,66,'#fff',null);g.restore();txt('Sleep tight, little one 🌙',W/2,940,46,'#fff',null)}
    g.restore()}
  else if(m==='glthumbA'||m==='glthumbB')glThumb(m)};
function glThumb(m){}
