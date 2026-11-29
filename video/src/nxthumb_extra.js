function nxScene(t,noWin){nxKitchen(t);if(noWin){g.fillStyle='#FEF3C7';g.fillRect(310,600,460,400);for(let i=3;i<9;i++)for(let j=1;j<7;j++)if((i+j)%2)rr(i*90,480+j*90,90,90,0,'rgba(251,191,36,.12)');g.fillStyle='#000'}['🥕','🍎','🍌','🥦','🍇','🍓','🍉','🥛'].forEach((e,i)=>{const a=-Math.PI*.95+i*(Math.PI*.9/7);txt(e,540+Math.cos(a)*430,1350+Math.sin(a)*430,110,null,null)});
  [0,1,2,3].forEach(i=>kid(i,180+i*240,1720,{s:.9,t,happy:1,noHat:1,noScarf:1,trunk:1,dir:i<2?1:-1}));
  rr(40,1560,1000,60,20,'#F97316');rr(60,1610,960,320,10,'#FDBA74');for(let i=0;i<10;i++)rr(60+i*96,1610,48,320,0,'rgba(255,255,255,.18)');
  ['🥕','🍎','🥦','🍌'].forEach((e,i)=>{const x=180+i*240;ell(x,1560,95,26,'#fff');ell(x,1554,75,18,'#F1F5F9');txt(e,x,1515,90,null,null)})}
window.makeS=function(){nxScene(10.0)};
window.makeH=function(){const t=10.0;g.fillStyle='#FEF3C7';g.fillRect(0,0,W,H);
  title3d('HEALTHY FOOD',270,165,60,'#86EFAC','#16A34A',18,'#14532D');title3d('SONG',270,305,124,'#FFE26B','#F59E0B',22,'#7C2D12');
  g.save();g.translate(270,450);rr(-215,-42,430,84,42,'#EA580C');g.lineWidth=6;g.strokeStyle='#FDE047';g.stroke();txt('Yum Yum Food!',0,2,44,'#fff',null);g.restore();
  ['🥕','🍎','🍌','🥦','🍇','🥛'].forEach((e,i)=>{g.save();g.translate(60+i*84,565);ell(0,0,36,36,'#fff');g.lineWidth=5;g.strokeStyle='#16A34A';g.beginPath();g.arc(0,0,36,0,7);g.stroke();txt(e,0,3,40,null,null);g.restore()});
  popcornLogo(60,665,.12,0)};
window.makeV=function(){const t=10.0;g.save();g.translate(540,1920);g.scale(1.12,1.12);g.translate(-540,-1920);nxScene(t,1);g.restore();
  title3d('HEALTHY FOOD',540,240,118,'#86EFAC','#16A34A',24,'#14532D');title3d('SONG',540,410,170,'#FFE26B','#F59E0B',26,'#7C2D12');
  g.save();g.translate(540,575);rr(-240,-50,480,100,50,'#EA580C');g.lineWidth=7;g.strokeStyle='#FDE047';g.stroke();txt('Yum Yum Food!',0,2,54,'#fff',null);g.restore();
  popcornLogo(975,1830,.22,0)};
