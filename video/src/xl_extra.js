// ---- Christmas Lullaby (1 hour): six new snowy-night scenes; all motion periodic in 12 s (sleigh scene: 36 s) ----
function xlCorner(){g.save();g.globalAlpha=.9;popcornLogo(100,100,.2,0);txt('Christmas Lullaby · 1 Hour 🎄',1630,64,32,'#F0FDF4',null);g.restore()}
// candy-cane ribbon label
function xlLabel(s){g.save();g.font='700 40px Fredoka, Baloo2';const w=g.measureText(s).width+110;g.translate(W/2,1008);
  g.save();g.beginPath();g.roundRect(-w/2,-38,w,76,38);g.clip();g.fillStyle='#FFF';g.fillRect(-w/2,-38,w,76);g.fillStyle='#DC2626';
  for(let x=-w/2-80;x<w/2+80;x+=44){g.beginPath();g.moveTo(x,-38);g.lineTo(x+22,-38);g.lineTo(x-8,38);g.lineTo(x-30,38);g.fill()}g.restore();
  rr(-w/2+12,-28,w-24,56,28,'rgba(20,83,45,.93)');g.lineWidth=3;g.strokeStyle='#FDE68A';g.stroke();txt(s,0,2,40,'#FFFBEB',null);g.restore()}
function snowfall(t,n,seed,size=1,y0=0,y1=H,x0=0,x1=W){for(let i=0;i<n;i++){const sp=1+Math.floor(rnd(i+seed)*2),p=((t/LP)*sp+rnd(i+seed+90))%1,
  x=x0+rnd(i+seed+7)*(x1-x0)+Math.sin(ph(t,6)+i)*24,y=y0+p*(y1-y0),r=(2+rnd(i+seed+3)*4)*size;ell(x,y,r,r,'rgba(255,255,255,.85)')}}
function stars(t,n,seed,ymax){for(let i=0;i<n;i++){const a=.25+.6*Math.abs(Math.sin(ph(t,6)+i*1.7));ell(rnd(i+seed)*W,rnd(i+seed+50)*ymax,1.3+rnd(i)*1.6,1.3+rnd(i)*1.6,`rgba(255,255,255,${a})`)}}
function snowPine(x,y,h,col='#14532D'){pine(x,y,h,col);g.fillStyle='#F8FAFC';for(let k=0;k<4;k++){const w=h*(.42-k*.07),yy=y-k*h*.22;g.beginPath();g.moveTo(x-w*.55,yy-h*.17);g.lineTo(x,yy-h*.42);g.lineTo(x+w*.55,yy-h*.17);g.quadraticCurveTo(x,yy-h*.27,x-w*.55,yy-h*.17);g.fill()}}
function closedEye(x,y,r,col='#2B1D14'){g.strokeStyle=col;g.lineWidth=5;g.lineCap='round';g.beginPath();g.arc(x,y,r,.3,Math.PI-.3);g.stroke()}
function lights(pts,t,r=9){const C=['#F87171','#FDE047','#60A5FA','#4ADE80','#F472B6'];pts.forEach(([x,y],i)=>{const a=.45+.55*Math.abs(Math.sin(ph(t,4)+i*1.3));g.globalAlpha=a;glow(x,y,r*3.2,C[i%5]+'88');ell(x,y,r,r*1.2,C[i%5]);g.globalAlpha=1})}
// little reindeer curled up asleep (brown nose, scarf)
function reindeer(x,y,s,t){g.save();g.translate(x,y);g.scale(s,s*(1+Math.sin(ph(t,4))*.025));const B='#A16207',L='#FDE7C4',D='#713F12';
  ell(40,10,150,80,B);ell(60,30,90,46,L);ell(150,40,40,26,B,.3);ell(-60,60,46,22,D);ell(130,70,46,20,D);
  g.strokeStyle='#7C4A1E';g.lineWidth=11;g.lineCap='round';[[-140,-1],[-80,1]].forEach(([ax,d])=>{g.beginPath();g.moveTo(ax,-90);g.lineTo(ax+d*20,-160);g.stroke();g.beginPath();g.moveTo(ax+d*10,-120);g.lineTo(ax+d*44,-136);g.stroke();g.beginPath();g.moveTo(ax+d*18,-150);g.lineTo(ax-d*4,-182);g.stroke()});
  ell(-110,-40,72,60,B);ell(-160,-70,30,14,B,-.6);ell(-58,-78,30,14,B,.6);ell(-140,-10,40,28,L);ell(-150,-18,13,10,'#3B2414');
  closedEye(-128,-48,9);closedEye(-88,-46,9);ell(-80,-20,9,5,'rgba(244,114,182,.5)');
  rr(-170,10,120,26,13,'#DC2626');rr(-90,20,30,60,12,'#B91C1C');for(let k=0;k<4;k++)rr(-160+k*28,12,10,22,4,'#FEE2E2');g.restore()}
