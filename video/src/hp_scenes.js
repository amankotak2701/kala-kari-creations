// ---- "If You're Happy and You Know It" Short ----
const HPP=[6.971,10.629,14.323,18.016,21.690,25.398,29.091,32.780,36.643,40.332,44.035,47.743,51.412,55.105,58.804,62.507,66.430,70.129,73.832,77.516,81.199,84.892,88.596,92.279,96.203,99.886,103.599,107.283,110.971,114.655,118.363,122.031,125.723];
const HPB=.4615,HPN=32,HPCARD=125.75,HPEND=129.8,HPS=HPP[0]-.1;
const hpT=(n,b)=>HPP[n]+b*HPB; // b=0 pickup "If you're", actions land on beats 6 and 7
const HPACT=['clap your hands! 👏','stomp your feet! 🦶','shout "Hooray!" 🎉','do all three! 👏🦶🎉'];
const HPCAPS=[];for(let n=0;n<HPN;n++){const v=Math.floor(n/8),j=n%4,a=HPP[n]-.25;HPCAPS.push([a,HPP[n+1]-.25,j===2?['If you’re happy and you know it,','and you really want to show it! 😄']:['If you’re happy and you know it,',HPACT[v]],[HPP[n]-.02,hpT(n,4.2),hpT(n,4.2),j===2?hpT(n,7.6):hpT(n,5.7)]])}
function hpLine(t){let n=-1;for(let k=0;k<=HPN;k++)if(t>=HPP[k]-.25)n=k;const a=n>=0&&n<HPN?HPP[n]-.25:0,len=n>=0&&n<HPN?HPP[n+1]-HPP[n]:1;return {n,v:Math.floor(n/8),r:Math.floor(n/4)%2,j:((n%4)+4)%4,lt:(t-a)/len}}
const hpPulse=(t,c,w=.22)=>Math.max(0,1-Math.abs(t-c)/w);
function hpAct(t){const L=hpLine(t);const o={clap:0,stomp:0,hoo:0};if(L.n<0||L.n>=HPN||L.j===2)return o;const c1=hpT(L.n,6),c2=hpT(L.n,7);
  if(L.v===0)o.clap=Math.max(hpPulse(t,c1),hpPulse(t,c2));else if(L.v===1)o.stomp=Math.max(hpPulse(t,c1,.29),hpPulse(t,c2,.29));else if(L.v===2)o.hoo=t>c1-.15?Math.min(1,(t-c1+.15)/.17):0;
  else{o.clap=hpPulse(t,c1);o.stomp=hpPulse(t,c1+HPB/2,.25);o.hoo=t>c2-.1?1:0}return o}
function dust(x,y,k){if(k<=0)return;g.save();g.globalAlpha=k;for(let i=0;i<5;i++){const a=Math.PI+i/4*Math.PI;ell(x+Math.cos(a)*(60+(1-k)*60),y+Math.sin(a)*14,22*k+8,14*k+5,'rgba(180,140,90,.7)')}g.restore()}
function hpKid(i,x,y,s,t,A,o={}){const hop=(A.stomp?(1-A.stomp)*0:0)+(o.bounce||0);const up=A.hoo>0||A.clap>0;
  kid(i,x,y-hop,{s,t:t+i,happy:1,noHat:1,noScarf:1,trunk:up?1:.5,dir:o.dir||1});
  const hy=y-hop-290*s;if(A.clap>0){g.save();g.globalAlpha=A.clap;g.fillStyle='#000';txt('👏',x,hy-60*s,90*s*(.8+A.clap*.4),null,null);g.restore();for(let k=0;k<6;k++){const a=k/6*Math.PI*2;ell(x+Math.cos(a)*90*s*(1.3-A.clap*.3),hy-60*s+Math.sin(a)*70*s,6,6,'#FDE047')}}
  if(A.stomp>0)dust(x,y,A.stomp)}
