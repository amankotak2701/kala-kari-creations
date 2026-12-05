// ---- Baby Sleep Music (1 hour): calm night scenes, every motion loops every 12 s ----
const TAU=Math.PI*2,LP=12;const ph=(t,p=LP)=>TAU*t/p;
function zz(x,y,t,s=1){for(let k=0;k<3;k++){const p=((t/4+k/3)%1);g.save();g.globalAlpha=(1-p)*.9;txt('z',x+p*60*s+k*10,y-p*150*s,(34+k*10)*s,'#E0F2FE','#1E3A8A');g.restore()}}
function bsSky(t,top='#06122E',mid='#0F2A5C',bot='#1E4D7A'){const sk=g.createLinearGradient(0,0,0,H);sk.addColorStop(0,top);sk.addColorStop(.6,mid);sk.addColorStop(1,bot);g.fillStyle=sk;g.fillRect(0,0,W,H);
  for(let i=0;i<160;i++){const a=.25+.6*Math.abs(Math.sin(ph(t,i%3?6:4)+i*1.7));ell(rnd(i)*W,rnd(i+50)*H*.8,1.2+rnd(i+9)*2.4,1.2+rnd(i+9)*2.4,`rgba(255,255,255,${a})`)}
  for(let i=0;i<9;i++){const a=.35+.6*Math.abs(Math.sin(ph(t,6)+i*.9));starShape(rnd(i+200)*W,rnd(i+300)*H*.55,7+a*7,0,`rgba(253,230,138,${a})`)}}
function baby(x,y,s,t,o={}){g.save();g.translate(x,y);g.scale(s,s);const br=1+Math.sin(ph(t,4))*.02; // gentle breathing
  // blanket body
  g.save();g.scale(1,br);rr(-150,-30,330,120,60,o.blanket||'#93C5FD');for(let i=0;i<6;i++)ell(-110+i*55,30,10,10,'rgba(255,255,255,.55)');g.restore();
  // head
  ell(-150,-20,72,68,'#FCD9B6');ell(-150,-60,78,48,o.cap||'#FBCFE8');ell(-150,-108,18,18,'#fff');
  g.strokeStyle='#7C4A2D';g.lineWidth=5;g.lineCap='round';[-178,-122].forEach(ex=>{g.beginPath();g.arc(ex,-14,12,.25,Math.PI-.25);g.stroke()});
  ell(-150,16,10,6,'#E8846B');ell(-196,8,14,8,'rgba(244,114,182,.45)');ell(-104,8,14,8,'rgba(244,114,182,.45)');
  ell(-80,20,22,20,'#FCD9B6'); // little hand
  g.restore()}