// A: log cabin in the snow, reindeer asleep in front
function snowCabin(t){const sk=g.createLinearGradient(0,0,0,H);sk.addColorStop(0,'#0B1A3A');sk.addColorStop(.55,'#1E3A6B');sk.addColorStop(1,'#3C5F94');g.fillStyle=sk;g.fillRect(0,0,W,H);
  stars(t,110,5,560);crescent(300,190,80,'#FEF3C7',-.4);glow(300,190,240,'rgba(254,243,199,.18)');
  g.fillStyle='#C7D7EE';g.beginPath();g.moveTo(0,640);for(let x=0;x<=W;x+=40)g.lineTo(x,600-Math.sin(x/300)*50);g.lineTo(W,H);g.lineTo(0,H);g.fill();
  [[120,640,260],[260,660,200],[1720,630,280],[1840,650,220],[1600,660,180]].forEach(([x,y,h])=>snowPine(x,y,h));
  // cabin
  g.save();g.translate(1080,610);rr(-260,-200,520,230,10,'#7C4A1E');for(let k=0;k<6;k++){rr(-260,-196+k*38,520,6,3,'#5B3413')}
  rr(110,-330,60,120,6,'#57534E');
  for(let i=0;i<5;i++){const p=((t/LP)*2+i/5)%1;g.globalAlpha=(1-p)*.5*Math.min(1,p*6);ell(140+p*90+Math.sin(ph(t,6)+i)*14,-350-p*240,26+p*40,22+p*30,'#CBD5E1');g.globalAlpha=1}
  g.fillStyle='#F1F5F9';g.beginPath();g.moveTo(-310,-190);g.lineTo(0,-370);g.lineTo(310,-190);g.lineTo(290,-170);g.lineTo(0,-340);g.lineTo(-290,-170);g.fill();
  g.fillStyle='#7F1D1D';g.beginPath();g.moveTo(-285,-195);g.lineTo(0,-340);g.lineTo(285,-195);g.fill();g.fillStyle='#F8FAFC';g.beginPath();g.moveTo(-300,-195);g.lineTo(0,-360);g.lineTo(300,-195);g.quadraticCurveTo(0,-300,-300,-195);g.fill();
  const wl=.85+.15*Math.sin(ph(t,3));[-170,90].forEach(wx=>{glow(wx+40,-90,150*wl,'rgba(253,186,116,.45)');rr(wx,-140,90,90,8,'#FCD34D');g.strokeStyle='#5B3413';g.lineWidth=7;g.strokeRect(wx,-140,90,90);g.beginPath();g.moveTo(wx+45,-140);g.lineTo(wx+45,-50);g.moveTo(wx,-95);g.lineTo(wx+90,-95);g.stroke();rr(wx-8,-52,106,14,6,'#F8FAFC')});
  rr(-40,-150,80,180,8,'#5B3413');g.lineWidth=14;g.strokeStyle='#15803D';g.beginPath();g.arc(0,-100,24,0,TAU);g.stroke();ell(0,-78,8,8,'#DC2626');
  lights(Array.from({length:13},(_,k)=>[-290+k*48,-180+Math.abs(k-6)*-14+90]).map(([x,y])=>[x,y-90]),t,7);g.restore();
  g.fillStyle='#E2E8F0';g.beginPath();g.moveTo(0,H);g.lineTo(0,760);for(let x=0;x<=W;x+=40)g.lineTo(x,700+Math.sin(x/240)*30);g.lineTo(W,H);g.fill();
  reindeer(620,820,1.1,t);zz(500,690,t,1);snowfall(t,90,11)}
// polar bear cub asleep on an ice floe under northern lights
function polarCub(x,y,s,t){g.save();g.translate(x,y);g.scale(s,s*(1+Math.sin(ph(t,4))*.025));const C='#F8FAFC',S='#CBD5E1';
  ell(40,0,170,90,C);ell(40,40,170,50,S);ell(-110,-10,80,66,C);ell(-160,-62,22,20,C);ell(-62,-66,22,20,C);ell(-160,-62,11,10,S);ell(-62,-66,11,10,S);
  ell(-125,15,36,26,'#E2E8F0');ell(-128,4,12,9,'#1F2937');closedEye(-140,-22,9,'#1F2937');closedEye(-94,-22,9,'#1F2937');ell(-80,0,9,5,'rgba(244,114,182,.5)');
  ell(-40,60,50,26,C);ell(110,62,50,26,C);g.save();g.translate(-112,-78);g.rotate(-.35);g.fillStyle='#DC2626';g.beginPath();g.moveTo(-50,0);g.quadraticCurveTo(10,-40,70,-70);g.quadraticCurveTo(40,-20,50,0);g.fill();ell(72,-70,14,14,'#FFF');rr(-58,-10,116,24,12,'#FFF');g.restore();g.restore()}
