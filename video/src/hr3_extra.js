window.LMODE='thumb';
function crescent(x,y,r,col,rot=0){const c=document.createElement('canvas');c.width=c.height=Math.ceil(r*2+4);const q=c.getContext('2d');q.translate(r+2,r+2);q.rotate(rot);q.fillStyle=col;q.beginPath();q.arc(0,0,r,0,Math.PI*2);q.fill();q.globalCompositeOperation='destination-out';q.beginPath();q.arc(r*.45,-r*.25,r*.82,0,Math.PI*2);q.fill();g.drawImage(c,x-r-2,y-r-2)}
function softCloud(x,y,s,col){g.save();g.translate(x,y);g.scale(s,s);[[0,0,90],[-90,20,65],[90,20,70],[-40,-40,70],[50,-35,65]].forEach(([a,b,r])=>ell(a,b,r,r*.9,col));rr(-150,10,300,70,35,col);g.restore()}
function hangStar(x,len,r,col){g.strokeStyle='rgba(255,255,255,.8)';g.lineWidth=3;g.beginPath();g.moveTo(x,0);g.lineTo(x,len);g.stroke();starShape(x,len+r*.8,r,0,col);ell(x-r*.25,len+r*.75,r*.08,r*.1,'#7C2D12');ell(x+r*.25,len+r*.75,r*.08,r*.1,'#7C2D12')}
function sleepLamb(x,y,s){g.save();g.translate(x,y);g.scale(s,s);
  [[-60,0,42],[-20,-25,46],[30,-22,44],[65,2,40],[0,10,48],[-45,25,36],[45,25,36]].forEach(([a,b,r])=>ell(a,b,r+7,r+7,'#C4B5FD'));[[-60,0,42],[-20,-25,46],[30,-22,44],[65,2,40],[0,10,48],[-45,25,36],[45,25,36]].forEach(([a,b,r])=>ell(a,b,r,r,'#FFF7ED'));
  ell(-105,20,40,34,'#FBCFE8');ell(-130,0,18,10,'#F9A8D4',-.6);[[-120,-10,16],[-100,-18,18],[-82,-8,15]].forEach(([a,b,r])=>ell(a,b,r,r,'#fff'));
  g.strokeStyle='#7C2D12';g.lineWidth=4;g.lineCap='round';[-118,-94].forEach(ex=>{g.beginPath();g.arc(ex,18,8,.2,Math.PI-.2);g.stroke()});ell(-106,36,6,4,'#DB2777');ell(-128,30,7,4,'rgba(244,114,182,.6)');ell(-84,30,7,4,'rgba(244,114,182,.6)');g.restore()}
function sleepBunny(x,y,s){g.save();g.translate(x,y);g.scale(s,s);
  ell(-30,-120,20,60,'#FDF2F8',-.2);ell(-30,-118,9,42,'#F9A8D4',-.2);ell(25,-125,20,60,'#FDF2F8',.25);ell(25,-122,9,42,'#F9A8D4',.25);
  ell(0,10,85,65,'#FDF2F8');ell(0,-50,62,55,'#FDF2F8');g.strokeStyle='#7C2D12';g.lineWidth=4;g.lineCap='round';[-22,22].forEach(ex=>{g.beginPath();g.arc(ex,-52,9,.2,Math.PI-.2);g.stroke()});ell(0,-35,7,5,'#F472B6');ell(-36,-36,10,6,'rgba(244,114,182,.5)');ell(36,-36,10,6,'rgba(244,114,182,.5)');
  ell(-30,55,26,14,'#fff');ell(30,55,26,14,'#fff');g.restore()}
function balloon(x,y,s,col1,col2){g.save();g.translate(x,y);g.scale(s,s);g.strokeStyle='#92400E';g.lineWidth=4;g.beginPath();g.moveTo(-60,60);g.lineTo(-40,170);g.moveTo(60,60);g.lineTo(40,170);g.stroke();
  for(let k=0;k<6;k++){g.fillStyle=k%2?col1:col2;g.beginPath();const a0=-Math.PI/2-.95+k*.32;g.moveTo(0,90);g.ellipse(0,-30,130,140,0,Math.PI+k*Math.PI/6,Math.PI+(k+1)*Math.PI/6);g.closePath();g.fill()}
  g.fillStyle=col1;g.beginPath();g.ellipse(0,-30,130,140,0,0,Math.PI);g.quadraticCurveTo(-40,90,0,100);g.quadraticCurveTo(40,90,130,-30);g.fill();
  for(let k=0;k<6;k++){g.fillStyle=k%2?col2:col1;g.beginPath();g.moveTo(0,-170);g.ellipse(0,-30,130,140,0,Math.PI+k*Math.PI/6,Math.PI+(k+1)*Math.PI/6);g.closePath();g.fill()}
  rr(-55,165,110,70,14,'#B45309');rr(-60,160,120,16,8,'#92400E');g.restore()}