function bsLabel(s,col='rgba(30,58,138,.82)'){g.save();g.translate(960,1010);g.font='700 42px Fredoka, Baloo2';const w=g.measureText(s).width+90;rr(-w/2,-40,w,80,40,col);g.lineWidth=4;g.strokeStyle='#BAE6FD';g.stroke();g.fillStyle='#000';txt(s,0,2,42,'#fff',null);g.restore()}
function bsCorner(){g.save();g.globalAlpha=.9;popcornLogo(100,100,.2,0);txt('Baby Sleep Music · 1 Hour 🌙',1640,64,32,'#E0F2FE',null);g.restore()}
// scene A: moonlit nursery, baby asleep in a crib under a turning mobile
function nursery(t){const gr=g.createLinearGradient(0,0,0,H);gr.addColorStop(0,'#0B1C3D');gr.addColorStop(1,'#132B55');g.fillStyle=gr;g.fillRect(0,0,W,H);
  for(let i=0;i<40;i++)starShape((i%8)*250+((i>>3)%2)*125+60,(i>>3)*170+90,9,0,'rgba(186,230,253,.12)'); // wallpaper
  // window
  g.save();rr(1240,120,520,440,30,'#0A1430');const sk=g.createLinearGradient(0,140,0,540);sk.addColorStop(0,'#071434');sk.addColorStop(1,'#1D3F78');g.fillStyle=sk;g.fillRect(1265,145,470,390);
  for(let i=0;i<26;i++){const a=.3+.6*Math.abs(Math.sin(ph(t,6)+i*2.1));ell(1275+rnd(i+7)*450,155+rnd(i+70)*360,2,2,`rgba(255,255,255,${a})`)}
  glow(1590,280,220,'rgba(254,240,138,.35)');crescent(1590,280,90,'#FEF08A',-.3);
  const cx=((t/LP)%1)*700-120;g.save();g.beginPath();g.rect(1265,145,470,390);g.clip();softCloud(1265+cx,440,.55,'#56678F');softCloud(1265+cx-700,440,.55,'#56678F');g.restore();
  g.fillStyle='#E2E8F0';g.fillRect(1495,145,10,390);g.fillRect(1265,335,470,10);g.lineWidth=14;g.strokeStyle='#CBD5E1';g.strokeRect(1258,138,484,404);
  // curtains
  [[1210,1],[1790,-1]].forEach(([x,d])=>{g.fillStyle='#7DD3FC';g.beginPath();g.moveTo(x-40*d,100);g.quadraticCurveTo(x+60*d+Math.sin(ph(t,6))*6*d,330,x-10*d,640);g.lineTo(x-70*d,640);g.lineTo(x-70*d,100);g.fill()});g.restore();
  // night lamp
  const lp=.75+.25*Math.sin(ph(t,6));glow(330,640,330*lp,'rgba(253,224,71,.32)');rr(300,700,60,120,10,'#F1F5F9');g.fillStyle='#FDE68A';g.beginPath();g.moveTo(250,700);g.lineTo(410,700);g.lineTo(370,600);g.lineTo(290,600);g.fill();rr(200,820,260,30,10,'#A16207');
  // floor + rug
  g.fillStyle='#1E3A5F';g.fillRect(0,900,W,180);ell(900,985,520,70,'#334E7A');ell(900,985,440,52,'#3F5F92');
  // crib
  const CX=900,CY=760;rr(CX-430,CY+150,860,34,17,'#F8FAFC');
  ell(CX,CY+110,400,60,'#E0F2FE');rr(CX-400,CY+60,800,100,40,'#F0F9FF');
  baby(CX+30,CY+40,1.05,t);
  for(let i=0;i<=16;i++){const x=CX-410+i*51.25;rr(x-7,CY+80,14,80,7,'#F8FAFC')}rr(CX-430,CY+66,860,30,15,'#F8FAFC');
  rr(CX-460,CY-120,40,320,20,'#E2E8F0');rr(CX+420,CY-120,40,320,20,'#E2E8F0');ell(CX-440,CY-125,28,28,'#FBCFE8');ell(CX+440,CY-125,28,28,'#FBCFE8');
  // mobile (turns once every 12 s)
  g.strokeStyle='#CBD5E1';g.lineWidth=6;g.beginPath();g.moveTo(CX-440,CY-120);g.lineTo(CX-440,CY-420);g.lineTo(CX-100,CY-420);g.stroke();
  const mx=CX-100,my=CY-420;ell(mx,my,16,16,'#F8FAFC');
  const items=[['star','#FDE047'],['moon','#FEF3C7'],['cloud','#FFFFFF'],['star','#F9A8D4'],['heart','#FCA5A5']];
  items.map((it,i)=>{const a=ph(t)+i*TAU/items.length;return {it,i,a,z:Math.sin(a)}}).sort((p,q)=>p.z-q.z).forEach(({it,i,a,z})=>{
    const x=mx+Math.cos(a)*190,len=110+(i%2)*50,y=my+len+z*10,sc=.85+.15*(z+1)/2;g.save();g.globalAlpha=.75+.25*(z+1)/2;
    g.strokeStyle='rgba(255,255,255,.7)';g.lineWidth=2;g.beginPath();g.moveTo(mx+Math.cos(a)*190,my);g.lineTo(x,y-30);g.stroke();
    g.translate(x,y);g.scale(sc,sc);if(it[0]==='star')starShape(0,0,34,Math.sin(ph(t,6)+i)*.2,it[1]);else if(it[0]==='moon')crescent(0,0,34,it[1],-.4);else if(it[0]==='cloud')softCloud(0,0,.25,it[1]);
    else{g.fillStyle=it[1];g.beginPath();g.moveTo(0,22);g.bezierCurveTo(-40,-6,-20,-36,0,-14);g.bezierCurveTo(20,-36,40,-6,0,22);g.fill()}g.restore()});
  zz(CX-60,CY-40,t,1.1);
  // teddy on the floor
  g.save();g.translate(1500,930);g.scale(.5,.5);const B='#B9824F',L2='#E8C39E';ell(-70,-150,35,35,B);ell(70,-150,35,35,B);ell(0,-100,90,80,B);ell(0,-70,40,30,L2);ell(0,30,110,100,B);ell(0,50,60,60,L2);
  g.strokeStyle='#3A2A2A';g.lineWidth=8;g.lineCap='round';[-32,32].forEach(ex=>{g.beginPath();g.arc(ex,-110,14,.3,Math.PI-.3);g.stroke()});ell(0,-80,12,9,'#3A2A2A');g.restore()}