function auroraNight(t){const sk=g.createLinearGradient(0,0,0,H);sk.addColorStop(0,'#020617');sk.addColorStop(.6,'#0B2545');sk.addColorStop(1,'#13315C');g.fillStyle=sk;g.fillRect(0,0,W,H);stars(t,140,21,600);
  g.save();g.globalCompositeOperation='lighter';[['74,222,128',140,0],['45,212,191',230,2],['192,132,252',90,4]].forEach(([c,y0,o],k)=>{for(let x=0;x<W;x+=6){const y=y0+Math.sin(x/260+ph(t)+o)*60+Math.sin(x/120-ph(t,6)+o)*24,h=170+Math.sin(x/180+ph(t,4)+o)*70;
    const gr=g.createLinearGradient(0,y,0,y+h);gr.addColorStop(0,`rgba(${c},0)`);gr.addColorStop(.5,`rgba(${c},.16)`);gr.addColorStop(1,`rgba(${c},0)`);g.fillStyle=gr;g.fillRect(x,y,7,h)}});g.restore();
  g.fillStyle='#1E3A5F';g.beginPath();g.moveTo(0,640);[[200,560],[380,620],[560,520],[760,630],[1300,630],[1500,540],[1700,600],[1920,560]].forEach(([a,b])=>g.lineTo(a,b));g.lineTo(W,680);g.lineTo(0,680);g.fill();
  g.fillStyle='#E0F2FE';[[200,560],[560,520],[1500,540]].forEach(([a,b])=>{g.beginPath();g.moveTo(a-60,b+40);g.lineTo(a,b);g.lineTo(a+60,b+40);g.fill()});
  const sea=g.createLinearGradient(0,680,0,H);sea.addColorStop(0,'#0E3A5C');sea.addColorStop(1,'#061A2E');g.fillStyle=sea;g.fillRect(0,680,W,400);
  for(let r=0;r<6;r++)for(let i=0;i<10;i++){const x=(i*220+r*110+(t/LP)*220)%(W+220)-110;g.strokeStyle=`rgba(125,211,252,${.2-r*.025})`;g.lineWidth=2.5;g.beginPath();g.moveTo(x-40,720+r*55);g.quadraticCurveTo(x,712+r*55,x+40,720+r*55);g.stroke()}
  const by=Math.sin(ph(t,6))*6;g.save();g.translate(0,by);ell(960,860,460,70,'#BAE6FD');ell(960,840,440,60,'#F0F9FF');polarCub(940,770,1.1,t);zz(760,640,t,1);g.restore();
  for(let i=0;i<8;i++){const x=rnd(i+40)*W,y=740+rnd(i+41)*300;ell(x+Math.sin(ph(t,6)+i)*10,y,40,10,'rgba(240,249,255,.8)')}
  snowfall(t,50,31,.8)}
// cosy room: twinkling Christmas tree, teddy asleep among presents, snowy window
function teddy(x,y,s,t){g.save();g.translate(x,y);g.scale(s,s*(1+Math.sin(ph(t,4))*.02));const B='#B45309',L='#FCD9A8';
  ell(0,60,90,80,B);ell(0,70,52,48,L);ell(-80,120,36,28,B);ell(80,120,36,28,B);ell(-80,40,26,48,B,.5);ell(80,40,26,48,B,-.5);
  g.save();g.rotate(-.18);ell(0,-50,70,62,B);ell(-56,-100,24,24,B);ell(56,-100,24,24,B);ell(-56,-100,12,12,L);ell(56,-100,12,12,L);ell(0,-30,30,22,L);ell(0,-38,10,8,'#3B2414');closedEye(-24,-58,9);closedEye(24,-58,9);g.restore();
  g.beginPath();g.moveTo(-30,0);g.lineTo(30,0);g.lineTo(0,18);g.fillStyle='#DC2626';g.fill();ell(-22,6,18,12,'#DC2626');ell(22,6,18,12,'#DC2626');g.restore()}
