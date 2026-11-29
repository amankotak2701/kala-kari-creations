function clScene(t){g.save();g.translate(540,1765);g.scale(1.3,1.3);g.translate(-540,-1860);fairBg(t,{});
  for(let k=0;k<5;k++)balloon(160+k*190,1180+(k%2)*60,.55,['#EF4444','#3B82F6','#FACC15','#A855F7','#22C55E'][k],t,k);
  giraffe(250,1860,.6,t,{});elephant(1,460,1880,{s:.75,t,trunk:1});monkey(700,1880,.95,t,{up:1});lionC(860,1880,.52,t,{});g.restore()}
window.makeS=function(){clScene(10.0)};
window.makeH=function(){const t=10.0;sky('#7DD3FC','#E0F2FE');
  title3d('THE ANIMAL',270,165,74,'#FCA5A5','#DC2626',18,'#7F1D1D');title3d('FAIR',270,305,130,'#FFE26B','#F59E0B',22,'#7C2D12');
  g.save();g.translate(270,450);rr(-215,-42,430,84,42,'#16A34A');g.lineWidth=6;g.strokeStyle='#FDE047';g.stroke();txt('Kids Song 🎪',0,2,44,'#fff',null);g.restore();
  ['🐒','🐘','🦁','🐼','🦒','🦛'].forEach((e,i)=>{g.save();g.translate(60+i*84,565);ell(0,0,36,36,'#fff');g.lineWidth=5;g.strokeStyle='#DC2626';g.beginPath();g.arc(0,0,36,0,7);g.stroke();txt(e,0,3,40,null,null);g.restore()});
  popcornLogo(60,665,.12,0)};
window.makeV=function(){const t=10.0;clScene(t);
  title3d('THE ANIMAL',540,240,140,'#FCA5A5','#DC2626',24,'#7F1D1D');title3d('FAIR',540,420,180,'#FFE26B','#F59E0B',28,'#7C2D12');
  g.save();g.translate(540,590);rr(-230,-50,460,100,50,'#16A34A');g.lineWidth=7;g.strokeStyle='#FDE047';g.stroke();txt('Kids Song 🎪',0,2,54,'#fff',null);g.restore();
  popcornLogo(975,1830,.22,0)};
