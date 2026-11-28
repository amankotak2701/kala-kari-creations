// ================= "The Alphabet Song" — Popcorn Productions =================
const ABB=.4285, ABV=[24.4,48.4,86.2,112.6];
const ABCARD=145.3, ABEND=150.5;
const ABW=[['Apple','🍎'],['Ball','⚽'],['Cat','🐱'],['Dog','🐶'],['Elephant','🐘'],['Fish','🐟'],['Grapes','🍇'],['House','🏠'],['Ice cream','🍦'],['Juice','🧃'],['Kite','🪁'],['Lion','🦁'],['Moon','🌙'],['Nest','🪺'],['Owl','🦉'],['Pig','🐷'],['Queen','👑'],['Rainbow','🌈'],['Sun','☀️'],['Tree','🌳'],['Umbrella','☂️'],['Van','🚐'],['Watermelon','🍉'],['Xylophone','X'],['Yo-yo','🪀'],['Zebra','🦓']];
const ABBEAT=[0,1,2,3,4,5,6, 8,9,10,11,12,12.5,13,13.5,14, 16,17,18,20,21,22, 24,26,28,30];
const ABCOL=['#EF4444','#F97316','#EAB308','#22C55E','#06B6D4','#3B82F6','#8B5CF6','#EC4899'];
const ABL=['A, B, C, D, E, F, G,','H, I, J, K, L, M, N, O, P,','Q, R, S, T, U, V,','W, X, Y and Z.','Now I know my A, B, C\'s,','Next time won\'t you sing with me?'];
const ABCAPS=[];ABV.forEach(v=>ABL.forEach((s,l)=>ABCAPS.push([v+l*8*ABB-.2,v+(l+1)*8*ABB-.2+(l===5?.6:0),s])));
const abVerse=t=>ABV.findIndex(v=>t>=v-.3&&t<v+48*ABB-.2);
const abbeat=t=>Math.pow(Math.max(0,Math.cos(Math.PI*2*(t-.145)/ABB)),4);
function abBg(t,v){const P=[['#7DD3FC','#E0F2FE'],['#86EFAC','#F0FDF4'],['#F9A8D4','#FDF2F8'],['#C4B5FD','#F5F3FF']][v%4];sky(P[0],P[1]);
  for(let k=0;k<14;k++){const x=(rnd(k)*W+t*20*(k%2?1:-1)+W)%W,y=520+rnd(k+3)*1300;g.save();g.globalAlpha=.25;txt('ABCDEFGHIJKLMNOPQRSTUVWXYZ'[k*3%26],x,y,70+rnd(k+1)*40,'#fff',null);g.restore()}
  g.fillStyle='#4ADE80';g.fillRect(0,1720,W,200);for(let k=0;k<8;k++)marigold(60+k*135,1760+(k%2)*40,.7,['#F472B6','#FBBF24','#F87171','#A78BFA'][k%4])}
function letterCard(i,t,t0,y=1060,sc=1){const p=backOut(prog(t,t0,t0+.25));const c=ABCOL[i%8];g.save();g.translate(540,y);g.scale(p*sc,p*sc);g.rotate(Math.sin(t*3)*.02);
  g.shadowColor='rgba(0,0,0,.18)';g.shadowBlur=30;g.shadowOffsetY=12;rr(-360,-400,720,800,60,'#FFFFFF');g.shadowColor='transparent';g.lineWidth=14;g.strokeStyle=c;g.beginPath();g.roundRect(-360,-400,720,800,60);g.stroke();
  const L='ABCDEFGHIJKLMNOPQRSTUVWXYZ'[i];title3d(L+L.toLowerCase(),0,-215,230,shade(c,.35),c,22,shade(c,-.45));
  if(ABW[i][1]==='X')xylophone(0,120,1.2,t,1);else txt(ABW[i][1],0,60,250,null,null);
  txt(ABW[i][0],0,300,ABW[i][0].length>8?84:100,c,'#fff');g.restore()}
function abStrip(t,n,y=1560){for(let i=0;i<26;i++){const r=Math.floor(i/13),c=i%13,x=72+c*78,yy=y+r*86,on=i<n;ell(x,yy,34,34,on?ABCOL[i%8]:'rgba(255,255,255,.7)');txt('ABCDEFGHIJKLMNOPQRSTUVWXYZ'[i],x,yy+2,40,on?'#fff':'#94A3B8',null)}}
function abKids(t,cheer){kid(0,150,1900,{s:.7,t,happy:1,noHat:1,noScarf:1,trunk:cheer?1:.5});kid(1,930,1900,{s:.7,t,happy:1,noHat:1,noScarf:1,trunk:cheer?1:.5,dir:-1})}
function abGrid(t,t0){for(let i=0;i<26;i++){const r=Math.floor(i/6),c=i%6,x=(r===4?540-85:115)+c*170,y=680+r*170;const p=backOut(prog(t,t0+i*.05,t0+i*.05+.4));g.save();g.translate(x,y);g.scale(p,p);g.rotate(Math.sin(t*4+i)*.08);
  rr(-72,-72,144,144,28,ABCOL[i%8]);txt('ABCDEFGHIJKLMNOPQRSTUVWXYZ'[i],0,4,94,'#fff',null);g.restore()}}
