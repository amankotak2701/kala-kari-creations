// ---- "Animal Fair" helpers ----
function fairTent(x,y,s,t){g.save();g.translate(x,y);g.scale(s,s);
  for(let k=0;k<8;k++){g.fillStyle=k%2?'#FFFFFF':'#EF4444';g.beginPath();g.moveTo(-260+k*65,0);g.lineTo(-260+(k+1)*65,0);g.lineTo(0,-360);g.closePath();g.fill()}
  g.fillStyle='#FDE047';g.beginPath();for(let k=0;k<9;k++){g.lineTo(-260+k*65,0);g.lineTo(-228+k*65,30)}g.lineTo(260,0);g.fill();
  rr(-6,-430,12,80,4,'#7C3AED');g.fillStyle='#22C55E';g.beginPath();g.moveTo(6,-430);g.lineTo(70,-410+Math.sin(t*5)*6);g.lineTo(6,-392);g.fill();
  rr(-200,0,400,200,0,'#FCA5A5');g.fillStyle='#7F1D1D';g.beginPath();g.moveTo(-60,200);g.lineTo(-60,40);g.quadraticCurveTo(0,10,60,40);g.lineTo(60,200);g.fill();g.restore()}
function ferris(x,y,s,t){g.save();g.translate(x,y);g.scale(s,s);g.strokeStyle='#7C3AED';g.lineWidth=14;g.beginPath();g.moveTo(-140,260);g.lineTo(0,0);g.lineTo(140,260);g.stroke();
  g.save();g.rotate(t*.3);g.strokeStyle='#F472B6';g.lineWidth=10;g.beginPath();g.arc(0,0,220,0,7);g.stroke();for(let k=0;k<8;k++){g.rotate(Math.PI/4);g.strokeStyle='#FBCFE8';g.lineWidth=6;g.beginPath();g.moveTo(0,0);g.lineTo(0,-220);g.stroke()}g.restore();
  for(let k=0;k<8;k++){const a=t*.3+k*Math.PI/4;const cx=Math.sin(a)*220,cy=-Math.cos(a)*220;rr(cx-30,cy,60,44,10,['#EF4444','#F59E0B','#22C55E','#3B82F6'][k%4])}ell(0,0,26,26,'#FDE047');g.restore()}
function bunting(y,t){g.strokeStyle='#92400E';g.lineWidth=4;g.beginPath();g.moveTo(-100,y);g.quadraticCurveTo(540,y+80,1180,y);g.stroke();
  for(let k=0;k<14;k++){const x=-60+k*90,yy=y+Math.sin((k+.5)/14*Math.PI)*68;g.fillStyle=['#EF4444','#FACC15','#22C55E','#3B82F6','#A855F7'][k%5];g.beginPath();g.moveTo(x-28,yy);g.lineTo(x+28,yy);g.lineTo(x,yy+56+Math.sin(t*3+k)*4);g.closePath();g.fill()}}
function balloon(x,y,s,c,t,k=0){g.save();g.translate(x+Math.sin(t*1.5+k)*10,y);g.scale(s,s);g.strokeStyle='#64748B';g.lineWidth=3;g.beginPath();g.moveTo(0,60);g.quadraticCurveTo(14,120,0,180);g.stroke();ell(0,0,50,62,c);ell(-16,-20,12,18,'rgba(255,255,255,.5)');g.fillStyle=c;g.beginPath();g.moveTo(-8,60);g.lineTo(8,60);g.lineTo(0,70);g.fill();g.restore()}
function fairBg(t,o={}){if(o.night){sky('#1E1B4B','#6D28D9');for(let k=0;k<50;k++){g.globalAlpha=.4+.6*Math.abs(Math.sin(t*1.5+k));ell(rnd(k)*W,480+rnd(k+5)*700,2.5,2.5,'#fff')}g.globalAlpha=1;moonFace(860,1000,60,t,0,0)}else{sky(o.dusk?'#FB923C':'#7DD3FC',o.dusk?'#FDE68A':'#E0F2FE');mandalaSun(860,1020,56,t,o.dusk?'#FDBA74':'#FFC94A')}cloud(((t*12)%1500)-300,1070,.7);
  hills(t,'#A3E635','#84CC16','#65A30D');ferris(220,1300,.75,t);fairTent(820,1480,.7,t);g.fillStyle='#4ADE80';g.fillRect(-300,1500,W+600,900);
  g.fillStyle='#FDE68A';g.beginPath();g.ellipse(540,1820,520,150,0,0,Math.PI*2);g.fill();bunting(1180,t)}