function stompHop(t){const L=hpLine(t);if(L.n<0||L.n>=HPN||(L.v!==1&&L.v!==3)||L.j===2)return 0;const h=c=>{const d=c-t;return d>0&&d<.37?Math.sin(Math.PI*(1-d/.37))*60:0};const c1=hpT(L.n,6),c2=hpT(L.n,7);return L.v===3?h(c1+HPB/2):Math.max(h(c1),h(c2))}
function beach(t){sky('#38BDF8','#BAE6FD');mandalaSun(860,980,60,t);cloud(((t*14)%1500)-300,1060,.7);
  g.fillStyle='#0EA5E9';g.fillRect(-300,1380,W+600,200);for(let k=0;k<12;k++){const x=((k*120-t*40)%1440+1440)%1440-200;g.strokeStyle='rgba(255,255,255,.7)';g.lineWidth=5;g.beginPath();g.arc(x,1420+(k%3)*45,24,Math.PI*1.15,Math.PI*1.85);g.stroke()}
  g.fillStyle='#FDE68A';g.beginPath();g.moveTo(-300,1560);for(let x=-300;x<=W+300;x+=40)g.lineTo(x,1540+Math.sin(x*.01)*14);g.lineTo(W+300,2400);g.lineTo(-300,2400);g.fill();
  // palm + umbrella + ball
  g.save();g.translate(110,1600);rr(-14,-380,28,380,12,'#92400E');for(let k=0;k<5;k++){g.save();g.translate(0,-380);g.rotate(-1.4+k*.7+Math.sin(t*1.5)*.05);ell(90,0,100,26,'#16A34A');g.restore()}g.restore();
  g.save();g.translate(940,1640);rr(-6,-260,12,260,6,'#fff');g.beginPath();g.moveTo(-150,-240);g.quadraticCurveTo(0,-360,150,-240);g.closePath();g.fillStyle='#F43F5E';g.fill();g.restore();
  const by=1660-Math.abs(Math.sin(t*3))*80;ell(700,by,40,40,'#FACC15');ell(700,by,40,14,'#EF4444')}
function stage(t){const bg=g.createLinearGradient(0,0,0,H);bg.addColorStop(0,'#7C3AED');bg.addColorStop(1,'#DB2777');g.fillStyle=bg;g.fillRect(-300,0,W+600,H+600);
  for(let k=0;k<6;k++){g.save();g.globalAlpha=.18;g.translate(100+k*180,700);g.rotate(Math.sin(t*1.2+k)*.4);g.fillStyle=['#FDE047','#22D3EE','#F472B6'][k%3];g.beginPath();g.moveTo(-20,0);g.lineTo(20,0);g.lineTo(160,1200);g.lineTo(-160,1200);g.fill();g.restore()}
  // curtains
  g.fillStyle='#B91C1C';for(const d of[-1,1]){g.beginPath();const x0=d<0?-300:W+300;g.moveTo(x0,600);g.lineTo(540+d*480,600);g.quadraticCurveTo(540+d*400,1100,540+d*470,1600);g.lineTo(x0,1600);g.fill()}
  rr(-300,560,W+600,90,0,'#991B1B');for(let k=0;k<12;k++)ell(k*100,650,50,30,'#991B1B');
  g.fillStyle='#92400E';g.fillRect(-300,1600,W+600,800);g.fillStyle='#B45309';g.fillRect(-300,1600,W+600,30);
  for(let k=0;k<14;k++){const p=((t*.5+rnd(k))%1);ell(rnd(k+3)*W,700+p*900,5,5,['#FDE047','#fff','#F472B6'][k%3])}}