function notesF(n,seed){for(let i=0;i<n;i++){g.save();g.globalAlpha=.75;txt(i%2?'♪':'♫',rnd(i+seed)*W,80+rnd(i+seed+4)*(H-200),40+rnd(i+seed+7)*20,'#FFFFFF',null);g.restore()}}
window.draw=function(){g.setTransform(1,0,0,1,0,0);const v=window.VAR||'C';
 if(v==='C'){const sk=g.createLinearGradient(0,0,0,H);sk.addColorStop(0,'#FBCFE8');sk.addColorStop(.55,'#FED7AA');sk.addColorStop(1,'#FEF3C7');g.fillStyle=sk;g.fillRect(0,0,W,H);
  for(let i=0;i<40;i++)starShape(rnd(i)*W,rnd(i+9)*H*.7,4+rnd(i+3)*6,0,'rgba(255,255,255,.85)');
  hangStar(700,90,34,'#FDE047');hangStar(1230,60,30,'#FDE047');hangStar(1080,40,24,'#FFFFFF');
  glow(960,330,330,'rgba(255,255,255,.55)');crescent(930,330,240,'#FDE047',-.2);
  sleepLamb(860,450,1.5);zzz(1010,300,1.3,1.3);
  softCloud(1060,740,1.5,'#FFFFFF');softCloud(350,690,1.2,'#FDF2F8');softCloud(1250,560,.8,'#FFE4E6');
  notesF(6,30);
  title3d('SWEET',330,150,124,'#F9A8D4','#DB2777',20,'#831843');title3d('LULLABIES',330,285,104,'#FDBA74','#EA580C',20,'#7C2D12');
  g.save();g.translate(330,420);rr(-230,-48,460,96,48,'#EC4899');g.lineWidth=7;g.strokeStyle='#fff';g.stroke();g.fillStyle='#000';txt('1 HOUR 🌙',0,3,54,'#fff',null);g.restore();
  g.save();g.translate(330,530);txt('Baby Sleep Music',0,0,44,'#9D174D',null);g.restore();
  popcornLogo(85,655,.12,0)}
 else{const sk=g.createLinearGradient(0,0,W,H);sk.addColorStop(0,'#99F6E4');sk.addColorStop(.6,'#A5F3FC');sk.addColorStop(1,'#DDD6FE');g.fillStyle=sk;g.fillRect(0,0,W,H);
  for(let i=0;i<30;i++)starShape(rnd(i+2)*W,rnd(i+11)*H,4+rnd(i+5)*6,0,'rgba(255,255,255,.9)');
  softCloud(240,620,1.3,'#FFFFFF');softCloud(1150,640,1.4,'#FFFFFF');softCloud(700,740,1.1,'#F0FDFA');
  balloon(960,290,1.15,'#F472B6','#FDE68A');
  g.save();g.translate(960,290);g.scale(1.15,1.15);sleepBunny(0,150,.62);g.restore();
  zzz(1060,420,1.1,1.1);crescent(1180,110,70,'#FFFFFF',-.4);
  sleepLamb(600,590,1.05);
  notesF(5,60);
  title3d('DREAMY',360,140,124,'#5EEAD4','#0D9488',20,'#134E4A');title3d('LULLABIES',360,275,104,'#FDE68A','#F59E0B',20,'#7C2D12');
  g.save();g.translate(360,405);rr(-250,-48,500,96,48,'#0D9488');g.lineWidth=7;g.strokeStyle='#fff';g.stroke();g.fillStyle='#000';txt('1 HOUR SLEEP 💤',0,3,50,'#fff',null);g.restore();
  popcornLogo(1210,660,.12,0)}};
