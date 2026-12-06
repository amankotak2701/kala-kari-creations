// ---- "Are You Sleeping" sung sections: full-song renders (124.033 s) with karaoke captions ----
const AYD=124.0333,AYP=AYD/10;const aph=(t,k=1)=>TAU*t*k/AYP; // all motion periodic in AYD
const AYV=[16.7,49.8,83.0,99.6],AYLL=4.15;
const AYTXT=['Are you sleeping, are you sleeping,','Brother John, Brother John? 🐻','Morning bells are ringing, morning bells are ringing,','Ding, dang, dong! Ding, dang, dong! 🔔'];
const AYLINES=[];AYV.forEach(v=>AYTXT.forEach((s,k)=>AYLINES.push([v+k*AYLL,v+(k+1)*AYLL,s,k])));AYLINES.push([116.2,121.0,'Ding, dang, dong! Ding, dang, dong! 🔔',3]);
function ayLine(t){return AYLINES.find(([a,b])=>t>=a-.15&&t<b-.15)}
function ayRing(t){const L=ayLine(t);if(!L)return .15;return L[3]===3?1:L[3]===2?.6:.2}
function ayCaption(t){const L=ayLine(t);if(!L)return;const [a,b,s]=L;const al=Math.min(clamp((t-a+.15)/.2),clamp((b-.15-t)/.2));const p=clamp((t-a)/(b-a-.5));
  g.save();g.globalAlpha=al;g.font='700 58px Fredoka, Baloo2';const w=g.measureText(s).width;const sc=Math.min(1,1500/w);g.translate(W/2,985);g.scale(sc,sc);
  rr(-w/2-50,-56,w+100,112,56,'rgba(30,27,75,.82)');g.lineWidth=5;g.strokeStyle='#FCD34D';g.stroke();g.textAlign='left';g.textBaseline='middle';g.fillStyle='#fff';g.fillText(s,-w/2,3);
  g.beginPath();g.rect(-w/2,-50,w*p,100);g.clip();g.fillStyle='#FCD34D';g.fillText(s,-w/2,3);g.restore()}
function ayNotes(t,x0,y0){const L=ayLine(t);if(!L||L[3]!==3)return;const [a,b]=L;const words=['Ding!','Dang!','Dong!'];for(let k=0;k<6;k++){const tk=a+k*(b-a-.4)/6,p=(t-tk)/1.4;if(p<0||p>1)continue;
  g.save();g.globalAlpha=Math.sin(Math.PI*p);txt(words[k%3]+' 🎵',x0+(k%3-1)*260,y0-p*120,54+k%3*6,'#FEF3C7','#B45309');g.restore()}}
function bell(x,y,s,sw,c='#FBBF24'){g.save();g.translate(x,y);g.rotate(sw);g.scale(s,s);g.fillStyle=c;g.beginPath();g.moveTo(-40,60);g.quadraticCurveTo(-38,-10,0,-30);g.quadraticCurveTo(38,-10,40,60);g.quadraticCurveTo(0,70,-40,60);g.fill();ell(0,66,9,9,'#B45309');rr(-6,-44,12,16,4,'#92400E');g.restore()}
function bearCub(x,y,s,t){g.save();g.translate(x,y);g.scale(s,s);const br=Math.sin(aph(t,3))*.03;const B='#A0673C',L='#E6BC8F';
  ell(-30,-60,26,26,B);ell(-30,-60,13,13,L);ell(90,-64,26,26,B);ell(90,-64,13,13,L);
  ell(30,0,96,84*(1+br),B);ell(30,26,44,32,L);ell(30,14,14,10,'#3B2416');
  g.strokeStyle='#3B2416';g.lineWidth=6;g.lineCap='round';[-6,66].forEach(ex=>{g.beginPath();g.arc(ex,-14,12,.3,Math.PI-.3);g.stroke()});ell(-24,18,13,7,'rgba(244,114,182,.5)');ell(84,18,13,7,'rgba(244,114,182,.5)');
  g.fillStyle='#60A5FA';g.beginPath();g.moveTo(-60,-58);g.quadraticCurveTo(40,-150,120,-60);g.fill();g.beginPath();g.moveTo(60,-110);g.quadraticCurveTo(180,-140,190,-40);g.lineTo(170,-40);g.quadraticCurveTo(150,-100,80,-95);g.fill();ell(184,-34,20,20,'#fff');for(let k=0;k<4;k++)starShape(-10+k*40,-80+Math.abs(k-1.5)*-8,8,0,'#FEF3C7');g.restore()}
