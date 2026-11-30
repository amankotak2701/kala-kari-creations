// ===== Nursery Rhymes Collection frame (1920x1080) =====
const NRS=[['Hickory Dickory Dock','🕰️'],['Humpty Dumpty','🥚'],['The Wheels on the Bus','🚌'],['Itsy Bitsy Spider','🌧️'],['Old MacDonald','🐮'],['London Bridge','🧱'],['The Muffin Man','🧁'],['Pop Goes the Weasel','🐒'],['Are You Sleeping?','🔔']];
window.LMODE=window.LMODE||0;
function nsky(t){const sk=g.createLinearGradient(0,0,0,H);sk.addColorStop(0,'#38BDF8');sk.addColorStop(1,'#E0F2FE');g.fillStyle=sk;g.fillRect(0,0,W,H);
  for(let i=0;i<4;i++){const x=((t/12+i/4)%1)*(W+700)-350;g.save();g.globalAlpha=.85;ell(x,140+i*230,170,55,'#fff');ell(x+90,115+i*230,110,55,'#fff');ell(x-80,125+i*230,90,45,'#fff');g.restore()}
  g.fillStyle='#86EFAC';g.beginPath();g.moveTo(0,H);for(let x=0;x<=W;x+=40)g.lineTo(x,960+Math.sin(x*.004)*40);g.lineTo(W,H);g.fill();g.fillStyle='#4ADE80';g.beginPath();g.moveTo(0,H);for(let x=0;x<=W;x+=40)g.lineTo(x,1010+Math.sin(x*.006+1)*30);g.lineTo(W,H);g.fill();
  for(let i=0;i<14;i++){const x=rnd(i)*W;if(x>640&&x<1280)continue;marigold(x,1020+rnd(i+4)*50,.6,['#F472B6','#FBBF24','#F87171','#A78BFA'][i%4])}
  for(let i=0;i<3;i++){const p=((t/12+i/3)%1);const x=p*(W+200)-100,y=300+i*170+Math.sin(p*20)*20;g.save();g.translate(x,y);g.fillStyle='#1E293B';g.lineWidth=4;g.strokeStyle='#1E293B';g.beginPath();g.moveTo(-14,0);g.quadraticCurveTo(-7,-8*Math.abs(Math.sin(t*8+i)),0,0);g.quadraticCurveTo(7,-8*Math.abs(Math.sin(t*8+i)),14,0);g.stroke();g.restore()}}
function npanelL(t){sunFace(320,770,95,t,0);popcornLogo(320,165,.36,0);title3d('NURSERY',320,380,104,'#FDE68A','#F59E0B',18,'#7C2D12');title3d('RHYMES',320,500,110,'#FCA5A5','#EF4444',18,'#7F1D1D');
  g.save();g.translate(320,620);rr(-200,-40,400,80,40,'#2563EB');g.lineWidth=5;g.strokeStyle='#FDE047';g.stroke();g.fillStyle='#000';txt('COLLECTION 🎵',0,2,40,'#fff',null);g.restore()}
function npanelR(t,k){g.save();rr(1295,30,600,1020,36,'rgba(255,255,255,.55)');g.restore();g.fillStyle='#000';txt('🎵 Now playing',1595,85,40,'#1E3A8A',null);
  NRS.forEach(([n,e],i)=>{const y=165+i*92,on=i===k,x0=1315;g.save();if(on){rr(x0,y-40,560,84,24,'#FDE047');g.lineWidth=5;g.strokeStyle='#F59E0B';g.stroke()}else rr(x0,y-40,560,84,24,'rgba(255,255,255,.75)');
    g.fillStyle='#000';txt(e,x0+45,y+3,42,null,null);g.font='700 '+(n.length>18?30:34)+'px Fredoka, Baloo2';g.textAlign='left';g.textBaseline='middle';g.fillStyle=on?'#7C2D12':'#1E3A8A';g.fillText((i+1)+'. '+n,x0+90,y+3);g.restore();
    if(on){const b=Math.abs(Math.sin(t*3));txt('▶',x0+532-b*6,y+3,30,'#EA580C',null)}});
  g.save();g.translate(1595,1000);rr(-230,-38,460,76,38,'#E11D48');txt('▶  SUBSCRIBE',0,2,38,'#fff',null);g.restore()}
function nframe(){g.save();g.shadowColor='rgba(0,0,0,.35)';g.shadowBlur=40;rr(648,-10,624,1100,24,'#0F172A');g.restore();g.lineWidth=8;g.strokeStyle='#FDE047';g.beginPath();g.roundRect(650,-6,620,1092,22);g.stroke()}
function drawNR(t){g.setTransform(1,0,0,1,0,0);nsky(t);const m=window.LMODE;
  if(m==='outro'){sunFace(1600,300,120,t,1);popcornLogo(W/2,200,.42,0);title3d('GREAT SINGING!',W/2,470,140,'#FDE68A','#F59E0B',26,'#7C2D12');txt('A Popcorn Productions video',W/2,640,52,'#1E3A8A',null);
    const sp=backOut(clamp((t-.6)/.8));g.save();g.translate(W/2,800);g.scale(sp,sp);rr(-300,-70,600,140,70,'#E11D48');g.lineWidth=7;g.strokeStyle='#fff';g.stroke();txt('▶  SUBSCRIBE',0,2,66,'#fff',null);g.restore();return}
  npanelL(t);npanelR(t,m);nframe()}
window.draw=drawNR;