function trainCar(x,y,i,t){rr(x-80,y-150,160,130,18,ABCOL[i%8]);rr(x-90,y-160,180,20,8,shade(ABCOL[i%8],-.25));txt('ABCDEFGHIJKLMNOPQRSTUVWXYZ'[i],x,y-80,96,'#fff',null);
  [-45,45].forEach(dx=>{g.save();g.translate(x+dx,y);g.rotate(-t*6);ell(0,0,26,26,'#1F2937');rr(-3,-20,6,40,3,'#9CA3AF');g.restore()});rr(x+80,y-50,20,10,4,'#475569')}
function engine(x,y,t){rr(x-110,y-200,220,180,20,'#DC2626');rr(x-60,y-280,100,90,12,'#FDE047');rr(x+30,y-270,40,80,8,'#1F2937');rr(x-120,y-30,240,16,6,'#7F1D1D');
  for(let k=0;k<3;k++){const p=((t*.8+k/3)%1);g.save();g.globalAlpha=(1-p)*.8;ell(x+50+p*80,y-300-p*160,24+p*30,20+p*24,'#E5E7EB');g.restore()}
  [-60,0,60].forEach(dx=>{g.save();g.translate(x+dx,y);g.rotate(-t*6);ell(0,0,30,30,'#1F2937');rr(-3,-24,6,48,3,'#9CA3AF');g.restore()});txt('ABC',x,y-110,52,'#fff',null)}