function ayBedroom(t){const gr=g.createLinearGradient(0,0,0,H);gr.addColorStop(0,'#1E1B4B');gr.addColorStop(1,'#312E81');g.fillStyle=gr;g.fillRect(0,0,W,H);
  for(let i=0;i<30;i++)ell((i%6)*340+90+((i/6|0)%2)*170,(i/6|0)*180+80,6,6,'rgba(199,210,254,.10)');
  // window with bell tower
  const WX=1060,WY=110,WW=700,WH=560;rr(WX-24,WY-24,WW+48,WH+48,30,'#C4B5FD');const ws=g.createLinearGradient(0,WY,0,WY+WH);ws.addColorStop(0,'#0B1033');ws.addColorStop(1,'#2E2A70');g.fillStyle=ws;g.fillRect(WX,WY,WW,WH);
  g.save();g.beginPath();g.rect(WX,WY,WW,WH);g.clip();for(let i=0;i<40;i++){const a=.3+.6*Math.abs(Math.sin(aph(t,2)+i));ell(WX+rnd(i+90)*WW,WY+rnd(i+30)*WH*.6,2,2,`rgba(255,255,255,${a})`)}
  ell(WX+590,WY+110,48,48,'#FEF3C7');
  g.fillStyle='#1B1745';g.beginPath();g.moveTo(WX,WY+WH);for(let x=0;x<=WW;x+=40)g.lineTo(WX+x,WY+470-Math.abs(Math.sin(x/120))*40);g.lineTo(WX+WW,WY+WH);g.fill();
  [[WX+80,WY+430,70],[WX+520,WY+440,90],[WX+620,WY+460,60]].forEach(([x,y,h])=>{rr(x,y-h,60,h+80,6,'#2A2463');ell(x+30,y-h+30,10,14,'rgba(253,224,71,.7)')});
  const TX=WX+330;rr(TX-80,WY+170,160,400,10,'#4C4396');rr(TX-100,WY+150,200,30,8,'#5B52AE');g.fillStyle='#5B52AE';g.beginPath();g.moveTo(TX-110,WY+150);g.lineTo(TX,WY+40);g.lineTo(TX+110,WY+150);g.fill();
  rr(TX-60,WY+190,120,130,60,'#1B1745');const R=ayRing(t);const sw=Math.sin(aph(t,8))*.45*R;glow(TX,WY+250,140*R+30,'rgba(253,224,71,.35)');bell(TX,WY+222,1,sw);
  ell(TX,WY+390,44,44,'#E0E7FF');g.strokeStyle='#4C4396';g.lineWidth=5;g.beginPath();g.moveTo(TX,WY+390);g.lineTo(TX,WY+360);g.moveTo(TX,WY+390);g.lineTo(TX+22,WY+398);g.stroke();
  bell(WX+110,WY+340,.6,-sw*.8,'#FCD34D');bell(WX+550,WY+330,.6,sw*.8,'#FCD34D');
  g.restore();g.fillStyle='#C4B5FD';g.fillRect(WX+WW/2-6,WY,12,WH);g.fillRect(WX,WY+WH/2-6,WW,12);
  [[WX-60,1],[WX+WW+60,-1]].forEach(([x,d])=>{g.fillStyle='#F9A8D4';g.beginPath();g.moveTo(x-30*d,60);g.quadraticCurveTo(x+60*d+Math.sin(aph(t))*8*d,380,x,720);g.lineTo(x-80*d,720);g.lineTo(x-80*d,60);g.fill()});
  ayNotes(t,TX,WY+330);
  // bed
  g.fillStyle='#4338CA';g.fillRect(0,900,W,180);rr(120,560,90,420,20,'#92400E');rr(1080,700,80,280,20,'#92400E');ell(165,560,40,40,'#B45309');ell(1120,700,36,36,'#B45309');
  rr(170,760,960,180,40,'#F5F3FF');rr(200,640,260,150,60,'#FFFFFF');
  bearCub(330,690,1.05,t);
  g.save();rr(400,720,700,200,60,'#F472B6');for(let i=0;i<10;i++)starShape(470+i*65,800+(i%2)*40,14,0,'#FDE68A');g.restore();
  // nightstand + candle
  rr(1240,780,200,200,20,'#B45309');rr(1225,770,230,30,12,'#92400E');const fl=.8+.2*Math.sin(aph(t,10))*Math.sin(aph(t,7));glow(1340,690,110*fl,'rgba(253,224,71,.35)');rr(1320,700,40,70,8,'#FEF3C7');ell(1340,690,9,16*fl,'#FBBF24');
  zz(260,560,t,1.1)}