function giraffe(x,y,s,t,o={}){g.save();g.translate(x,y-(o.hop||0));g.scale(s*(o.dir||1),s);const C='#FBBF24',P='#B45309';
  [[-70,0],[-40,1],[50,2],[80,3]].forEach(([lx,i])=>{const a=o.walk?Math.sin(t*6+i*1.6)*.25:0;g.save();g.translate(lx,-170);g.rotate(a);rr(-12,0,24,170,10,C);rr(-13,155,26,18,6,'#78350F');g.restore()});
  ell(0,-200,120,70,C);g.save();g.translate(80,-230);g.rotate(-.35+Math.sin(t*2)*.06+(o.dance?Math.sin(t*6)*.15:0));rr(-24,-330,48,340,22,C);
  [[0,-60],[-8,-150],[6,-240],[-4,-300]].forEach(([a,b])=>ell(a,b,14,12,P));ell(30,-350,52,36,C);ell(60,-340,22,16,'#FCD34D');ell(18,-366,7,8,'#1F2937');rr(-6,-410,8,34,4,P);rr(16,-410,8,34,4,P);ell(-2,-412,8,8,P);ell(20,-412,8,8,P);g.restore();
  [[-60,-210],[20,-190],[-10,-240],[60,-220]].forEach(([a,b])=>ell(a,b,18,14,P));g.save();g.translate(-118,-210);g.rotate(Math.sin(t*4)*.4);g.strokeStyle=C;g.lineWidth=8;g.beginPath();g.moveTo(0,0);g.lineTo(-30,60);g.stroke();ell(-32,66,8,12,P);g.restore();g.restore()}
function bear(x,y,s,t,o={}){g.save();g.translate(x,y-(o.hop||0));g.scale(s,s);const C='#92400E',L='#D6A16B';
  rr(-60,-90,44,90,20,C);rr(16,-90,44,90,20,C);ell(0,-170,95,100,C);ell(0,-150,58,62,L);
  [-1,1].forEach(d=>{g.save();g.translate(d*80,-220);g.rotate(d*(o.up?-2.4+Math.sin(t*8)*.2:.4));rr(-20,0,40,100,20,C);g.restore()});
  ell(-55,-345,28,28,C);ell(55,-345,28,28,C);ell(-55,-345,15,15,L);ell(55,-345,15,15,L);ell(0,-300,75,70,C);ell(0,-280,34,26,L);ell(0,-292,12,9,'#1F2937');
  ell(-26,-318,8,10,'#1F2937');ell(26,-318,8,10,'#1F2937');g.strokeStyle='#1F2937';g.lineWidth=4;g.beginPath();g.arc(0,-276,12,.2,Math.PI-.2);g.stroke();
  if(o.hat){g.fillStyle='#EF4444';g.beginPath();g.moveTo(-40,-360);g.lineTo(0,-450);g.lineTo(40,-360);g.closePath();g.fill();ell(0,-452,12,12,'#FDE047')}g.restore()}
function kangaroo(x,y,s,t,o={}){const h=o.hop||0;g.save();g.translate(x,y-h);g.scale(s*(o.dir||1),s);const C='#C2410C',L='#FDBA74';
  g.strokeStyle=C;g.lineWidth=26;g.lineCap='round';g.beginPath();g.moveTo(-60,-60);g.quadraticCurveTo(-170,-20,-200,10);g.stroke();
  ell(-10,-20,70,24,C);ell(0,-150,70,110,C);ell(18,-130,40,70,L);ell(20,-110,28,30,'#FB923C');
  [-1,1].forEach(d=>{g.save();g.translate(30,-200);g.rotate(o.dance?Math.sin(t*8+d)*.6:.6*d);rr(-10,0,20,70,10,C);g.restore()});
  ell(40,-290,48,44,C);ell(80,-280,30,22,L);ell(108,-284,8,6,'#1F2937');ell(46,-302,7,9,'#1F2937');ell(10,-350,16,34,C,-.3);ell(40,-356,16,34,C,.1);ell(10,-350,8,22,L,-.3);
  g.strokeStyle='#7C2D12';g.lineWidth=4;g.beginPath();g.arc(84,-266,10,.2,Math.PI-.2);g.stroke();g.restore()}
