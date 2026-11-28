function hwScene(t){nightSkyH(t);g.save();g.translate(540,1765);g.scale(1.4,1.4);g.translate(-540,-1860);
  hauntedHouse(540,1640,.75,t);pumpkin(215,1720,.7,t,{lit:1,glow:1});pumpkin(865,1720,.7,t,{lit:1,glow:1});
  for(let k=0;k<3;k++)ghost(280+k*260,1250-k*30,.5,t,{k,wave:1});hwKids(t,{h:0,cheer:1});g.restore()}
window.makeS=function(){hwScene(10.3)};
window.makeH=function(){const t=10.3;const sk=g.createLinearGradient(0,0,0,H);sk.addColorStop(0,'#1E1B4B');sk.addColorStop(1,'#6D28D9');g.fillStyle=sk;g.fillRect(0,0,W,H);
  for(let k=0;k<40;k++){g.globalAlpha=.4+.6*Math.abs(Math.sin(k));ell(rnd(k)*560,rnd(k+5)*720,2.5,2.5,'#fff')}g.globalAlpha=1;
  title3d('SPOOKY',270,150,110,'#FDBA74','#EA580C',20,'#7C2D12');title3d('DANCE SONG',270,295,84,'#D9F99D','#65A30D',18,'#365314');
  g.save();g.translate(270,440);rr(-215,-42,430,84,42,'#7C3AED');g.lineWidth=6;g.strokeStyle='#F97316';g.stroke();txt('Halloween Kids Song',0,2,40,'#fff',null);g.restore();
  pumpkin(120,650,.45,t,{lit:1});ghost(270,640,.45,t,{k:1,wave:1});bat(420,560,.5,t,2);
  popcornLogo(500,665,.12,0)};
window.makeV=function(){const t=10.3;hwScene(t);
  title3d('SPOOKY',540,240,170,'#FDBA74','#EA580C',26,'#7C2D12');title3d('DANCE SONG',540,420,130,'#D9F99D','#65A30D',24,'#365314');
  g.save();g.translate(540,585);rr(-290,-50,580,100,50,'#7C3AED');g.lineWidth=7;g.strokeStyle='#F97316';g.stroke();txt('Halloween Kids Song',0,2,52,'#fff',null);g.restore();
  popcornLogo(975,1830,.22,0)};