function raccoon(x,y,s,t){g.save();g.translate(x,y);g.scale(s,s);const G='#9CA3AF',D='#4B5563';
  ell(120,10,110,30,G,.1);[0,1,2,3].forEach(k=>ell(70+k*45,10,12,28,D,.1));ell(20,0,100,55,G);ell(-80,-20,62,54,G);g.fillStyle=G;[[-118,-62],[-44,-64]].forEach(([a,b])=>{g.beginPath();g.moveTo(a-20,b+20);g.lineTo(a,b-26);g.lineTo(a+20,b+20);g.fill()});
  ell(-80,-20,58,22,D);ell(-80,0,26,18,'#F3F4F6');ell(-80,-6,9,7,'#111827');g.strokeStyle='#F3F4F6';g.lineWidth=5;g.lineCap='round';[-102,-58].forEach(ex=>{g.beginPath();g.arc(ex,-22,9,.3,Math.PI-.3);g.stroke()});ell(-112,4,9,5,'rgba(244,114,182,.5)');ell(-48,4,9,5,'rgba(244,114,182,.5)');g.restore()}
function chime(x,y,len,sw,c){g.save();g.translate(x,y);g.rotate(sw);g.strokeStyle='rgba(255,255,255,.6)';g.lineWidth=2;g.beginPath();g.moveTo(0,0);g.lineTo(0,len);g.stroke();rr(-9,len,18,90-len*.1,9,c);g.restore()}
function ayHammock(t){const sk=g.createLinearGradient(0,0,0,H);sk.addColorStop(0,'#13103A');sk.addColorStop(.7,'#3B2E6E');sk.addColorStop(1,'#5B3E7A');g.fillStyle=sk;g.fillRect(0,0,W,H);
  for(let i=0;i<120;i++){const a=.25+.6*Math.abs(Math.sin(aph(t,2)+i*1.3));ell(rnd(i+61)*W,rnd(i+23)*650,1.4+rnd(i)*1.8,1.4+rnd(i)*1.8,`rgba(255,255,255,${a})`)}
  glow(960,260,260,'rgba(254,243,199,.25)');ell(960,260,90,90,'#FEF3C7');
  g.fillStyle='#2B1F55';g.beginPath();g.moveTo(0,850);g.quadraticCurveTo(960,760,W,850);g.lineTo(W,H);g.lineTo(0,H);g.fill();
  // two trees
  [[300,1],[1620,-1]].forEach(([x,d])=>{rr(x-40,300,80,700,30,'#5B3A1F');for(let k=0;k<5;k++)ell(x+(k-2)*90*d,260+Math.abs(k-2)*40,170,120,k%2?'#14532D':'#166534')});
  // hammock swinging
  const sw=Math.sin(aph(t))*.05;g.save();g.translate(960,430);g.rotate(sw);g.strokeStyle='#FDE68A';g.lineWidth=6;g.beginPath();g.moveTo(-660,0);g.lineTo(-520,180);g.moveTo(660,0);g.lineTo(520,180);g.stroke();
  g.fillStyle='#F472B6';g.beginPath();g.moveTo(-520,180);g.quadraticCurveTo(0,430,520,180);g.quadraticCurveTo(0,330,-520,180);g.fill();for(let i=0;i<9;i++){g.strokeStyle='#FBCFE8';g.lineWidth=4;g.beginPath();g.moveTo(-420+i*105,200+Math.sin(i/8*Math.PI)*90);g.lineTo(-400+i*100,240+Math.sin(i/8*Math.PI)*120);g.stroke()}
  raccoon(-60,210,1.05,t);g.restore();zz(820,500,t,1.1);
  // wind chimes on the right tree branch
  const R=ayRing(t);rr(1300,330,240,14,7,'#7C2D12');[0,1,2,3,4].forEach(k=>chime(1320+k*50,344,40+k*18,Math.sin(aph(t,9)+k*1.3)*.35*R,['#FDE68A','#A5F3FC','#F9A8D4','#C4B5FD','#BBF7D0'][k]));glow(1420,480,150*R,'rgba(254,243,199,.25)');
  ayNotes(t,960,600);
  // fireflies? no - floating dandelion seeds
  for(let i=0;i<14;i++){const p=((t/AYP)+rnd(i+8))%1,x=rnd(i+3)*W+Math.sin(aph(t,2)+i)*30,y=880-p*700;g.save();g.globalAlpha=Math.sin(Math.PI*p)*.8;ell(x,y,4,4,'#FFF');for(let k=0;k<6;k++){g.strokeStyle='rgba(255,255,255,.7)';g.lineWidth=1.5;g.beginPath();g.moveTo(x,y);g.lineTo(x+Math.cos(k)*10,y+Math.sin(k)*10);g.stroke()}g.restore()}}
