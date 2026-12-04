window.LMODE='thumb';
function nightBg(c1,c2){const sk=g.createRadialGradient(W*.7,H*.3,40,W*.6,H*.5,900);sk.addColorStop(0,c1);sk.addColorStop(1,c2);g.fillStyle=sk;g.fillRect(0,0,W,H);
  for(let i=0;i<110;i++)ell(rnd(i)*W,rnd(i+50)*H,1.5+rnd(i+9)*2.2,1.5+rnd(i+9)*2.2,'rgba(255,255,255,'+(.35+rnd(i+3)*.65)+')')}
window.draw=function(){g.setTransform(1,0,0,1,0,0);const v=window.VAR||'A';
 if(v==='A'){nightBg('#4338CA','#0B1446');
  glow(960,330,330,'rgba(253,230,138,.25)');moonFace(960,300,170,1,0,0);
  // star mobile
  starFace(690,170,42,1,0,0);starFace(1210,130,38,1,2,0);
  g.save();g.translate(960,600);g.scale(.95,.95);g.translate(-960,-600);bigCloud(960,640,1.3,'rgba(224,231,255,.95)');cradle(960,720,1.0,1,{sleep:1});g.restore();
  zzz(1110,470,1.2,1.3);
  title3d('BABY',300,150,130,'#FFFFFF','#C4B5FD',22,'#3B0764');title3d('SLEEP',300,290,130,'#C4B5FD','#7C3AED',22,'#3B0764');title3d('MUSIC',300,430,130,'#FDE68A','#F59E0B',22,'#7C2D12');
  g.save();g.translate(300,580);rr(-200,-50,400,100,50,'#E11D48');g.lineWidth=7;g.strokeStyle='#fff';g.stroke();g.fillStyle='#000';txt('⏰ 1 HOUR',0,3,54,'#fff',null);g.restore();
  popcornLogo(1210,660,.12,0)}
 else{nightBg('#7C3AED','#1E1B4B');
  g.save();g.globalAlpha=.25;for(let i=0;i<3;i++)ell(300+i*400,640,260,70,'#fff');g.restore();
  glow(1030,250,260,'rgba(253,230,138,.3)');moonFace(1030,250,130,1,0,0);zzz(1150,140,1.2,1.2);
  teddy(860,610,.75,1,0);owl(1180,600,.6,1);bigStar(760,180,50,1,{});
  g.save();g.font='800 120px Baloo2, Fredoka';g.textAlign='center';g.textBaseline='middle';g.lineJoin='round';g.lineWidth=22;g.strokeStyle='#3B0764';g.strokeText('निन्नी आ गई',360,180);g.fillStyle='#FDE68A';g.fillText('निन्नी आ गई',360,180);g.restore();
  title3d('LULLABIES',360,340,104,'#FFFFFF','#C4B5FD',20,'#3B0764');
  g.save();g.translate(360,480);rr(-270,-46,540,92,46,'#FDE047');g.fillStyle='#000';txt('1 Hour Sleep Music 💤',0,3,46,'#3B0764',null);g.restore();
  g.save();g.translate(360,600);rr(-230,-40,460,80,40,'rgba(255,255,255,.18)');g.lineWidth=4;g.strokeStyle='#FDE68A';g.stroke();g.fillStyle='#000';txt('⭐ Songs + Music Box',0,3,38,'#fff',null);g.restore();
  popcornLogo(60,665,.12,0)}};
