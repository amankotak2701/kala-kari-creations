// ---- "Are You Sleeping" long video: music-box scenes (12 s loops) ----
function sloth(x,y,s,t){g.save();g.translate(x,y);g.scale(s,s);const sw=Math.sin(ph(t))*.04;g.rotate(sw);const B='#A8896C',F='#E7D3B8';
  g.strokeStyle=B;g.lineWidth=34;g.lineCap='round';[[-150,-150],[150,-150]].forEach(([a,b])=>{g.beginPath();g.moveTo(a*.35,-20);g.lineTo(a,b);g.stroke();ell(a,b-6,22,18,'#6B4F3A');g.strokeStyle='#3B2A1D';g.lineWidth=4;for(let k=-1;k<=1;k++){g.beginPath();g.moveTo(a+k*10,b-20);g.quadraticCurveTo(a+k*12,b-40,a+k*6+8,b-44);g.stroke()}g.strokeStyle=B;g.lineWidth=34});
  ell(0,40,110,90,B);ell(0,-40,78,70,B);ell(0,-36,60,50,F);ell(-26,-42,24,14,'#5B4636',.25);ell(26,-42,24,14,'#5B4636',-.25);
  g.strokeStyle='#2B1D14';g.lineWidth=5;[-26,26].forEach(ex=>{g.beginPath();g.arc(ex,-44,9,.3,Math.PI-.3);g.stroke()});ell(0,-20,9,6,'#2B1D14');g.beginPath();g.arc(0,-10,12,.4,Math.PI-.4);g.stroke();
  ell(-44,-14,9,5,'rgba(244,114,182,.45)');ell(44,-14,9,5,'rgba(244,114,182,.45)');ell(-60,120,26,30,B);ell(60,120,26,30,B);g.restore()}
function slothJungle(t){const sk=g.createLinearGradient(0,0,0,H);sk.addColorStop(0,'#071A1F');sk.addColorStop(.6,'#0C2E2C');sk.addColorStop(1,'#123B30');g.fillStyle=sk;g.fillRect(0,0,W,H);
  for(let i=0;i<90;i++){const a=.2+.6*Math.abs(Math.sin(ph(t,6)+i*1.2));ell(rnd(i+44)*W,rnd(i+7)*500,1.4,1.4,`rgba(255,255,255,${a})`)}
  glow(1550,230,300,'rgba(254,249,195,.25)');ell(1550,230,110,110,'#FEF9C3');
  // background leaves
  for(let i=0;i<14;i++){const x=rnd(i+3)*W,y=700+rnd(i+9)*300,r=120+rnd(i+1)*90;g.save();g.translate(x,y);g.rotate(Math.sin(ph(t,6)+i)*.05);ell(0,0,r,r*.45,i%2?'#0F3D33':'#134E3D',rnd(i)*3);g.restore()}
  // branch from left
  g.strokeStyle='#5B3A1F';g.lineWidth=46;g.lineCap='round';g.beginPath();g.moveTo(-50,330);g.quadraticCurveTo(700,260,1350,340);g.stroke();g.lineWidth=20;g.beginPath();g.moveTo(1100,320);g.quadraticCurveTo(1250,240,1300,180);g.stroke();
  [[300,300],[620,280],[1180,320],[1300,190]].forEach(([x,y],i)=>{for(let k=0;k<4;k++){g.save();g.translate(x+k*24,y+8);g.rotate(1.2+k*.5+Math.sin(ph(t,6)+i+k)*.08);ell(0,40,22,52,k%2?'#16A34A':'#22C55E');g.restore()}});
  // vines
  for(let i=0;i<5;i++){const x=180+i*360,len=260+rnd(i+5)*200,sw=Math.sin(ph(t,6)+i)*16;g.strokeStyle='#15803D';g.lineWidth=6;g.beginPath();g.moveTo(x,300);g.quadraticCurveTo(x+sw,300+len/2,x+sw*1.6,300+len);g.stroke();for(let k=1;k<5;k++)ell(x+sw*k/3,300+k*len/5,12,7,'#22C55E',.6)}
  sloth(820,470,1.15,t);zz(940,330,t,1.1);
  // glowing butterflies on 12 s loops
  for(let i=0;i<6;i++){const a=ph(t)+i*TAU/6,x=960+Math.cos(a)*(600+i*30),y=650+Math.sin(a*2)*120+i*20,f=Math.abs(Math.sin(ph(t,1)+i));const c=['#67E8F9','#F0ABFC','#FDE047'][i%3];
    glow(x,y,50,c+'55');g.save();g.translate(x,y);ell(-12,-6,16*(.4+.6*f),12,c,-.4);ell(12,-6,16*(.4+.6*f),12,c,.4);ell(0,0,3,10,'#1F2937');g.restore()}}