// scene B: baby asleep on a rocking crescent moon above a calm sea
function moonSea(t){bsSky(t,'#050B24','#13235A','#29407E');
  const sx=((t/LP)%1);[[0,250,1.1,'#34477F'],[.5,420,.8,'#2B3C73']].forEach(([o,y,s,c])=>{const x=((sx+o)%1)*(W+700)-350;softCloud(x,y,s,c)});
  // sea
  const sg=g.createLinearGradient(0,800,0,H);sg.addColorStop(0,'#1E3A8A');sg.addColorStop(1,'#0B1A45');g.fillStyle=sg;g.fillRect(0,800,W,280);
  for(let r=0;r<6;r++)for(let i=0;i<14;i++){const x=(i*160+r*80+(t/LP)*160)%(W+160)-80,y=830+r*42;g.strokeStyle=`rgba(191,219,254,${.25-r*.03})`;g.lineWidth=3;g.beginPath();g.arc(x,y,30,Math.PI*1.15,Math.PI*1.85);g.stroke()}
  // moon reflection
  g.save();g.translate(960,900);g.scale(1,.35);glow(0,0,260+Math.sin(ph(t,4))*20,'rgba(254,240,138,.35)');g.restore()
  const rock=Math.sin(ph(t))*.07,bob=Math.sin(ph(t,6))*10;g.save();g.translate(960,450+bob);g.rotate(rock);
  glow(0,0,430,'rgba(254,240,138,.28)');crescent(0,0,300,'#FEF08A',.35);
  g.save();g.translate(-30,120);g.rotate(-.55);baby(150,-40,.95,t,{blanket:'#C4B5FD',cap:'#A5F3FC'});g.restore();
  g.restore();zz(1120,300+bob,t,1.2);
}
// scene C (music box parts): sleepy lamb and bunny drifting in a hot-air balloon
function balloonNight(t){bsSky(t,'#0C1236','#24306E','#3B4A8C');
  const sx=(t/LP)%1;[[0,820,1.6,'#DCE3FF'],[.33,900,1.2,'#B9C3F0'],[.66,860,1.4,'#CDD5FA']].forEach(([o,y,s,c])=>{const x=((sx+o)%1)*(W+800)-400;softCloud(x,y,s,c)});
  glow(1600,220,260,'rgba(254,240,138,.3)');crescent(1600,220,110,'#FEF08A',-.4);
  const b=Math.sin(ph(t))*18;balloon(820,330+b,1.5,'#93C5FD','#FBCFE8');g.save();g.translate(820,330+b);g.scale(1.5,1.5);sleepBunny(-25,150,.5);sleepLamb(40,180,.38);g.restore();zz(960,470+b,t,1.2);
  [[300,500],[1300,560],[200,250]].forEach(([x,y],i)=>{const a=.5+.5*Math.sin(ph(t,4)+i*2);g.save();g.globalAlpha=.4+.4*a;txt(i%2?'♪':'♫',x,y+Math.sin(ph(t,6)+i)*14,52,'#E0E7FF',null);g.restore()})}
