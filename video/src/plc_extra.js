window.draw=function(t){g.setTransform(1,0,0,1,0,0);const sk=g.createLinearGradient(0,0,W,H);sk.addColorStop(0,'#7C3AED');sk.addColorStop(.5,'#DB2777');sk.addColorStop(1,'#F97316');g.fillStyle=sk;g.fillRect(0,0,W,H);
  for(let i=0;i<40;i++){g.globalAlpha=.25;starShape(rnd(i)*W,rnd(i+9)*H,6+rnd(i+4)*10,0,'#FDE68A')}g.globalAlpha=1;
  // right collage panel
  g.save();g.beginPath();g.roundRect(660,40,580,640,40);g.clip();const p=g.createLinearGradient(0,40,0,680);p.addColorStop(0,'#1E1B4B');p.addColorStop(.45,'#4C1D95');p.addColorStop(.46,'#7DD3FC');p.addColorStop(1,'#4ADE80');g.fillStyle=p;g.fillRect(660,40,580,640);
  for(let i=0;i<30;i++)ell(660+rnd(i)*580,40+rnd(i+3)*250,2,2,'#fff');
  moonFace(770,140,62,1,0,0);bigStar(1150,120,40,1,{});
  g.save();g.translate(1060,640);g.scale(.36,.36);g.translate(-1060,-640);bus(1060,640,1,1,{});g.restore();
  cow(760,640,.32,1,{});g.save();g.translate(940,450);humpty(0,0,.5,1,{});g.restore();monkey(1150,430,.42,1,{up:1});
  cuteBug('bee',990,215,.42,1,{dir:-1});
  ['A','B','C'].forEach((c,i)=>{g.save();g.translate(720+i*70,330);g.rotate((i-1)*.12);rr(-30,-30,60,60,12,['#EF4444','#F59E0B','#22C55E'][i]);txt(c,0,3,42,'#fff',null);g.restore()});
  g.restore();g.lineWidth=8;g.strokeStyle='#FDE047';g.beginPath();g.roundRect(660,40,580,640,40);g.stroke();
  // left text
  popcornLogo(110,95,.2,0);title3d('KIDS SONGS',330,250,96,'#FDE68A','#F59E0B',20,'#7C2D12');title3d('COMPILATIONS',330,375,74,'#A5F3FC','#06B6D4',16,'#164E63');
  g.save();g.translate(330,500);rr(-280,-46,560,92,46,'#16A34A');g.lineWidth=6;g.strokeStyle='#fff';g.stroke();g.fillStyle='#000';txt('Non-stop songs for kids 🎶',0,2,40,'#fff',null);g.restore();
  ['🌙','🎵','📚','🐮','🎄'].forEach((e,i)=>{const x=130+i*100;ell(x,620,40,40,'#fff');g.fillStyle='#000';txt(e,x,624,46,null,null)})};
