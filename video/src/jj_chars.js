// ---- "Johny Johny Yes Papa" helpers ----
function sugarJar(x,y,s,t,o={}){g.save();g.translate(x,y);g.scale(s,s);const lid=o.open||0;
  g.save();g.globalAlpha=.85;rr(-85,-230,170,230,40,'#E0F2FE');g.restore();g.lineWidth=6;g.strokeStyle='#7DD3FC';g.beginPath();g.roundRect(-85,-230,170,230,40);g.stroke();
  // sugar cubes inside
  const n=o.n??9;for(let k=0;k<n;k++){const cx=-55+(k%3)*55,cy=-40-Math.floor(k/3)*48;rr(cx-22,cy-22,44,40,8,'#FFFFFF');g.lineWidth=3;g.strokeStyle='#CBD5E1';g.strokeRect(cx-20,cy-20,40,36)}
  rr(-70,-150,140,52,14,'#F472B6');txt('SUGAR',0,-123,32,'#fff',null);
  const lx=lerp(-80,-260,lid),ly=lerp(-238,0,lid);g.save();g.translate(lx,ly);g.rotate(Math.sin(lid*Math.PI)*-.6);rr(0,-24,160,30,12,'#EF4444');ell(80,-30,20,12,'#B91C1C');g.restore();g.restore()}
function sugarCube(x,y,s,rot=0){g.save();g.translate(x,y);g.rotate(rot);g.scale(s,s);rr(-24,-24,48,48,8,'#FFFFFF');g.lineWidth=4;g.strokeStyle='#CBD5E1';g.strokeRect(-20,-20,40,40);ell(-8,-8,4,4,'#E2E8F0');ell(8,6,3,3,'#E2E8F0');g.restore()}
function kitchen(t,o={}){const night=o.night||0;
  const wg=g.createLinearGradient(0,0,0,1500);wg.addColorStop(0,night?'#312E81':'#FEF3C7');wg.addColorStop(1,night?'#4338CA':'#FDE68A');g.fillStyle=wg;g.fillRect(-300,0,W+600,1500);
  // tiles
  g.strokeStyle=night?'rgba(255,255,255,.06)':'rgba(180,83,9,.12)';g.lineWidth=3;for(let x=-300;x<W+300;x+=90){g.beginPath();g.moveTo(x,900);g.lineTo(x,1500);g.stroke()}for(let y=900;y<1500;y+=90){g.beginPath();g.moveTo(-300,y);g.lineTo(W+300,y);g.stroke()}
  // window
  g.save();g.beginPath();g.roundRect(620,560,340,300,20);g.clip();if(night){sky('#0B1446','#3E2A78');for(let k=0;k<20;k++){g.globalAlpha=.5+.5*Math.abs(Math.sin(t*2+k));ell(620+rnd(k)*340,560+rnd(k+3)*300,3,3,'#fff')}g.globalAlpha=1;moonFace(880,650,40,t,0,0)}else{sky('#7DD3FC','#E0F2FE');cloud(((t*15)%500)+560,680,.4);ell(790,880,260,60,'#86EFAC')}g.restore();
  g.strokeStyle='#FFFFFF';g.lineWidth=16;g.beginPath();g.roundRect(620,560,340,300,20);g.stroke();g.lineWidth=8;g.beginPath();g.moveTo(790,560);g.lineTo(790,860);g.moveTo(620,710);g.lineTo(960,710);g.stroke();
  // curtains
  g.fillStyle='#F87171';g.beginPath();g.moveTo(600,540);g.quadraticCurveTo(650,700,610,880);g.lineTo(580,880);g.lineTo(580,540);g.fill();g.beginPath();g.moveTo(980,540);g.quadraticCurveTo(930,700,970,880);g.lineTo(1000,880);g.lineTo(1000,540);g.fill();
  // shelf with jars
  rr(60,880,420,22,8,'#92400E');[['#FCD34D',120],['#86EFAC',220],['#F9A8D4',320],['#93C5FD',410]].forEach(([c,x])=>{rr(x-32,800,64,80,16,c);rr(x-36,792,72,16,6,shade(c,-.25))});
  // clock
  ell(250,640,70,70,'#fff');g.lineWidth=8;g.strokeStyle='#F59E0B';g.beginPath();g.arc(250,640,70,0,7);g.stroke();g.strokeStyle='#1F2937';g.lineWidth=6;g.beginPath();g.moveTo(250,640);g.lineTo(250+Math.sin(t*.5)*45,640-Math.cos(t*.5)*45);g.moveTo(250,640);g.lineTo(280,650);g.stroke();
  // counter
  rr(-300,1380,W+600,50,10,'#F5E1C0');g.fillStyle=night?'#7C2D12':'#B45309';g.fillRect(-300,1430,W+600,700);
  for(let k=0;k<6;k++){rr(-60+k*230,1470,200,330,16,night?'#9A3412':'#D97706');ell(40+k*230,1520,14,8,'#FDE68A')}
  // floor
  g.fillStyle=night?'#1E1B4B':'#FBBF24';g.fillRect(-300,1820,W+600,500);
  if(night){g.save();g.globalAlpha=.35;g.fillStyle='#0B1446';g.fillRect(-300,0,W+600,2400);g.restore()}}
function torchBeam(x,y,ang,len=520){g.save();g.translate(x,y);g.rotate(ang);const gr=g.createLinearGradient(0,0,len,0);gr.addColorStop(0,'rgba(254,240,138,.8)');gr.addColorStop(1,'rgba(254,240,138,0)');g.fillStyle=gr;g.beginPath();g.moveTo(0,-10);g.lineTo(len,-150);g.lineTo(len,150);g.lineTo(0,10);g.fill();rr(-50,-16,60,32,10,'#3B82F6');g.restore()}
function speech(x,y,s,col,tail=-1){g.save();g.translate(x,y);g.font=`700 52px Fredoka, Baloo2`;const w=g.measureText(s).width+70;rr(-w/2,-60,w,120,55,'#fff');g.lineWidth=6;g.strokeStyle=col;g.beginPath();g.roundRect(-w/2,-60,w,120,55);g.stroke();
  g.fillStyle='#fff';g.beginPath();g.moveTo(tail*w*.15-25,56);g.lineTo(tail*w*.3,120);g.lineTo(tail*w*.15+25,56);g.fill();txt(s,0,3,52,col,null);g.restore()}
function crumbs(x,y,t){for(let k=0;k<6;k++){const a=t*3+k;ell(x+Math.cos(a*1.7+k)*30,y+Math.sin(a*1.3+k)*12,4,4,'#fff')}}
function toothbrush(x,y,s,rot){g.save();g.translate(x,y);g.rotate(rot);g.scale(s,s);rr(-10,-10,200,20,10,'#38BDF8');rr(150,-34,50,26,6,'#fff');for(let k=0;k<5;k++)rr(152+k*10,-42,6,12,2,'#E0F2FE');g.restore()}
