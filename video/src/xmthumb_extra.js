window.draw=function(t){g.setTransform(1,0,0,1,0,0);const sk=g.createLinearGradient(0,0,0,H);sk.addColorStop(0,'#0B1446');sk.addColorStop(1,'#1E3A8A');g.fillStyle=sk;g.fillRect(0,0,W,H);
  for(let i=0;i<90;i++)ell(rnd(i)*W,rnd(i+7)*H,2+rnd(i+2)*3,2+rnd(i+2)*3,'rgba(255,255,255,.8)');
  g.strokeStyle='#14532D';g.lineWidth=4;g.beginPath();g.moveTo(0,20);g.quadraticCurveTo(W/2,80,W,20);g.stroke();for(let i=0;i<16;i++){const x=i*84+20,y=20+Math.sin((x/W)*Math.PI)*58;ell(x,y+12,9,12,['#EF4444','#22C55E','#FACC15','#3B82F6'][i%4])}
  g.fillStyle='#E0F2FE';g.beginPath();g.moveTo(0,H);for(let x=0;x<=W;x+=40)g.lineTo(x,600+Math.sin(x*.006)*25);g.lineTo(W,H);g.fill();
  xmasTree(1080,650,.62,1,1);santa(840,660,.62,1,{wave:1});present(950,650,90,70,'#EF4444','#FDE047');present(1200,660,80,60,'#22C55E','#FDE047');kid(1,700,665,{s:.42,t:1,happy:1,trunk:1});
  popcornLogo(100,95,.19,0);title3d('CHRISTMAS',330,230,110,'#FCA5A5','#DC2626',22,'#7F1D1D');title3d('SONGS',330,370,128,'#86EFAC','#16A34A',22,'#14532D');
  g.save();g.translate(330,500);rr(-240,-44,480,88,44,'#DC2626');g.lineWidth=6;g.strokeStyle='#FDE047';g.stroke();g.fillStyle='#000';txt('for Kids 🎅🎄',0,2,44,'#fff',null);g.restore();
  g.save();g.translate(330,620);rr(-140,-40,280,80,40,'#FDE047');g.fillStyle='#000';txt('10 MIN',0,3,48,'#7F1D1D',null);g.restore()};
