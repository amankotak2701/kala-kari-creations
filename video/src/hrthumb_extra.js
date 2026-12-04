window.LMODE='thumb';
window.draw=function(t){g.setTransform(1,0,0,1,0,0);const sk=g.createLinearGradient(0,0,0,H);sk.addColorStop(0,'#0B1446');sk.addColorStop(1,'#5B21B6');g.fillStyle=sk;g.fillRect(0,0,W,H);
  for(let i=0;i<90;i++)ell(rnd(i)*W,rnd(i+50)*H,1.5+rnd(i+9)*2,1.5+rnd(i+9)*2,'rgba(255,255,255,'+(.4+rnd(i+3)*.6)+')');
  for(let i=0;i<3;i++){g.save();g.globalAlpha=.16;ell(200+i*420,640-i*40,240,60,'#fff');g.restore()}
  moonFace(1060,190,120,1,0,0);
  g.save();g.translate(1010,560);g.scale(.62,.62);g.translate(-1010,-560);cradle(1010,700,1.0,1,{sleep:1});g.restore();
  zzz(1110,360,1.2,1.4);bigStar(800,250,70,1,{});owl(760,560,.55,1);teddy(1180,640,.45,1,0);
  popcornLogo(110,95,.2,0);title3d('1 HOUR',350,235,150,'#FFFFFF','#C4B5FD',24,'#3B0764');title3d('LULLABIES',350,390,108,'#FDE68A','#F59E0B',22,'#7C2D12');
  g.save();g.translate(350,520);rr(-260,-46,520,92,46,'#E11D48');g.lineWidth=6;g.strokeStyle='#fff';g.stroke();g.fillStyle='#000';txt('Baby Sleep Music 💤',0,2,44,'#fff',null);g.restore();
  g.save();g.translate(350,640);rr(-170,-40,340,80,40,'#FDE047');g.fillStyle='#000';txt('🎶 Music Box',0,3,42,'#3B0764',null);g.restore()};