function turtle(x,y,s,t){g.save();g.translate(x,y+Math.sin(ph(t,6))*3);g.scale(s,s);
  ell(-130,-10,50,40,'#86EFAC');g.strokeStyle='#14532D';g.lineWidth=5;g.lineCap='round';[-150,-112].forEach(ex=>{g.beginPath();g.arc(ex,-16,9,.3,Math.PI-.3);g.stroke()});ell(-150,6,8,5,'rgba(244,114,182,.5)');
  ell(-60,60,34,20,'#86EFAC');ell(60,60,34,20,'#86EFAC');ell(0,10,120,80,'#16A34A');
  g.fillStyle='#15803D';[[-50,-10],[0,-30],[50,-10],[-25,30],[25,30]].forEach(([a,b])=>{g.beginPath();for(let k=0;k<6;k++){const q=k/6*TAU;g.lineTo(a+Math.cos(q)*26,b+Math.sin(q)*22)}g.fill()});
  g.fillStyle='#FDE68A';g.beginPath();g.moveTo(-180,-30);g.quadraticCurveTo(-130,-90,-80,-30);g.fill();g.beginPath();g.moveTo(-120,-60);g.quadraticCurveTo(-70,-90,-60,-50);g.lineTo(-74,-48);g.fill();ell(-60,-46,12,12,'#fff');g.restore()} // little nightcap
function turtleIsland(t){const sk=g.createLinearGradient(0,0,0,700);sk.addColorStop(0,'#0A0F2C');sk.addColorStop(1,'#33306E');g.fillStyle=sk;g.fillRect(0,0,W,700);
  for(let i=0;i<140;i++){const a=.25+.6*Math.abs(Math.sin(ph(t,4)+i*1.6));ell(rnd(i+51)*W,rnd(i+17)*620,1.3+rnd(i)*2,1.3+rnd(i)*2,`rgba(255,255,255,${a})`)}
  // lighthouse with a turning beam (one turn per 12 s)
  const LX=1600,LY=520;const a=ph(t);g.save();g.globalAlpha=.16*(0.5+0.5*Math.cos(a));g.fillStyle='#FEF9C3';g.beginPath();g.moveTo(LX,LY-230);g.lineTo(LX+Math.cos(a)*1400,LY-230-120);g.lineTo(LX+Math.cos(a)*1400,LY-230+120);g.fill();g.restore();
  g.fillStyle='#1E1B4B';g.beginPath();g.moveTo(1380,720);g.quadraticCurveTo(1600,560,1860,720);g.fill();
  g.fillStyle='#F8FAFC';g.beginPath();g.moveTo(LX-50,560);g.lineTo(LX-34,LY-200);g.lineTo(LX+34,LY-200);g.lineTo(LX+50,560);g.fill();[0,1,2].forEach(k=>{g.fillStyle='#EF4444';g.fillRect(LX-48+k*4,560-60-k*120,96-k*8,40)});
  rr(LX-44,LY-260,88,60,10,'#334155');glow(LX,LY-230,120,'rgba(254,240,138,.6)');ell(LX,LY-230,26,22,'#FEF08A');g.fillStyle='#EF4444';g.beginPath();g.moveTo(LX-56,LY-260);g.lineTo(LX,LY-310);g.lineTo(LX+56,LY-260);g.fill();
  const sea=g.createLinearGradient(0,700,0,H);sea.addColorStop(0,'#2B2A66');sea.addColorStop(1,'#111036');g.fillStyle=sea;g.fillRect(0,700,W,380);
  for(let r=0;r<6;r++)for(let i=0;i<13;i++){const x=(i*170+r*85-(t/LP)*170+W*4)%(W+170)-85;g.strokeStyle=`rgba(199,210,254,${.22-r*.03})`;g.lineWidth=3;g.beginPath();g.arc(x,735+r*55,32,Math.PI*1.15,Math.PI*1.85);g.stroke()}
  // island
  ell(760,860,430,90,'#FCD34D');ell(760,850,400,70,'#FDE68A');
  for(let i=0;i<3;i++){const p=((t/LP)*2+i/3)%1;g.strokeStyle=`rgba(224,231,255,${.4*(1-p)})`;g.lineWidth=3;g.beginPath();g.ellipse(760,880,440+p*120,95+p*30,0,0,Math.PI);g.stroke()}
  // palm tree
  g.strokeStyle='#92400E';g.lineWidth=26;g.beginPath();g.moveTo(1000,830);g.quadraticCurveTo(1050,650,980,470);g.stroke();
  for(let k=0;k<6;k++){g.save();g.translate(980,470);g.rotate(-2.6+k*.9+Math.sin(ph(t,6)+k)*.06);ell(110,0,120,26,'#15803D');g.restore()}ell(990,490,16,16,'#78350F');ell(965,495,16,16,'#78350F');
  turtle(640,800,1,t);zz(560,650,t,1.1);starShape(880,840,22,.4,'#FB923C');ell(470,845,26,12,'#F9A8D4')}