function present(x,y,w,h,c,rb){rr(x,y,w,h,6,c);rr(x+w/2-8,y,16,h,0,rb);rr(x,y+h*.3,w,14,0,rb);ell(x+w/2-16,y-6,18,10,rb,.4);ell(x+w/2+16,y-6,18,10,rb,-.4)}
function treeRoom(t){g.fillStyle='#3B1D2E';g.fillRect(0,0,W,H);for(let x=0;x<W;x+=120){rr(x+56,0,8,780,0,'rgba(255,255,255,.04)')}
  // window
  g.save();g.translate(470,330);const wg=g.createLinearGradient(0,-230,0,230);wg.addColorStop(0,'#0B1A3A');wg.addColorStop(1,'#2E4C7E');rr(-230,-230,460,460,16,wg);
  g.save();g.beginPath();g.rect(-230,-230,460,460);g.clip();g.translate(-470,-330);stars(t,40,61,330);fullMoon(580,220,46);g.fillStyle='#E2E8F0';g.beginPath();g.moveTo(240,560);g.quadraticCurveTo(470,470,700,540);g.lineTo(700,560);g.fill();snowPine(330,540,140);snowPine(620,545,110);snowfall(t,40,71,.8,90,560,240,700);g.restore();
  g.strokeStyle='#F5F0E6';g.lineWidth=18;g.strokeRect(-230,-230,460,460);g.lineWidth=10;g.beginPath();g.moveTo(0,-230);g.lineTo(0,230);g.moveTo(-230,0);g.lineTo(230,0);g.stroke();rr(-260,222,520,30,8,'#F5F0E6');
  g.strokeStyle='#15803D';g.lineWidth=16;g.beginPath();g.moveTo(-240,-230);g.quadraticCurveTo(0,-150,240,-230);g.stroke();[-120,0,120].forEach(x=>ell(x,-180+Math.abs(x)*.35,10,10,'#DC2626'));g.restore();
  // floor + rug
  g.fillStyle='#6B3A1F';g.fillRect(0,780,W,300);for(let k=0;k<5;k++)rr(0,800+k*56,W,4,0,'rgba(0,0,0,.15)');ell(1100,930,620,110,'#7F1D1D');ell(1100,930,560,90,'#991B1B');g.setLineDash([16,12]);g.strokeStyle='#FDE68A';g.lineWidth=4;g.beginPath();g.ellipse(1100,930,580,98,0,0,TAU);g.stroke();g.setLineDash([]);
  // tree
  const tx=1300,ty=860;rr(tx-30,ty-40,60,70,6,'#5B3413');rr(tx-90,ty+10,180,40,8,'#B91C1C');
  for(let k=0;k<4;k++){const w=330-k*70,yy=ty-30-k*150;g.fillStyle=k%2?'#166534':'#15803D';g.beginPath();g.moveTo(tx-w,yy);g.quadraticCurveTo(tx,yy+40,tx+w,yy);g.lineTo(tx,yy-260);g.fill()}
  g.strokeStyle='rgba(253,230,138,.8)';g.lineWidth=5;for(let k=0;k<4;k++){const w=280-k*70,yy=ty-90-k*150;g.beginPath();g.moveTo(tx-w,yy);g.quadraticCurveTo(tx,yy+60,tx+w,yy-30);g.stroke()}
  const pts=[];for(let k=0;k<4;k++){const w=280-k*70,yy=ty-90-k*150;for(let j=0;j<7;j++){const u=j/6;pts.push([tx-w+u*2*w,yy+Math.sin(u*Math.PI)*30-u*30])}}lights(pts,t,9);
  [[tx-150,ty-180,'#DC2626'],[tx+120,ty-260,'#2563EB'],[tx-60,ty-420,'#EAB308'],[tx+70,ty-520,'#DC2626'],[tx+190,ty-120,'#EAB308']].forEach(([x,y,c])=>{ell(x,y,20,20,c);ell(x-6,y-6,6,6,'rgba(255,255,255,.6)')});
  const sg=.8+.2*Math.sin(ph(t,4));glow(tx,ty-660,170*sg,'rgba(253,224,71,.45)');starShape(tx,ty-660,56,0,'#FDE047');starShape(tx,ty-660,34,0,'#FEF9C3');
  present(tx-300,ty-10,150,110,'#2563EB','#FDE047');present(tx+180,ty+10,170,90,'#16A34A','#DC2626');present(tx-120,ty+40,120,70,'#DB2777','#F8FAFC');
  teddy(820,800,1,t);zz(900,620,t,1);
  // stocking on the wall
  g.save();g.translate(860,200+Math.sin(ph(t,6))*3);rr(-40,0,80,140,10,'#DC2626');ell(-10,140,70,44,'#DC2626');rr(-50,-10,100,40,16,'#F8FAFC');g.restore()}