function ayCorner(){g.save();g.globalAlpha=.9;popcornLogo(100,100,.2,0);txt('Are You Sleeping · 1 Hour 🔔',1640,64,32,'#EEF2FF',null);g.restore()}
const AYMB={aymb0:'🎶 Music Box: Sleepy Sloth Lullaby',aymb1:'🎶 Music Box: Little Turtle Tide'};
window.draw=function(t){g.setTransform(1,0,0,1,0,0);const m=window.LMODE;
  if(m==='ay0'){ayBedroom(t);ayCorner();ayCaption(t)}
  else if(m==='ay1'){ayHammock(t);ayCorner();ayCaption(t)}
  else if(m==='aymb0'){slothJungle(t);ayCorner();glLabel(AYMB[m],'rgba(20,83,45,.85)')}
  else if(m==='aymb1'){turtleIsland(t);ayCorner();glLabel(AYMB[m],'rgba(49,46,129,.85)')}
  else if(m==='ayintro'||m==='ayoutro'){ayBedroom(20);g.fillStyle='rgba(30,27,75,.55)';g.fillRect(0,0,W,H);const p=m==='ayintro'?backOut(clamp(t/1.0)):1;g.save();g.translate(W/2,H/2);g.scale(p,p);g.translate(-W/2,-H/2);popcornLogo(W/2,180,.4,0);
    if(m==='ayintro'){title3d('ARE YOU',W/2,410,150,'#FDE68A','#F59E0B',26,'#7C2D12');title3d('SLEEPING?',W/2,580,160,'#C7D2FE','#6366F1',26,'#1E1B4B');txt('1 Hour of sleepy songs & lullabies 🔔💤',W/2,770,54,'#fff',null)}
    else{title3d('GOOD NIGHT!',W/2,450,150,'#C7D2FE','#6366F1',26,'#1E1B4B');txt('A Popcorn Productions video',W/2,620,52,'#FDE68A',null);const sp=backOut(clamp((t-.6)/.8));g.save();g.translate(W/2,780);g.scale(sp,sp);rr(-300,-70,600,140,70,'#E11D48');g.lineWidth=7;g.strokeStyle='#fff';g.stroke();txt('▶  SUBSCRIBE',0,2,66,'#fff',null);g.restore();txt('Sweet dreams, Brother John 🐻',W/2,940,46,'#fff',null)}
    g.restore()}
  else if(m==='aythumbA'||m==='aythumbB')ayThumb(m)};
function ayThumb(m){}