const BSMB={bsmb0:'🎶 Music Box: Firefly Forest Lullaby',bsmb1:'🎶 Music Box: Ocean Dreams Lullaby'};
window.draw=function(t){g.setTransform(1,0,0,1,0,0);const m=window.LMODE;
  if(m==='bs0'){nursery(t);bsCorner();bsLabel('💤 Sleep, baby, sleep…')}
  else if(m==='bs1'){moonSea(t);bsCorner();bsLabel('🌙 Sweet dreams, little one')}
  else if(m==='bsmb0'){fireflyForest(t);bsCorner();bsLabel(BSMB[m],'rgba(6,78,59,.85)')}
  else if(m==='bsmb1'){underSea(t);bsCorner();bsLabel(BSMB[m],'rgba(12,74,110,.85)')}
  else if(m==='bsintro'||m==='bsoutro'){moonSea(t);g.fillStyle='rgba(5,11,36,.45)';g.fillRect(0,0,W,H);const p=m==='bsintro'?backOut(clamp(t/1.0)):1;g.save();g.translate(W/2,H/2);g.scale(p,p);g.translate(-W/2,-H/2);popcornLogo(W/2,190,.4,0);
    if(m==='bsintro'){title3d('BABY SLEEP',W/2,430,160,'#BAE6FD','#0284C7',26,'#0C2A4D');title3d('MUSIC',W/2,610,150,'#FDE68A','#F59E0B',26,'#7C2D12');txt('1 Hour of calm lullabies for babies 🌙💤',W/2,790,54,'#fff',null)}
    else{title3d('SWEET DREAMS!',W/2,450,150,'#BAE6FD','#0284C7',26,'#0C2A4D');txt('A Popcorn Productions video',W/2,620,52,'#FDE68A',null);const sp=backOut(clamp((t-.6)/.8));g.save();g.translate(W/2,780);g.scale(sp,sp);rr(-300,-70,600,140,70,'#E11D48');g.lineWidth=7;g.strokeStyle='#fff';g.stroke();txt('▶  SUBSCRIBE',0,2,66,'#fff',null);g.restore();txt('Good night, little one 🌙',W/2,940,46,'#fff',null)}
    g.restore()}
  else if(m==='thumbA'||m==='thumbB')bsThumb(m)};
// scene C: firefly forest, a fox and her cub asleep under glowing mushrooms
function pine(x,y,h,col){g.fillStyle=col;for(let k=0;k<4;k++){const w=h*(.42-k*.07),yy=y-k*h*.22;g.beginPath();g.moveTo(x-w,yy);g.lineTo(x,yy-h*.42);g.lineTo(x+w,yy);g.fill()}rr(x-h*.03,y-4,h*.06,h*.12,4,col)}
function fox(x,y,s,t,c='#F97316'){g.save();g.translate(x,y);g.scale(s,s*(1+Math.sin(ph(t,4))*.02));
  ell(10,0,150,80,c);ell(120,30,110,45,c,-.2);ell(190,48,46,26,'#FFF7ED',-.2); // body + tail
  ell(-110,-10,72,62,c);g.fillStyle=c;[[-160,-50],[-80,-62]].forEach(([a,b])=>{g.beginPath();g.moveTo(a-24,b+14);g.lineTo(a,b-48);g.lineTo(a+24,b+14);g.fill()});
  ell(-130,20,40,26,'#FFF7ED');ell(-158,16,9,7,'#3A2A2A');g.strokeStyle='#3A2A2A';g.lineWidth=5;g.lineCap='round';[-128,-88].forEach(ex=>{g.beginPath();g.arc(ex,-12,11,.3,Math.PI-.3);g.stroke()});ell(-80,10,12,7,'rgba(244,114,182,.5)');g.restore()}