// magical snow globe with a tiny village inside
function snowGlobe(t){const bg=g.createRadialGradient(W/2,420,100,W/2,540,1100);bg.addColorStop(0,'#1E3A8A');bg.addColorStop(1,'#020617');g.fillStyle=bg;g.fillRect(0,0,W,H);
  for(let i=0;i<26;i++){const a=.15+.25*Math.abs(Math.sin(ph(t,6)+i));glow(rnd(i+80)*W,rnd(i+81)*H,40+rnd(i+82)*60,`rgba(${['253,224,71','248,113,113','96,165,250','74,222,128'][i%4]},${a})`)}
  const cx=W/2,cy=470,R=360;rr(cx-330,cy+290,660,140,30,'#7C2D12');rr(cx-300,cy+300,600,30,15,'#9A3412');rr(cx-360,cy+410,720,50,20,'#5B210C');
  for(let k=0;k<7;k++)starShape(cx-270+k*90,cy+370,16,0,'#FDE68A');
  g.save();g.beginPath();g.arc(cx,cy,R,0,TAU);g.clip();const ig=g.createLinearGradient(0,cy-R,0,cy+R);ig.addColorStop(0,'#1D4ED8');ig.addColorStop(1,'#93C5FD');g.fillStyle=ig;g.fillRect(cx-R,cy-R,2*R,2*R);
  ell(cx,cy+300,R*1.2,170,'#F8FAFC');
  [[-180,170,120,'#DC2626','#7F1D1D'],[0,140,150,'#FBBF24','#B45309'],[180,175,110,'#22C55E','#14532D']].forEach(([dx,dy,s,c,rf],i)=>{const x=cx+dx,y=cy+dy;rr(x-s/2,y-s*.7,s,s*.7,4,c);g.fillStyle=rf;g.beginPath();g.moveTo(x-s*.62,y-s*.66);g.lineTo(x,y-s*1.15);g.lineTo(x+s*.62,y-s*.66);g.fill();g.fillStyle='#F8FAFC';g.beginPath();g.moveTo(x-s*.62,y-s*.66);g.lineTo(x,y-s*1.15);g.lineTo(x+s*.62,y-s*.66);g.quadraticCurveTo(x,y-s*.95,x-s*.62,y-s*.66);g.fill();
    const l=.8+.2*Math.sin(ph(t,3)+i);glow(x,y-s*.35,s*.5*l,'rgba(253,186,116,.5)');rr(x-s*.2,y-s*.5,s*.4,s*.28,4,'#FDE68A')});
  snowPine(cx-290,cy+200,150);snowPine(cx+290,cy+210,130);
  // snowman
  ell(cx+70,cy+250,40,36,'#FFF');ell(cx+70,cy+200,28,26,'#FFF');rr(cx+52,cy+160,36,22,4,'#1F2937');ell(cx+82,cy+200,10,4,'#F97316');closedEye(cx+62,cy+192,5,'#1F2937');closedEye(cx+78,cy+192,5,'#1F2937');rr(cx+46,cy+218,48,10,5,'#DC2626');
  // swirling snow inside
  for(let i=0;i<120;i++){const a=ph(t)*(i%2?1:-1)+rnd(i+5)*TAU,rr2=(.2+.75*rnd(i+6))*R,yy=cy-R+(((t/LP)*(1+i%2)+rnd(i+7))%1)*2*R;ell(cx+Math.cos(a)*rr2*.9,yy+Math.sin(a)*30,2.5+rnd(i)*3,2.5+rnd(i)*3,'rgba(255,255,255,.9)')}
  g.restore();g.lineWidth=10;g.strokeStyle='rgba(219,234,254,.55)';g.beginPath();g.arc(cx,cy,R,0,TAU);g.stroke();
  g.save();g.globalAlpha=.35;g.lineWidth=26;g.strokeStyle='#fff';g.lineCap='round';g.beginPath();g.arc(cx,cy,R-50,3.6,4.3);g.stroke();g.restore();
  // owl asleep on the base corner
  g.save();g.translate(cx+380,cy+300);ell(0,0,54,66,'#A16207');ell(0,16,36,44,'#FDE68A');ell(-20,-30,22,22,'#FEF3C7');ell(20,-30,22,22,'#FEF3C7');closedEye(-20,-30,10,'#3B2414');closedEye(20,-30,10,'#3B2414');g.fillStyle='#F97316';g.beginPath();g.moveTo(-8,-14);g.lineTo(8,-14);g.lineTo(0,0);g.fill();
  g.fillStyle='#A16207';g.beginPath();g.moveTo(-40,-50);g.lineTo(-30,-80);g.lineTo(-14,-56);g.moveTo(40,-50);g.lineTo(30,-80);g.lineTo(14,-56);g.fill();rr(-30,-90,60,16,8,'#DC2626');g.restore();zz(cx+450,cy+160,t,.9)}