function parrot(x,y,s,t,o={}){g.save();g.translate(x,y);g.scale(s*(o.dir||1),s);ell(0,0,46,70,'#EF4444');g.save();g.rotate(Math.sin(t*10)*.3);ell(-30,-10,26,56,'#3B82F6',.4);ell(-36,20,20,40,'#FACC15',.4);g.restore();
  g.fillStyle='#22C55E';g.beginPath();g.moveTo(-10,60);g.lineTo(-30,150);g.lineTo(10,150);g.closePath();g.fill();
  ell(10,-70,40,38,'#EF4444');ell(26,-74,14,14,'#fff');ell(30,-74,7,7,'#1F2937');g.fillStyle='#FDE047';g.beginPath();g.moveTo(40,-66);g.quadraticCurveTo(76,-60,54,-34);g.lineTo(42,-48);g.closePath();g.fill();
  if(o.talk){g.fillStyle='#1F2937';g.beginPath();g.moveTo(44,-48);g.lineTo(58,-38);g.lineTo(46,-36);g.fill()}g.restore()}
function tiger(x,y,s,t,o={}){g.save();g.translate(x,y-(o.hop||0));g.scale(s*(o.dir||1),s);const C='#F97316',W='#FFF7ED',K='#1F2937';
  rr(-60,-100,42,100,18,C);rr(18,-100,42,100,18,C);ell(0,-170,90,100,C);ell(0,-150,52,64,W);for(let k=0;k<4;k++){g.strokeStyle=K;g.lineWidth=8;g.beginPath();g.moveTo(-90,-220+k*30);g.lineTo(-60,-210+k*30);g.moveTo(90,-220+k*30);g.lineTo(60,-210+k*30);g.stroke()}
  [-1,1].forEach(d=>{g.save();g.translate(d*80,-210);g.rotate(d*(o.drum?-.8-Math.max(0,Math.cos(t*Math.PI*2/.6315))*.6:.4));rr(-18,0,36,100,18,C);if(o.drum){rr(-5,90,10,80,5,'#FCD34D');ell(0,170,10,10,'#FCD34D')}g.restore()});
  ell(-55,-345,24,24,C);ell(55,-345,24,24,C);ell(0,-300,74,66,C);ell(0,-280,42,30,W);ell(0,-292,12,8,'#F472B6');ell(-26,-318,8,10,K);ell(26,-318,8,10,K);
  for(let k=0;k<3;k++){g.strokeStyle=K;g.lineWidth=6;g.beginPath();g.moveTo(-20+k*20,-366);g.lineTo(-16+k*16,-340);g.stroke()}g.strokeStyle=K;g.lineWidth=4;g.beginPath();g.arc(0,-276,12,.2,Math.PI-.2);g.stroke();g.restore()}
function panda(x,y,s,t,o={}){g.save();g.translate(x,y-(o.hop||0));g.scale(s,s);const K='#1F2937',W='#FFFFFF';
  rr(-60,-90,44,90,20,K);rr(16,-90,44,90,20,K);ell(0,-170,92,100,W);[-1,1].forEach(d=>{g.save();g.translate(d*80,-230);g.rotate(d*(o.juggle?-2.6+Math.sin(t*8+d)*.3:.4));rr(-20,0,40,100,20,K);g.restore()});
  ell(-55,-345,28,28,K);ell(55,-345,28,28,K);ell(0,-300,76,70,W);ell(-28,-312,20,24,K,-.4);ell(28,-312,20,24,K,.4);ell(-26,-314,6,7,W);ell(26,-314,6,7,W);ell(0,-284,12,9,K);g.strokeStyle=K;g.lineWidth=4;g.beginPath();g.arc(0,-270,12,.2,Math.PI-.2);g.stroke();
  if(o.juggle)for(let k=0;k<3;k++){const a=t*5+k*2.09;ell(Math.cos(a)*110,-470+Math.sin(a)*80,26,26,'#EF4444');ell(Math.cos(a)*110-8,-478+Math.sin(a)*80,7,7,'rgba(255,255,255,.6)')}g.restore()}
