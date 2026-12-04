function rays(cx,cy,c1,c2,n=18){g.save();g.translate(cx,cy);for(let i=0;i<n;i++){g.fillStyle=i%2?c1:c2;g.beginPath();g.moveTo(0,0);g.arc(0,0,1800,i/n*Math.PI*2,(i+1)/n*Math.PI*2);g.fill()}g.restore()}
function block(c,x,y,s,rot,col){g.save();g.translate(x,y);g.rotate(rot);g.scale(s,s);rr(-60,-52,120,120,24,shade(col,-.25));rr(-60,-60,120,120,24,col);g.lineWidth=6;g.strokeStyle='#fff';g.beginPath();g.roundRect(-60,-60,120,120,24);g.stroke();txt(c,0,3,84,'#fff',null);g.restore()}
window.draw=function(){g.setTransform(1,0,0,1,0,0);const v=window.VAR||'A';
 if(v==='A'){rays(930,420,'#38BDF8','#7DD3FC',20);
  kid(0,930,760,{s:1.05,t:1,happy:1,noHat:1,noScarf:1,trunk:1});
  [['A',740,160,.9,-.2,'#EF4444'],['B',930,90,.9,.1,'#F59E0B'],['C',1120,160,.9,.2,'#22C55E'],['1',700,380,.8,.15,'#3B82F6'],['2',1170,380,.8,-.15,'#A855F7'],['3',1180,600,.75,.1,'#EC4899']].forEach(a=>block(...a));
  g.fillStyle='#000';cuteBug('ladybug',700,640,.55,1,{dir:1});txt('🍎',1210,250,0,null,null);
  g.save();g.fillStyle='rgba(30,58,138,.0)';g.restore();
  title3d('ABC',300,170,190,'#FDE68A','#F59E0B',26,'#7C2D12');title3d('& 123',300,345,150,'#F9A8D4','#DB2777',24,'#831843');
  g.save();g.translate(300,480);rr(-270,-50,540,100,50,'#E11D48');g.lineWidth=7;g.strokeStyle='#fff';g.stroke();txt('Learning Songs 🎵',0,3,48,'#fff',null);g.restore();
  g.save();g.translate(300,600);rr(-160,-42,320,84,42,'#16A34A');g.lineWidth=6;g.strokeStyle='#fff';g.stroke();txt('15 MIN',0,3,48,'#fff',null);g.restore();
  popcornLogo(1200,665,.12,0)}
 else{const sk=g.createLinearGradient(0,0,W,H);sk.addColorStop(0,'#F472B6');sk.addColorStop(1,'#FB923C');g.fillStyle=sk;g.fillRect(0,0,W,H);rays(640,330,'rgba(255,255,255,.10)','rgba(255,255,255,0)',24);
  title3d('LEARNING SONGS',640,95,108,'#FDE68A','#F59E0B',20,'#7C2D12');
  ['A','B','C'].forEach((c,i)=>block(c,470+i*170,270,1.05,(i-1)*.12,['#EF4444','#3B82F6','#22C55E'][i]));
  ['1','2','3'].forEach((c,i)=>block(c,470+i*170,440,1.0,(1-i)*.12,['#F59E0B','#A855F7','#0EA5E9'][i]));
  kid(0,165,700,{s:1.0,t:1,happy:1,noHat:1,noScarf:1,trunk:1});kid(1,1115,700,{s:1.0,t:1.3,happy:1,noHat:1,noScarf:1,trunk:1,dir:-1});
  g.fillStyle='#000';cuteBug('ladybug',330,200,.5,1,{dir:1});txt('🍎',960,180,80,null,null);cuteBug('butterfly',960,600,.45,1,{});
  g.save();g.translate(640,620);rr(-300,-46,600,92,46,'#1E3A8A');g.lineWidth=6;g.strokeStyle='#FDE047';g.stroke();g.fillStyle='#000';txt('Sing & Learn! ⭐ 15 MIN',0,3,44,'#fff',null);g.restore();
  popcornLogo(60,665,.12,0)}};
