function gxScene(t){gxBg('flowers',t);const L=[['butterfly',300,1020,.85],['bee',800,980,.8],['ladybug',310,1430,.7],['dragonfly',820,1300,.7],['caterpillar',760,1700,.5],['grasshopper',860,1560,.6],['ant',230,1660,.6]];
  L.forEach(([k,x,y,s],i)=>cuteBug(k,x,y,s,t,{dir:x>540?-1:1,ph:i}));explorer(540,1800,.9,t,{k:1})}
window.makeS=function(){gxScene(10.0)};
window.makeH=function(){const t=10.0;sky('#7DD3FC','#E0F2FE');
  title3d('INSECTS',270,165,104,'#86EFAC','#16A34A',20,'#14532D');title3d('SONG',270,305,120,'#FFE26B','#F59E0B',22,'#7C2D12');
  g.save();g.translate(270,450);rr(-215,-42,430,84,42,'#EA580C');g.lineWidth=6;g.strokeStyle='#FDE047';g.stroke();txt('Learn 20 Insects!',0,2,42,'#fff',null);g.restore();
  ['bee','ladybug','butterfly','ant','firefly','caterpillar'].forEach((k,i)=>{const x=60+i*84;ell(x,565,36,36,'#fff');g.lineWidth=5;g.strokeStyle='#16A34A';g.beginPath();g.arc(x,565,36,0,7);g.stroke();cuteBug(k,x,575,.17,t)});
  popcornLogo(60,665,.12,0)};
window.makeV=function(){const t=10.0;gxScene(t);
  title3d('INSECTS',540,240,170,'#86EFAC','#16A34A',26,'#14532D');title3d('SONG',540,420,170,'#FFE26B','#F59E0B',26,'#7C2D12');
  g.save();g.translate(540,590);rr(-260,-50,520,100,50,'#EA580C');g.lineWidth=7;g.strokeStyle='#FDE047';g.stroke();txt('Learn 20 Insects!',0,2,52,'#fff',null);g.restore();
  popcornLogo(975,1830,.22,0)};