// gingerbread cottage, little mouse asleep in a walnut-shell bed
function gingerHouse(t){const sk=g.createLinearGradient(0,0,0,H);sk.addColorStop(0,'#2E1065');sk.addColorStop(.6,'#5B21B6');sk.addColorStop(1,'#7C3AED');g.fillStyle=sk;g.fillRect(0,0,W,H);stars(t,100,91,520);
  fullMoon(1650,200,70);softCloud(300,250+Math.sin(ph(t,12))*6,.9,'#6D4BC4');
  g.fillStyle='#F5F3FF';g.beginPath();g.moveTo(0,760);for(let x=0;x<=W;x+=40)g.lineTo(x,740+Math.sin(x/200)*20);g.lineTo(W,H);g.lineTo(0,H);g.fill();
  const hx=960,hy=760;rr(hx-300,hy-330,600,330,10,'#B45309');for(let k=0;k<8;k++)ell(hx-260+k*75,hy-12,30,14,['#F472B6','#4ADE80','#FDE047','#60A5FA'][k%4]);
  g.fillStyle='#92400E';g.beginPath();g.moveTo(hx-360,hy-310);g.lineTo(hx,hy-560);g.lineTo(hx+360,hy-310);g.fill();
  g.strokeStyle='#FFF';g.lineWidth=16;g.lineCap='round';g.lineJoin='round';g.beginPath();g.moveTo(hx-360,hy-310);for(let k=0;k<=12;k++){const u=k/12;g.lineTo(hx-360+u*360,hy-310-u*250+(k%2?16:0))}for(let k=1;k<=12;k++){const u=k/12;g.lineTo(hx+u*360,hy-560+u*250+(k%2?16:0))}g.stroke();
  for(let k=0;k<6;k++){ell(hx-250+k*42,hy-360-k*29,13,13,['#F472B6','#4ADE80','#FDE047'][k%3]);ell(hx+250-k*42,hy-360-k*29,13,13,['#60A5FA','#F87171','#FDE047'][k%3])}
  const wl=.85+.15*Math.sin(ph(t,3));[[-190,-230],[110,-230]].forEach(([dx,dy])=>{glow(hx+dx+40,hy+dy+40,130*wl,'rgba(253,186,116,.5)');rr(hx+dx,hy+dy,80,80,10,'#FDE68A');g.strokeStyle='#FFF';g.lineWidth=8;g.strokeRect(hx+dx,hy+dy,80,80);g.beginPath();g.moveTo(hx+dx+40,hy+dy);g.lineTo(hx+dx+40,hy+dy+80);g.stroke()});
  rr(hx-55,hy-170,110,170,50,'#7C2D12');g.strokeStyle='#FFF';g.lineWidth=7;g.beginPath();g.arc(hx,hy-120,50,Math.PI,0);g.stroke();ell(hx+30,hy-80,8,8,'#FDE047');
  for(let k=0;k<12;k++)ell(hx-280+k*51,hy-330,22,14,'#FFF');
  // candy canes
  [hx-420,hx+420].forEach(x=>{g.lineWidth=22;g.strokeStyle='#FFF';g.beginPath();g.moveTo(x,hy+10);g.lineTo(x,hy-200);g.arc(x+40,hy-200,40,Math.PI,0);g.stroke();g.strokeStyle='#DC2626';g.setLineDash([18,18]);g.stroke();g.setLineDash([])});
  // gingerbread man waving softly by the door — sleepy
  g.save();g.translate(hx+190,hy+40);g.rotate(Math.sin(ph(t,6))*.03);ell(0,-70,34,32,'#C2410C');ell(0,0,40,50,'#C2410C');ell(-48,-10,26,12,'#C2410C',.4);ell(48,-10,26,12,'#C2410C',-.4);ell(-20,52,14,28,'#C2410C');ell(20,52,14,28,'#C2410C');
  closedEye(-12,-74,7,'#FFF');closedEye(12,-74,7,'#FFF');ell(0,-10,5,5,'#F87171');ell(0,10,5,5,'#4ADE80');g.restore();
  // walnut bed with mouse
  g.save();g.translate(640,880);ell(0,20,150,60,'#78350F');ell(0,0,140,40,'#A16207');rr(-120,-30,200,40,20,'#F9A8D4');ell(-120,-28,50,30,'#E5E7EB');
  ell(-120,-50,36,30,'#9CA3AF');ell(-150,-78,18,18,'#9CA3AF');ell(-150,-78,10,10,'#F9A8D4');ell(-96,-76,18,18,'#9CA3AF');ell(-96,-76,10,10,'#F9A8D4');closedEye(-132,-52,6,'#1F2937');closedEye(-108,-52,6,'#1F2937');ell(-120,-36,6,5,'#F472B6');
  rr(-60,-40,200,50,25,'#FDE68A');for(let k=0;k<4;k++)ell(-30+k*45,-16,8,8,'#F472B6');g.restore();zz(520,740,t,.9);
  snowfall(t,80,101)}
