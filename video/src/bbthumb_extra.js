function bbSheep3(cx,y,s,t,sp=300){const C=[['#374151','#1F2937','#111827'],['#FFFFFF','#E5E7EB','#3F3A36'],['#B45309','#92400E','#3F3A36']];
  [[-1,0],[1,2],[0,1]].forEach(([p,k])=>{const [w,w2,f]=C[k];sheepC(cx+p*sp*s,y+(p?-10*s:30*s),s*(p?1:1.15),t,{w,w2,face:f,dir:p>0?-1:1})})}
window.makeV=function(){const t=6.0;g.save();g.translate(0,-230);bbFarm(t);g.restore();
  woolBag(220,1840,.9,'#374151',1);woolBag(540,1870,.95,'#FFFFFF',2);woolBag(860,1840,.9,'#B45309',3);
  bbSheep3(540,1560,1.3,t,300);
  title3d('BAA BAA',540,250,180,'#FFFFFF','#CBD5E1',26,'#1F2937');title3d('BLACK SHEEP',540,440,140,'#FFE26B','#F59E0B',24,'#7C2D12');
  g.save();g.translate(540,610);rr(-280,-50,560,100,50,'#16A34A');g.lineWidth=7;g.strokeStyle='#FDE047';g.stroke();txt('Three Bags Full! 🧺',0,2,52,'#fff',null);g.restore();
  popcornLogo(975,1830,.22,0)};
window.makeH=function(){const t=6.0;sky('#7DD3FC','#E0F2FE');mandalaSun(1180,110,45,t);cloud(260,560,.5);
  g.fillStyle='#86EFAC';g.beginPath();g.moveTo(0,H);for(let x=0;x<=W;x+=20)g.lineTo(x,470+Math.sin(x*.006)*30);g.lineTo(W,H);g.fill();
  g.fillStyle='#4ADE80';g.beginPath();g.moveTo(0,H);for(let x=0;x<=W;x+=20)g.lineTo(x,540+Math.sin(x*.009+1)*20);g.lineTo(W,H);g.fill();
  bbSheep3(915,615,.72,t,390);woolBag(1000,715,.5,'#374151',0);woolBag(1100,715,.5,'#FFFFFF',0);woolBag(1200,715,.5,'#B45309',0);
  title3d('BAA BAA',330,150,130,'#FFFFFF','#CBD5E1',20,'#1F2937');title3d('BLACK SHEEP',330,290,100,'#FFE26B','#F59E0B',18,'#7C2D12');
  g.save();g.translate(330,420);rr(-230,-42,460,84,42,'#16A34A');g.lineWidth=6;g.strokeStyle='#FDE047';g.stroke();txt('Three Bags Full! 🧺',0,2,42,'#fff',null);g.restore();
  popcornLogo(60,665,.12,0)};