function fireflyForest(t,noFox){const sk=g.createLinearGradient(0,0,0,H);sk.addColorStop(0,'#04131F');sk.addColorStop(.7,'#0B2E3A');sk.addColorStop(1,'#0F3D3A');g.fillStyle=sk;g.fillRect(0,0,W,H);
  for(let i=0;i<90;i++){const a=.2+.6*Math.abs(Math.sin(ph(t,6)+i*1.3));ell(rnd(i+5)*W,rnd(i+60)*H*.45,1.5,1.5,`rgba(255,255,255,${a})`)}
  glow(1500,200,240,'rgba(253,230,138,.25)');ell(1500,200,80,80,'#FEF3C7');
  for(let i=0;i<12;i++)pine(i*175+40,640+rnd(i)*40,420+rnd(i+3)*160,'#0A2530');
  for(let i=0;i<10;i++)pine(i*210+120,800+rnd(i+9)*30,360+rnd(i+13)*120,'#082029');
  g.fillStyle='#0E3B32';g.beginPath();g.moveTo(0,880);g.quadraticCurveTo(960,800,W,880);g.lineTo(W,H);g.lineTo(0,H);g.fill();
  // glowing mushrooms
  [[560,900,1,'#22D3EE'],[640,920,.7,'#F472B6'],[1350,905,.9,'#A78BFA'],[1420,925,.6,'#22D3EE']].forEach(([x,y,s,c],i)=>{const k=.6+.4*Math.sin(ph(t,6)+i);glow(x,y-50*s,170*s*k,c.replace('#','#')+'55');rr(x-12*s,y-55*s,24*s,60*s,10*s,'#E0F2FE');g.fillStyle=c;g.beginPath();g.ellipse(x,y-55*s,60*s,38*s,0,Math.PI,0);g.fill();ell(x-20*s,y-72*s,7*s,6*s,'rgba(255,255,255,.7)');ell(x+18*s,y-66*s,5*s,4*s,'rgba(255,255,255,.7)')});
  if(!noFox){fox(960,880,1,t);fox(1110,915,.45,t+1,'#FB923C');zz(860,780,t,1.1)}
  // fireflies on closed 12 s paths
  for(let i=0;i<34;i++){const a=ph(t)*(1+(i%3))+i*2.3,x=rnd(i+40)*W+Math.cos(a)*80,y=420+rnd(i+80)*520+Math.sin(a*1+i)*50,k=.5+.5*Math.sin(ph(t,4)*(1+i%2)+i);glow(x,y,26*k+8,'rgba(250,250,140,.55)');ell(x,y,3.5,3.5,`rgba(254,249,195,${.5+.5*k})`)}}