// sleigh crossing the big moon over a sleeping town (36 s loop)
function sleighMoon(t){const P=36,sk=g.createLinearGradient(0,0,0,H);sk.addColorStop(0,'#0A0F2C');sk.addColorStop(1,'#26305E');g.fillStyle=sk;g.fillRect(0,0,W,H);stars(t,150,111,640);
  const mx=1000,my=380,mr=290;glow(mx,my,mr*2.2,'rgba(255,247,214,.22)');ell(mx,my,mr,mr,'#FFF7D6');[[-90,-60,50],[80,90,38],[110,-110,26],[-40,140,30]].forEach(([a,b,r])=>ell(mx+a,my+b,r,r*.9,'rgba(234,220,170,.55)'));
  const p=(t%P)/P,sx=-500+p*(W+1000),sy=470-Math.sin(p*Math.PI)*220+Math.sin(ph(t,3))*10;g.save();g.translate(sx,sy);g.rotate(-.12+p*.24);g.fillStyle='#1E1B4B';glow(130,-20,330,'rgba(255,247,214,.16)');g.fillStyle='#1E1B4B';
  for(let k=0;k<3;k++){const x=150+k*120,b=Math.sin(ph(t,1)+k)*6;ell(x,b,48,20,'#1E1B4B');ell(x+44,b-26,16,14,'#1E1B4B');g.strokeStyle='#1E1B4B';g.lineWidth=5;g.beginPath();g.moveTo(x+44,b-38);g.lineTo(x+36,b-64);g.lineTo(x+28,b-72);g.moveTo(x+36,b-64);g.lineTo(x+48,b-74);g.stroke();
    g.lineWidth=6;[[-30,1],[-14,-1],[18,1],[32,-1]].forEach(([lx,d])=>{g.beginPath();g.moveTo(x+lx,b+12);g.lineTo(x+lx+d*14,b+36);g.stroke()})}
  g.strokeStyle='#1E1B4B';g.lineWidth=3;g.beginPath();g.moveTo(40,-6);g.lineTo(400,-6);g.stroke();
  g.beginPath();g.moveTo(-120,-40);g.lineTo(40,-40);g.quadraticCurveTo(70,-40,60,10);g.lineTo(-110,10);g.closePath();g.fill();g.lineWidth=7;g.beginPath();g.moveTo(-140,30);g.lineTo(60,30);g.quadraticCurveTo(90,30,90,0);g.stroke();
  ell(-60,-70,36,40,'#1E1B4B');ell(-56,-118,22,22,'#1E1B4B');g.beginPath();g.moveTo(-74,-130);g.lineTo(-40,-130);g.lineTo(-80,-170);g.fill();ell(-110,-60,30,34,'#1E1B4B');g.restore();
  for(let i=0;i<24;i++){const q=p-.004*i-.01;if(q<0)continue;const x=-500+q*(W+1000)-140,y=470-Math.sin(q*Math.PI)*220+30;g.globalAlpha=(1-i/24)*.8;starShape(x,y+Math.sin(i*1.7)*16,5+rnd(i)*5,i,'#FDE68A');g.globalAlpha=1}
  // town rooftops
  g.fillStyle='#141A3C';g.fillRect(0,820,W,260);for(let i=0;i<14;i++){const x=i*150-20,h=150+rnd(i+120)*170,w=130;g.fillStyle=i%2?'#1B2350':'#202A5C';rr(x,900-h,w,h+200,0,g.fillStyle);
    g.fillStyle=i%2?'#1B2350':'#202A5C';g.beginPath();g.moveTo(x-12,900-h);g.lineTo(x+w/2,900-h-70);g.lineTo(x+w+12,900-h);g.fill();g.fillStyle='#F1F5F9';g.beginPath();g.moveTo(x-12,900-h);g.lineTo(x+w/2,900-h-70);g.lineTo(x+w+12,900-h);g.quadraticCurveTo(x+w/2,900-h-40,x-12,900-h);g.fill();
    for(let r=0;r<2;r++)for(let c=0;c<2;c++){const on=rnd(i*7+r*3+c)>.35;if(!on)continue;const a=.7+.3*Math.sin(ph(t,6)+i+r);g.globalAlpha=a;glow(x+35+c*60,930-h+60+r*70,40,'rgba(253,186,116,.4)');rr(x+22+c*60,915-h+60+r*70,28,34,4,'#FCD34D');g.globalAlpha=1}}
  g.fillStyle='#E2E8F0';g.beginPath();g.moveTo(0,H);g.lineTo(0,990);for(let x=0;x<=W;x+=40)g.lineTo(x,980+Math.sin(x/160)*14);g.lineTo(W,H);g.fill();
  snowfall(t,70,131,.9)}