function hpScene(t){const L=hpLine(t);const A=hpAct(t);const v=Math.max(0,L.v),r=L.r;const sh=(A.stomp>0&&(v===1||v===3))?Math.sin(t*90)*12*A.stomp:0;g.translate(sh,0);
  const kids3=(xs,s,bounce=0)=>xs.forEach((x,i)=>hpKid(i===2?3:i,x,1840,s,t,A,{bounce:stompHop(t)+bounce*Math.abs(Math.sin(t*4+i)),dir:x>540?-1:1}));
  if(t<HPS-.15){springGarden(t,{petals:1});const p=easeOut(prog(t,.3,3.5));[0,1,3].forEach((k,i)=>kid(k,lerp(-200-i*150,330+i*210,p),1840,{s:.88,t:t+i,happy:1,noHat:1,noScarf:1,trunk:p>=1?1:.5,dir:1}));pop(t,1.5,'Are you happy? 😊',540,1180,70,'#fff','#F59E0B');return}
  if(v===0&&r===0){springGarden(t,{petals:1});kids3([330,540,750],.88,8)}
  else if(v===0){fairBg(t);monkey(290,1830,.7,t,{hop:A.clap*40});panda(800,1860,.62,t,{});hpKid(0,540,1840,.95,t,A);[[290,1500],[800,1520]].forEach(([x,y])=>{if(A.clap>0){g.save();g.globalAlpha=A.clap;g.fillStyle='#000';txt('👏',x,y,80,null,null);g.restore()}})}
  else if(v===1&&r===0){farmBg(t);kids3([330,540,750],.88)}
  else if(v===1){farmBg(t);const hop=stompHop(t);[0,1].forEach(i=>{elephant(i,i?780:300,1850-hop*.6,{s:.72,t,trunk:A.stomp>0?.9:.3,dir:i?-1:1});dust(i?790:300,1850,A.stomp)});hpKid(0,540,1840,.85,t,A,{bounce:hop})}
  else if(v===2&&r===0){beach(t);kids3([330,540,750],.88,A.hoo?30:6);if(A.hoo)confetti(t,hpT(L.n,6)-.1,60)}
  else if(v===2){fairBg(t);giraffe(260,1880,.45,t,{});kangaroo(810,1860,.55,t,{hop:A.hoo?60*Math.abs(Math.sin(t*6)):0});hpKid(1,520,1840,.95,t,A,{bounce:A.hoo?30*Math.abs(Math.sin(t*6)):0});if(A.hoo)confetti(t,hpT(L.n,6)-.1,60)}
  else{stage(t);kids3([380,540,700],.8,A.hoo?25:6);monkey(250,1880,.5,t,{hop:A.hoo?40:0});panda(830,1880,.45,t,{});if(A.hoo||r===1)confetti(t,HPP[L.n]-.25,r===1?90:50)}
  if(L.n>=0&&L.n<HPN&&L.j!==2){const pt=hpT(L.n,6)-.3;if(v===0)pop(t,pt,'CLAP! CLAP! 👏',540,1180,72,'#fff','#2563EB');if(v===1)pop(t,pt,'STOMP! STOMP! 🦶',540,1180,70,'#fff','#B45309');if(v===2)pop(t,pt,'HOORAY! 🎉',540,1180,90,'#fff','#DB2777');if(v===3)pop(t,pt,'👏 🦶 HOORAY!',540,1180,70,'#fff','#7C3AED')}
  if(L.j===2&&L.n<HPN)pop(t,hpT(L.n,4)-.2,'Show it! 😄',540,1180,64,'#fff','#16A34A')}