function peacock(x,y,s,t,o={}){g.save();g.translate(x,y);g.scale(s,s);const open=o.open??1;
  for(let k=0;k<11;k++){const a=-Math.PI/2+(k-5)*.27*open+Math.sin(t*3)*.03;g.save();g.translate(0,-150);g.rotate(a+Math.PI/2);ell(0,-190,40,160,['#16A34A','#0D9488','#2563EB'][k%3]);ell(0,-300,24,30,'#FDE047');ell(0,-300,14,18,'#1D4ED8');g.restore()}
  ell(0,-120,60,80,'#2563EB');rr(-30,-60,14,70,6,'#F59E0B');rr(16,-60,14,70,6,'#F59E0B');g.save();g.translate(10,-210);rr(-14,-80,28,100,14,'#2563EB');ell(6,-90,32,30,'#2563EB');ell(16,-96,7,8,'#fff');ell(18,-96,4,4,'#1F2937');
  g.fillStyle='#F59E0B';g.beginPath();g.moveTo(34,-88);g.lineTo(54,-82);g.lineTo(34,-76);g.fill();for(let k=0;k<3;k++){g.strokeStyle='#2563EB';g.lineWidth=3;g.beginPath();g.moveTo(0,-118);g.lineTo(-12+k*12,-150);g.stroke();ell(-12+k*12,-152,5,5,'#22C55E')}g.restore();g.restore()}
function hippo(x,y,s,t,o={}){g.save();g.translate(x,y);g.scale(s*(o.dir||1),s);const C='#A78BFA',L='#DDD6FE';
  ell(0,-120,160,110,C);rr(-110,-60,50,60,20,C);rr(60,-60,50,60,20,C);ell(140,-190,110,80,C);ell(190,-160,70,55,L);ell(175,-170,8,6,'#5B21B6');ell(205,-170,8,6,'#5B21B6');
  ell(110,-250,16,16,C);ell(160,-258,16,16,C);ell(118,-230,9,11,'#1F2937');ell(150,-234,9,11,'#1F2937');g.strokeStyle='#5B21B6';g.lineWidth=5;g.beginPath();g.arc(190,-140,26,.2,Math.PI-.2);g.stroke();g.restore()}
function fox(x,y,s,t,o={}){g.save();g.translate(x,y-(o.hop||0));g.scale(s*(o.dir||1),s);const C='#EA580C',W='#FFF7ED';
  g.save();g.translate(-80,-80);g.rotate(Math.sin(t*4)*.3);ell(-60,-30,70,34,C,-.5);ell(-110,-55,26,18,W,-.5);g.restore();
  rr(-50,-90,36,90,16,C);rr(14,-90,36,90,16,C);ell(0,-160,74,90,C);ell(0,-140,40,60,W);[-1,1].forEach(d=>{g.save();g.translate(d*66,-200);g.rotate(d*(o.laugh?-2+Math.sin(t*9)*.3:.4));rr(-16,0,32,90,16,C);g.restore()});
  g.fillStyle=C;g.beginPath();g.moveTo(-60,-300);g.lineTo(-40,-380);g.lineTo(-10,-310);g.fill();g.beginPath();g.moveTo(60,-300);g.lineTo(40,-380);g.lineTo(10,-310);g.fill();
  ell(0,-280,64,56,C);g.fillStyle=W;g.beginPath();g.moveTo(-50,-270);g.quadraticCurveTo(0,-200,50,-270);g.quadraticCurveTo(0,-250,-50,-270);g.fill();ell(0,-236,10,8,'#1F2937');
  if(o.laugh){g.strokeStyle='#1F2937';g.lineWidth=5;g.beginPath();g.arc(-22,-290,9,Math.PI*1.1,Math.PI*1.9);g.stroke();g.beginPath();g.arc(22,-290,9,Math.PI*1.1,Math.PI*1.9);g.stroke()}else{ell(-22,-290,7,9,'#1F2937');ell(22,-290,7,9,'#1F2937')}g.restore()}
function bubblePool(x,y,s,t){g.save();g.translate(x,y);g.scale(s,s);ell(0,0,300,90,'#38BDF8');ell(0,-10,270,70,'#7DD3FC');for(let k=0;k<12;k++){const p=((t*.5+rnd(k))%1);g.save();g.globalAlpha=1-p;g.strokeStyle='#fff';g.lineWidth=3;g.beginPath();g.arc(-220+rnd(k+2)*440,-30-p*260,10+rnd(k)*16,0,7);g.stroke();g.restore()}g.restore()}
