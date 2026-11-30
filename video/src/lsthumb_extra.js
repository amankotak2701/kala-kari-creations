window.draw=function(t){g.setTransform(1,0,0,1,0,0);const sk=g.createLinearGradient(0,0,0,H);sk.addColorStop(0,'#FEF3C7');sk.addColorStop(1,'#FDE68A');g.fillStyle=sk;g.fillRect(0,0,W,H);
  for(let i=0;i<8;i++)for(let j=0;j<5;j++)if((i+j)%2)rr(i*160,j*160,160,160,0,'rgba(251,191,36,.15)');
  rr(700,60,540,600,30,'#92400E');rr(720,80,500,560,20,'#14532D');
  ['A','B','C','1','2','3'].forEach((c,i)=>{const x=800+(i%3)*170,y=170+Math.floor(i/3)*150;g.save();g.translate(x,y);g.rotate((i%2?.08:-.08));rr(-60,-60,120,120,24,['#EF4444','#F59E0B','#22C55E','#3B82F6','#A855F7','#EC4899'][i]);txt(c,0,5,80,'#fff',null);g.restore()});
  g.fillStyle='#000';cuteBug('ladybug',800,520,.5,1,{dir:-1});txt('🍎',960,520,90,null,null);txt('🥁',1110,520,80,null,null);
  kid(0,640,700,{s:.55,t:1,happy:1,noHat:1,noScarf:1,trunk:1});
  popcornLogo(100,95,.19,0);title3d('LEARNING',330,240,118,'#93C5FD','#2563EB',22,'#1E3A8A');title3d('SONGS',330,385,132,'#FDE68A','#F59E0B',22,'#7C2D12');
  g.save();g.translate(330,520);rr(-250,-44,500,88,44,'#16A34A');g.lineWidth=6;g.strokeStyle='#fff';g.stroke();g.fillStyle='#000';txt('ABC • 123 • Insects • Food',0,2,36,'#fff',null);g.restore();
  g.save();g.translate(330,635);rr(-140,-40,280,80,40,'#EF4444');g.fillStyle='#000';txt('15 MIN',0,3,48,'#fff',null);g.restore()};