function drawHP(t){g.setTransform(1,0,0,1,0,0);g.fillStyle='#000';g.fillRect(0,0,W,H);
  g.save();g.translate(540,1900);g.scale(1.5,1.5);g.translate(-540,-1880);hpScene(t);g.restore();
  [HPP[0],HPP[8],HPP[16],HPP[24]].forEach((c,i)=>{const f=1-clamp(Math.abs(t-c+.25)/.18);if(f>0){g.fillStyle=`rgba(255,255,255,${f*.8})`;g.fillRect(0,0,W,H)}});
  // verse badge
  const L=hpLine(t);if(L.n>=0&&L.n<HPN){const v=L.v;g.save();g.translate(W/2,600);rr(-230,-40,460,80,40,['#2563EB','#B45309','#DB2777','#7C3AED'][v]);g.fillStyle='#000';txt(['👏 Clap','🦶 Stomp','🎉 Hooray','⭐ All three!'][v],0,2,44,'#fff',null);g.restore()}
  if(t>=HPCARD){const q=easeOut(prog(t,HPCARD,HPCARD+.6));g.save();g.globalAlpha=q*.78;g.fillStyle='#9D174D';g.fillRect(0,0,W,H);g.restore();g.save();g.globalAlpha=q;
    popcornLogo(W/2,520,.85*backOut(prog(t,HPCARD,HPCARD+.8)),0);txt('A Popcorn Productions video',W/2,880,46,'#FFE14D',null,'center',600);txt('Keep smiling! 😊',W/2,990,64,'#fff','#DB2777');
    const sp=backOut(prog(t,HPCARD+.3,HPCARD+1.0));g.save();g.translate(W/2,1140);g.scale(sp,sp);rr(-250,-58,500,116,58,'#E11D48');g.lineWidth=6;g.strokeStyle='#fff';g.stroke();txt('▶  SUBSCRIBE',0,0,54,'#fff',null);g.restore();g.restore()}
  if(t<HPCARD){hptitle(t);hpcap(t);g.save();g.globalAlpha=.9;popcornLogo(92,172,.24,0);g.restore()}
  const f=prog(t,HPEND-.6,HPEND);if(f>0){g.fillStyle=`rgba(0,0,0,${f})`;g.fillRect(0,0,W,H)}}
function hptitle(t){g.save();g.translate(615,170);g.fillStyle='#F59E0B';g.beginPath();g.roundRect(-340,-66,680,132,66);g.fill();g.lineWidth=8;g.strokeStyle='#fff';g.stroke();g.fillStyle='#000';txt('If You’re Happy 😊',0,2,56,'#FFFFFF',null);g.restore()}
function hpcap(t){const i=HPCAPS.findIndex(([a,b])=>t>=a&&t<b);if(i<0)return;const [a,b,ls]=HPCAPS[i];
  const al=Math.min(clamp((t-a)/.1),clamp((b-t)/.1));g.save();g.globalAlpha=al;const fs=[52,64];const ws=ls.map((s,k)=>{g.font=`700 ${fs[k]}px Fredoka, Baloo2`;return g.measureText(s).width});const w=Math.min(960,Math.max(...ws));
  const y0=420,h=170;g.fillStyle='rgba(194,65,12,.93)';g.beginPath();g.roundRect(W/2-w/2-40,y0-h/2,w+80,h,44);g.fill();g.lineWidth=6;g.strokeStyle='#FDE047';g.stroke();
  const wp=HPCAPS[i][3],p0=clamp((t-wp[0])/(wp[1]-wp[0])),p1=clamp((t-wp[2])/(wp[3]-wp[2]));
  ls.forEach((s,k)=>{g.font=`700 ${fs[k]}px Fredoka, Baloo2`;let ww=ws[k];let sc=Math.min(1,940/ww);g.save();const y=y0-38+k*76;g.translate(W/2,y);g.scale(sc,sc);g.textAlign='left';g.textBaseline='middle';const x=-ww/2;g.fillStyle='#fff';g.fillText(s,x,0);
    g.beginPath();g.rect(x,-50,ww*(k?p1:p0),100);g.clip();g.fillStyle='#FFE14D';g.fillText(s,x,0);g.restore()});g.restore()}
window.draw=drawHP;
window.ready=Promise.all([document.fonts.load('700 40px Baloo2','हा'),document.fonts.load('700 40px Fredoka'),document.fonts.load('600 40px Fredoka')]);
