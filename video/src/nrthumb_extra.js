window.draw=function(t){g.setTransform(1,0,0,1,0,0);const sk=g.createLinearGradient(0,0,0,H);sk.addColorStop(0,'#38BDF8');sk.addColorStop(1,'#E0F2FE');g.fillStyle=sk;g.fillRect(0,0,W,H);
  for(let i=0;i<3;i++){ell(160+i*450,110+(i%2)*60,140,45,'#fff');ell(240+i*450,90+(i%2)*60,90,45,'#fff')}
  g.fillStyle='#86EFAC';g.beginPath();g.moveTo(0,H);for(let x=0;x<=W;x+=40)g.lineTo(x,560+Math.sin(x*.006)*30);g.lineTo(W,H);g.fill();g.fillStyle='#4ADE80';g.fillRect(0,640,W,80);
  sunFace(1170,110,70,1,0);
  g.save();g.translate(1010,640);g.scale(.36,.36);g.translate(-1010,-640);bus(1010,640,1,1,{});g.restore();
  g.save();g.translate(740,560);humpty(0,0,.5,1,{});g.restore();cow(1150,520,.26,1,{dir:-1});monkey(860,470,.4,1,{up:1});
  g.save();g.translate(1170,330);rr(-45,-60,90,130,14,'#92400E');ell(0,-20,38,38,'#FEF3C7');g.strokeStyle='#1F2937';g.lineWidth=4;g.beginPath();g.moveTo(0,-20);g.lineTo(0,-46);g.moveTo(0,-20);g.lineTo(18,-12);g.stroke();g.restore();
  popcornLogo(100,90,.19,0);title3d('NURSERY',320,220,120,'#FDE68A','#F59E0B',22,'#7C2D12');title3d('RHYMES',320,360,128,'#FCA5A5','#EF4444',22,'#7F1D1D');
  g.save();g.translate(320,490);rr(-250,-44,500,88,44,'#2563EB');g.lineWidth=6;g.strokeStyle='#fff';g.stroke();g.fillStyle='#000';txt('9 Songs Collection 🎵',0,2,42,'#fff',null);g.restore();
  g.save();g.translate(320,610);rr(-140,-40,280,80,40,'#FDE047');g.fillStyle='#000';txt('18 MIN',0,3,48,'#1E3A8A',null);g.restore()};