// scene D: under the sea, a baby whale asleep among swaying seaweed and glowing jellyfish
function whale(x,y,s,t){g.save();g.translate(x,y+Math.sin(ph(t,6))*14);g.scale(s,s);g.rotate(Math.sin(ph(t))*.04);
  g.fillStyle='#60A5FA';g.beginPath();g.moveTo(160,-10);g.quadraticCurveTo(250,-20+Math.sin(ph(t,4))*20,300,-80);g.quadraticCurveTo(280,0,320,40);g.quadraticCurveTo(250,30,160,40);g.fill();
  ell(0,0,200,120,'#60A5FA');g.save();g.beginPath();g.ellipse(0,0,200,120,0,0,Math.PI*2);g.clip();ell(-20,95,190,80,'#DBEAFE');for(let i=0;i<5;i++){g.strokeStyle='rgba(147,197,253,.8)';g.lineWidth=5;g.beginPath();g.moveTo(-150+i*50,40);g.lineTo(-140+i*50,110);g.stroke()}g.restore();
  ell(-30,60,50,22,'#3B82F6',.5);g.strokeStyle='#1E3A8A';g.lineWidth=6;g.lineCap='round';g.beginPath();g.arc(-110,-20,16,.3,Math.PI-.3);g.stroke();ell(-120,15,20,11,'rgba(244,114,182,.55)');
  g.beginPath();g.arc(-170,25,16,.2,Math.PI-.6);g.stroke();g.restore()}
function jelly(x,y,s,t,c,i){const p=Math.sin(ph(t,4)+i);g.save();g.translate(x,y+Math.sin(ph(t,6)+i)*30);g.scale(s*(1+p*.06),s*(1-p*.06));glow(0,0,120,c+'44');
  g.fillStyle=c;g.beginPath();g.ellipse(0,0,60,48,0,Math.PI,0);g.quadraticCurveTo(30,8,0,6);g.quadraticCurveTo(-30,8,-60,0);g.fill();
  g.strokeStyle=c;g.lineWidth=5;g.lineCap='round';for(let k=-2;k<=2;k++){g.beginPath();g.moveTo(k*20,4);for(let j=1;j<=5;j++)g.lineTo(k*20+Math.sin(ph(t,3)+j+k)*8,4+j*22);g.stroke()}ell(-18,-22,10,8,'rgba(255,255,255,.6)');g.restore()}
function underSea(t){const sk=g.createLinearGradient(0,0,0,H);sk.addColorStop(0,'#0E4A7A');sk.addColorStop(.6,'#0A2F5C');sk.addColorStop(1,'#071E3D');g.fillStyle=sk;g.fillRect(0,0,W,H);
  for(let i=0;i<6;i++){g.save();g.globalAlpha=.06+.04*Math.sin(ph(t,6)+i);g.fillStyle='#BAE6FD';g.beginPath();const x=200+i*320;g.moveTo(x,0);g.lineTo(x+120,0);g.lineTo(x+320,H);g.lineTo(x+120,H);g.fill();g.restore()}
  g.fillStyle='#C2A878';g.beginPath();g.moveTo(0,960);g.quadraticCurveTo(700,900,W,970);g.lineTo(W,H);g.lineTo(0,H);g.fill();
  [[150,'#10B981'],[260,'#34D399'],[1640,'#10B981'],[1760,'#059669'],[1520,'#34D399']].forEach(([x,c],i)=>{g.strokeStyle=c;g.lineWidth=22;g.lineCap='round';g.beginPath();g.moveTo(x,1000);for(let j=1;j<=6;j++)g.lineTo(x+Math.sin(ph(t,6)+j*.6+i)*26*j/3,1000-j*70);g.stroke()});
  starShape(620,1010,30,.3,'#F97316');starShape(1330,1020,24,-.2,'#F472B6');ell(900,1030,40,16,'#E9D5FF');
  jelly(380,380,1,t,'#F0ABFC',0);jelly(1500,300,.8,t,'#67E8F9',1);jelly(1700,620,.6,t,'#F9A8D4',2);
  whale(940,560,1.25,t);zz(700,420,t,1.2);
  for(let i=0;i<24;i++){const p=((t/6)+rnd(i+3))%1,x=rnd(i+11)*W+Math.sin(ph(t,3)+i)*12,y=1000-p*1050,r=4+rnd(i+20)*10;g.strokeStyle=`rgba(224,242,254,${.6*(1-p)+.1})`;g.lineWidth=2.5;g.beginPath();g.arc(x,y,r,0,TAU);g.stroke()}}
