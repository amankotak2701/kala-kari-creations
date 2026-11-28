function sdScene(t){g.save();g.translate(540,1765);g.scale(1.25,1.25);g.translate(-540,-1860);schoolYard(t,{});sdKids(t,{cheer:1,h:0,s:.85,bags:1});
  [['📚',230,1300],['✏️',860,1280],['🔤',300,1150],['🔢',780,1140]].forEach(([e,x,y])=>txt(e,x,y,80,null,null));g.restore()}
window.makeS=function(){sdScene(10.0)};
window.makeH=function(){const t=10.0;sky('#7DD3FC','#E0F2FE');
  title3d('SCHOOL DAYS',270,160,84,'#93C5FD','#2563EB',18,'#1E3A8A');title3d('SONG',270,305,124,'#FFE26B','#F59E0B',22,'#7C2D12');
  g.save();g.translate(270,450);rr(-215,-42,430,84,42,'#16A34A');g.lineWidth=6;g.strokeStyle='#FDE047';g.stroke();txt('Dance & Learn!',0,2,44,'#fff',null);g.restore();
  ['🎒','📚','✏️','🔢','🚌','🎨'].forEach((e,i)=>{g.save();g.translate(60+i*84,565);ell(0,0,36,36,'#fff');g.lineWidth=5;g.strokeStyle='#2563EB';g.beginPath();g.arc(0,0,36,0,7);g.stroke();txt(e,0,3,40,null,null);g.restore()});
  popcornLogo(60,665,.12,0)};
window.makeV=function(){const t=10.0;sdScene(t);
  title3d('SCHOOL DAYS',540,245,108,'#93C5FD','#2563EB',24,'#1E3A8A');title3d('SONG',540,420,170,'#FFE26B','#F59E0B',26,'#7C2D12');
  g.save();g.translate(540,590);rr(-250,-50,500,100,50,'#16A34A');g.lineWidth=7;g.strokeStyle='#FDE047';g.stroke();txt('Dance & Learn!',0,2,54,'#fff',null);g.restore();
  popcornLogo(975,1830,.22,0)};