const XLMB={xl0:['♪ Little Reindeer Dreams',snowCabin],xl1:['♪ Twinkling Tree Lullaby',treeRoom],xl2:['♪ Northern Lights Lullaby',auroraNight],xl3:['♪ Snow Globe Dreams',snowGlobe],xl4:['♪ Gingerbread Goodnight',gingerHouse],xl5:['♪ Silver Sleigh Lullaby',sleighMoon]};
window.draw=function(t){g.setTransform(1,0,0,1,0,0);const m=window.LMODE;
  if(XLMB[m]){XLMB[m][1](t);xlCorner();xlLabel(XLMB[m][0])}
  else if(m==='xlintro'||m==='xloutro'){(m==='xlintro'?snowCabin:sleighMoon)(m==='xlintro'?t:20+t);g.fillStyle='rgba(15,23,42,.55)';g.fillRect(0,0,W,H);const p=m==='xlintro'?backOut(clamp(t/1.0)):1;g.save();g.translate(W/2,H/2);g.scale(p,p);g.translate(-W/2,-H/2);popcornLogo(W/2,180,.4,0);
    if(m==='xlintro'){title3d('CHRISTMAS',W/2,420,160,'#FECACA','#DC2626',26,'#450A0A');title3d('LULLABY',W/2,590,160,'#BBF7D0','#16A34A',26,'#052E16');txt('1 Hour of soft Christmas music box for sleep 🎄💤',W/2,770,54,'#fff',null)}
    else{title3d('MERRY CHRISTMAS',W/2,400,130,'#FECACA','#DC2626',24,'#450A0A');title3d('& GOOD NIGHT!',W/2,550,120,'#BBF7D0','#16A34A',24,'#052E16');const sp=backOut(clamp((t-.6)/.8));g.save();g.translate(W/2,750);g.scale(sp,sp);rr(-300,-70,600,140,70,'#E11D48');g.lineWidth=7;g.strokeStyle='#fff';g.stroke();txt('▶  SUBSCRIBE',0,2,66,'#fff',null);g.restore();txt('A Popcorn Productions video',W/2,910,48,'#FDE68A',null)}
    g.restore()}
  else if(m==='xlthumbA'||m==='xlthumbB')xlThumb(m)};
function xlThumb(m){if(m==='xlthumbA'){g.save();g.translate(W/2,H/2);g.scale(1.12,1.12);g.translate(-W/2,-H/2);treeRoom(3);g.restore();const sh=g.createLinearGradient(0,0,1100,0);sh.addColorStop(0,'rgba(20,5,10,.9)');sh.addColorStop(.6,'rgba(20,5,10,.6)');sh.addColorStop(1,'rgba(20,5,10,0)');g.fillStyle=sh;g.fillRect(0,0,1100,H);
    popcornLogo(170,140,.3,0);title3d('CHRISTMAS',430,400,150,'#FECACA','#DC2626',24,'#450A0A');title3d('LULLABY',380,580,170,'#BBF7D0','#16A34A',26,'#052E16');
    g.save();g.translate(330,780);rr(-250,-60,500,120,60,'#FDE047');txt('1 HOUR 💤',0,4,76,'#7C2D12',null);g.restore()}
  else{sleighMoon(16.9);const sh=g.createLinearGradient(0,H,0,500);sh.addColorStop(0,'rgba(5,8,30,.85)');sh.addColorStop(1,'rgba(5,8,30,0)');g.fillStyle=sh;g.fillRect(0,500,W,580);
    popcornLogo(170,140,.3,0);title3d('CHRISTMAS SLEEP MUSIC',W/2,780,120,'#FEF9C3','#EAB308',22,'#422006');g.save();g.translate(W/2,940);rr(-320,-56,640,112,56,'#DC2626');g.lineWidth=6;g.strokeStyle='#fff';g.stroke();txt('🎄 1 HOUR LULLABY 💤',0,4,62,'#fff',null);g.restore()}}