function drawABC(t){g.setTransform(1,0,0,1,0,0);g.fillStyle='#000';g.fillRect(0,0,W,H);
  const v=abVerse(t);
  if(v>=0){const v0=ABV[v],bt=(t-v0)/ABB;abBg(t,v);
    if(bt<32-.4){let i=-1;for(let k=0;k<26;k++)if(bt>=ABBEAT[k]-.15)i=k;
      if(i>=0){letterCard(i,t,v0+ABBEAT[i]*ABB-.08);abStrip(t,i+1);g.save();g.globalAlpha=.9;ell(540,1060+430,0,0,'#000');g.restore()}
      else abStrip(t,0);abKids(t,abbeat(t)>.5)}
    else if(bt<40-.4){abGrid(t,v0+32*ABB-.2);for(let k=0;k<12;k++){const a=Math.abs(Math.sin(t*3+k));starShape(80+rnd(k+v)*920,560+rnd(k+9)*1100,10+a*16,t+k,'rgba(253,224,71,'+(.4+a*.6)+')')}abKids(t,1);pop(t,v0+32*ABB,'I know my ABCs! 🎉',540,1560,62,'#fff','#DB2777')}
    else{abGrid(t,-99);abKids(t,1);for(let j=0;j<6;j++){const p=((t*.6+j/6)%1);g.save();g.globalAlpha=1-p;txt(j%2?'♪':'♥',540+Math.sin(j*2.2)*300,1700-p*300,58,j%2?'#FDE047':'#F472B6',null);g.restore()}pop(t,v0+40*ABB,'Sing with me! 🎤',540,1560,62,'#fff','#2563EB')}}
  else if(t<ABV[0]-.3){abBg(t,0);const q=easeOut(prog(t,1,4));g.save();g.translate(540,1050);g.scale(q,q);rr(-380,-300,760,600,60,'#fff');g.lineWidth=14;g.strokeStyle='#EF4444';g.beginPath();g.roundRect(-380,-300,760,600,60);g.stroke();
      title3d('ABC',0,-60,280,'#FCA5A5','#EF4444',26,'#7F1D1D');txt('Let\'s learn the alphabet!',0,170,54,'#2563EB',null);g.restore();
    for(let i=0;i<26;i++){const p=prog(t,8+i*.5,9+i*.5);if(p>0){const a=i/26*Math.PI*2+t*.3;txt('ABCDEFGHIJKLMNOPQRSTUVWXYZ'[i],540+Math.cos(a)*400,1050+Math.sin(a)*500,70*backOut(Math.min(1,p*2)),ABCOL[i%8],'#fff')}}
    abKids(t,abbeat(t)>.5);pop(t,3,'Ready? 🔤',540,1560,64,'#fff','#EA580C');pop(t,18,'Here we go! 🎶',540,1560,64,'#fff','#16A34A')}
  else if(t>=ABV[1]+48*ABB-.2&&t<ABV[2]-.3){ // long break: alphabet train
    const b0=ABV[1]+48*ABB;abBg(t,2);const q=prog(t,b0,ABV[2]-.5);g.fillStyle='#A16207';g.fillRect(0,1500,W,24);for(let k=0;k<14;k++)rr(k*80-((t*120)%80),1520,50,14,4,'#78350F');
    const x0=lerp(1300,-26*190-400,q);engine(x0,1500,t);for(let i=0;i<26;i++)trainCar(x0+250+i*190,1500,i,t);
    const ci=Math.floor((540-(x0+250))/190);if(ci>=0&&ci<26){title3d('ABCDEFGHIJKLMNOPQRSTUVWXYZ'[ci],540,900,260,shade(ABCOL[ci%8],.35),ABCOL[ci%8],22,shade(ABCOL[ci%8],-.45))}
    abKids(t,1);pop(t,b0+.3,'All aboard the ABC train! 🚂',540,700,56,'#fff','#DC2626')}
  else if(t>=ABV[3]+48*ABB-.2){ // outro: quick A-Z recap
    const r0=ABV[3]+48*ABB+.3;abBg(t,3);const i=Math.min(25,Math.floor((t-r0)/ABB));
    if(t<r0)abGrid(t,-99);else{letterCard(i,t,r0+i*ABB,1060,.9);abStrip(t,i+1)}abKids(t,1);if(t>r0+26*ABB)confetti(t,r0+26*ABB,70);
    pop(t,r0-.2,'Super fast! ⚡',540,1560,62,'#fff','#EA580C');if(t>r0+26*ABB)pop(t,r0+26*ABB,'Well done! 🌟',540,1560,66,'#fff','#16A34A')}
  else{abBg(t,v<0?1:v);abGrid(t,-99);abKids(t,1)}
  if(t>=ABCARD){const q=easeOut(prog(t,ABCARD,ABCARD+.8));g.save();g.globalAlpha=q*.75;g.fillStyle='#1E3A8A';g.fillRect(0,0,W,H);g.restore();g.save();g.globalAlpha=q;
    popcornLogo(W/2,520,.85*backOut(prog(t,ABCARD,ABCARD+1)),0);txt('A Popcorn Productions video',W/2,880,46,'#FFE14D',null,'center',600);txt('A to Z, you did it! 🌟',W/2,990,64,'#fff','#2563EB');
    const sp=backOut(prog(t,ABCARD+.5,ABCARD+1.3));g.save();g.translate(W/2,1140);g.scale(sp,sp);rr(-250,-58,500,116,58,'#E11D48');g.lineWidth=6;g.strokeStyle='#fff';g.stroke();txt('▶  SUBSCRIBE',0,0,54,'#fff',null);g.restore();g.restore()}
  if(t<ABCARD){abtitle(t);abcap(t);g.save();g.globalAlpha=.9;popcornLogo(92,172,.24,0);g.restore()}
  if(t<.6){g.fillStyle=`rgba(0,0,0,${1-t/.6})`;g.fillRect(0,0,W,H)}
  const f=prog(t,ABEND-1.2,ABEND);if(f>0){g.fillStyle=`rgba(0,0,0,${f})`;g.fillRect(0,0,W,H)}
}
function abtitle(t){g.save();g.translate(615,170);const p=backOut(prog(t,.3,1.3));g.scale(p,p);g.fillStyle='#2563EB';g.beginPath();g.roundRect(-330,-66,660,132,66);g.fill();g.lineWidth=8;g.strokeStyle='#FDE047';g.stroke();txt('The Alphabet Song 🍎',0,2,56,'#FFFFFF',null);g.restore()}
function abcap(t){const i=ABCAPS.findIndex(([a,b])=>t>=a&&t<b);if(i<0)return;const [a,b,s]=ABCAPS[i];
  const al=Math.min(clamp((t-a)/.12),clamp((b-t)/.12));g.save();g.globalAlpha=al;let fs=64;g.font=`700 ${fs}px Fredoka, Baloo2`;let w=g.measureText(s).width;
  if(w>920){fs=Math.floor(fs*920/w);g.font=`700 ${fs}px Fredoka, Baloo2`;w=g.measureText(s).width}
  const h=120,y0=395;g.fillStyle='rgba(30,64,175,.92)';g.beginPath();g.roundRect(W/2-w/2-45,y0-h/2,w+90,h,40);g.fill();g.lineWidth=6;g.strokeStyle='#FDE047';g.stroke();
  const prg=clamp((t-a)/(8*ABB*.92));const x=W/2-w/2;g.textAlign='left';g.textBaseline='middle';g.fillStyle='#fff';g.fillText(s,x,y0+2);
  g.save();g.beginPath();g.rect(x,y0-60,w*prg,120);g.clip();g.fillStyle='#FFE14D';g.fillText(s,x,y0+2);g.restore();g.restore()}
window.draw=drawABC;
