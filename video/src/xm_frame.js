// ===== Christmas Songs compilation frame (1920x1080) =====
const XMS=[['Jingle Bells','🔔'],['We Wish You A Merry Christmas','🎅'],['O Christmas Tree','🎄'],['Mary Had A Little Lamb','🐑']];
window.LMODE=window.LMODE||0;
function xsky(t){const sk=g.createLinearGradient(0,0,0,H);sk.addColorStop(0,'#0B1446');sk.addColorStop(1,'#1E3A8A');g.fillStyle=sk;g.fillRect(0,0,W,H);
  for(let i=0;i<70;i++){const a=.4+.6*Math.abs(Math.sin(Math.PI*2*t/6+i));ell(rnd(i)*W,rnd(i+40)*600,2,2,`rgba(255,255,255,${a})`)}
  g.fillStyle='#E0F2FE';g.beginPath();g.moveTo(0,H);for(let x=0;x<=W;x+=40)g.lineTo(x,930+Math.sin(x*.004)*35);g.lineTo(W,H);g.fill();
  for(let i=0;i<9;i++){const x=40+i*230;if(x>600&&x<1300)continue;pine(x,960,.55+rnd(i)*.25,1)}
  for(let i=0;i<120;i++){const x=(rnd(i)*W+Math.sin(Math.PI*2*t/12+i)*30),y=((rnd(i+7)+t/12*(1+Math.floor(rnd(i+3)*2)))%1)*H;ell(x,y,2+rnd(i+2)*4,2+rnd(i+2)*4,'rgba(255,255,255,.85)')}
  g.strokeStyle='#14532D';g.lineWidth=4;g.beginPath();g.moveTo(0,30);g.quadraticCurveTo(W/2,110,W,30);g.stroke();
  for(let i=0;i<24;i++){const x=i*84+20,y=30+Math.sin((x/W)*Math.PI)*80*.98;const on=(Math.floor(t*2)+i)%3;ell(x,y+14,10,14,['#EF4444','#22C55E','#FACC15','#3B82F6'][(i+on)%4]);glow(x,y+14,26,'rgba(255,255,255,.25)')}}
function xpanelL(t){popcornLogo(320,200,.34,0);title3d('CHRISTMAS',320,400,92,'#FCA5A5','#DC2626',18,'#7F1D1D');title3d('SONGS',320,515,110,'#86EFAC','#16A34A',18,'#14532D');
  g.save();g.translate(320,630);rr(-190,-38,380,76,38,'#DC2626');g.lineWidth=5;g.strokeStyle='#FDE047';g.stroke();g.fillStyle='#000';txt('for Kids 🎁',0,2,38,'#fff',null);g.restore();
  xmasTree(220,960,.42,t,1);santa(430,960,.5,t,{wave:1})}
function xpanelR(t,k){g.save();rr(1300,140,590,780,36,'rgba(255,255,255,.14)');g.restore();g.fillStyle='#000';txt('🎵 Now playing',1595,210,42,'#FDE68A',null);
  XMS.forEach(([n,e],i)=>{const y=330+i*150,on=i===k,x0=1320;g.save();if(on){rr(x0,y-55,550,120,30,'#FDE047');g.lineWidth=5;g.strokeStyle='#DC2626';g.stroke()}else rr(x0,y-55,550,120,30,'rgba(255,255,255,.18)');
    g.fillStyle='#000';txt(e,x0+55,y+3,54,null,null);g.font='700 '+(n.length>24?25:(n.length>18?30:36))+'px Fredoka, Baloo2';g.textAlign='left';g.textBaseline='middle';g.fillStyle=on?'#7F1D1D':'#fff';g.fillText((i+1)+'. '+n,x0+105,y+3);g.restore();
    if(on){const b=Math.abs(Math.sin(t*3));txt('▶',x0+525-b*6,y+3,32,'#DC2626',null)}});
  g.save();g.translate(1595,1000);rr(-230,-40,460,80,40,'#E11D48');g.lineWidth=5;g.strokeStyle='#fff';g.stroke();txt('▶  SUBSCRIBE',0,2,38,'#fff',null);g.restore()}
function xframe(){g.save();g.shadowColor='rgba(253,224,71,.5)';g.shadowBlur=40;rr(648,-10,624,1100,24,'#0F172A');g.restore();g.lineWidth=8;g.strokeStyle='#DC2626';g.beginPath();g.roundRect(650,-6,620,1092,22);g.stroke();g.setLineDash([30,30]);g.strokeStyle='#fff';g.stroke();g.setLineDash([])}
function drawXM(t){g.setTransform(1,0,0,1,0,0);xsky(t);const m=window.LMODE;
  if(m==='outro'){xmasTree(1560,960,.7,t,1);santa(350,980,.75,t,{wave:1});popcornLogo(W/2,240,.42,0);title3d('MERRY CHRISTMAS!',W/2,500,130,'#FCA5A5','#DC2626',26,'#7F1D1D');txt('A Popcorn Productions video',W/2,660,52,'#FDE68A',null);
    const sp=backOut(clamp((t-.6)/.8));g.save();g.translate(W/2,820);g.scale(sp,sp);rr(-300,-70,600,140,70,'#E11D48');g.lineWidth=7;g.strokeStyle='#fff';g.stroke();txt('▶  SUBSCRIBE',0,2,66,'#fff',null);g.restore();return}
  xpanelL(t);xpanelR(t,m);xframe()}
window.draw=drawXM;
