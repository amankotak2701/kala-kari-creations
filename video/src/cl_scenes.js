// ================= "Animal Fair" — Popcorn Productions =================
const CLL=5.052, CLS=[9.7,29.91,50.12,70.33,90.54,110.75,133.49], CLK=['C','V1','C','V2','C','V3','F'];
const CLCARD=154.4, CLEND=157.8;
const CLLY={C:['We went to the animal fair, hooray!','The birds and beasts were there today!','The monkey laughed and combed his hair,','Such a funny sight everywhere!'],
 V1:['The elephant danced with a kangaroo,','The parrot sang, "How do you do?"','The tiger played on his big bass drum,','Boom, boom, boom, it made us hum!'],
 V2:['The panda juggled three red balls,','The peacock danced through rainbow halls,','The lion roared, "Let\'s sing together!"','And all the crowd cheered loud forever!'],
 V3:['The hippo splashed in a bubbly pool,','The fox told jokes, he\'s super cool!','When the moon came out, we said goodnight,','Every critter, soft and bright.'],
 F:['We went to the animal fair,','We sang and danced the night away!','The monkey waved from his rocking chair,','Goodbye, goodbye to the animal fair!']};
const CLCAPS=[];CLS.forEach((s0,i)=>CLLY[CLK[i]].forEach((s,l)=>CLCAPS.push([s0+l*CLL-.25,i===6&&l===3?CLCARD:s0+(l+1)*CLL-.25,s])));
const clb=t=>Math.abs(Math.sin(Math.PI*(t-.45)/.6315));
function comb(x,y,s,t){g.save();g.translate(x+Math.sin(t*10)*20,y);g.rotate(-.3);g.scale(s,s);rr(-50,-10,100,20,6,'#F472B6');for(let k=0;k<10;k++)rr(-46+k*10,8,4,22,2,'#F472B6');g.restore()}
function speech(x,y,txtS,col){g.save();g.translate(x,y);const w=Math.max(220,txtS.length*26);rr(-w/2,-50,w,100,40,'#fff');g.lineWidth=5;g.strokeStyle=col;g.beginPath();g.roundRect(-w/2,-50,w,100,40);g.stroke();g.fillStyle='#fff';g.beginPath();g.moveTo(-30,48);g.lineTo(-50,90);g.lineTo(0,48);g.fill();txt(txtS,0,2,44,col,null);g.restore()}
function rockingChairM(x,y,s,t){g.save();g.translate(x,y);g.rotate(Math.sin(t*1.6)*.08);g.scale(s,s);g.strokeStyle='#92400E';g.lineWidth=14;g.beginPath();g.arc(0,-260,300,Math.PI*.38,Math.PI*.62);g.stroke();rr(-90,-160,180,24,10,'#B45309');rr(-90,-400,24,250,10,'#B45309');rr(66,-400,24,250,10,'#B45309');rr(-90,-410,180,30,10,'#B45309');rr(-80,-150,14,130,6,'#92400E');rr(66,-150,14,130,6,'#92400E');monkey(0,-150,.9,t,{up:Math.sin(t*6)>0});g.restore()}
function clKids(t,o={}){const ids=o.ids||[0,1],sp=o.sp||180,x0=(o.x0??540)-(ids.length-1)*sp/2;ids.forEach((k,i)=>{kid(k,x0+i*sp,(o.y||1880)-clb(t+i*.2)*(o.h??25),{s:o.s||.7,t,happy:1,noHat:1,noScarf:1,trunk:o.cheer?1:.5,dir:o.dir||(i?-1:1)});if(o.balloons)balloon(x0+i*sp+(i?40:-40),(o.y||1880)-420*(o.s||.7)/.7,.6,['#EF4444','#3B82F6','#FACC15','#A855F7'][k%4],t,k)})}
function clNotes(t,y=1350){for(let j=0;j<6;j++){const p=((t*.5+j/6)%1);g.save();g.globalAlpha=1-p;txt(j%2?'♫':'♪',200+j*130,y-p*260,58,['#FDE047','#F472B6','#60A5FA'][j%3],null);g.restore()}}
function clChorus(t,s0,ci){const L=Math.floor((t-s0+.25)/CLL),lt=t-s0-L*CLL;fairBg(t,{dusk:ci===2});
  if(L===0){clKids(t,{ids:[0,1,2],x0:lerp(-100,540,easeOut(clamp(lt/2))),balloons:1,cheer:1,h:40});for(let k=0;k<5;k++)balloon(150+k*190,1250-((t*60+k*130)%500),.5,['#EF4444','#3B82F6','#FACC15','#A855F7','#22C55E'][k],t,k);pop(t,s0+.2,'Hooray! 🎉',540,1000,76,'#fff','#DB2777')}
  else if(L===1){const q=prog(t,s0+CLL,s0+2*CLL);const x=lerp(1300,-1200,q);elephant(0,x,1860,{s:.85,t,walk:1});giraffe(x+400,1860,.6,t,{walk:1});bear(x+700,1860,.7,t,{hat:1,hop:clb(t)*20});lionC(x+1000,1860,.6,t,{});kangaroo(x+1300,1860,.75,t,{hop:clb(t)*60});
    for(let k=0;k<4;k++)birdS(((t*120+k*300)%1400)-200,1200+k*40+Math.sin(t*3+k)*20,.8,t,['#60A5FA','#F472B6','#FACC15','#22C55E'][k]);pop(t,s0+CLL+.2,'Birds and beasts! 🐘🦒',540,1000,62,'#fff','#16A34A')}
  else if(L===2){monkey(540,1880,1.3,t,{up:0});comb(600,1520,1.3,t);for(let k=0;k<3;k++){const p=((t*.8+k/3)%1);g.save();g.globalAlpha=1-p;txt('✨',380+k*140,1400-p*200,50,null,null);g.restore()}clKids(t,{ids:[0,1],sp:700,s:.65,cheer:1});pop(t,s0+2*CLL+.2,'Combing his hair! 💇',540,1000,62,'#fff','#92400E')}
  else{monkey(540,1880,1.3,t,{up:1,hop:clb(t)*40});clKids(t,{ids:[0,1],sp:700,s:.65,cheer:1,h:50});for(let k=0;k<4;k++){const p=((t*.8+k/4)%1);g.save();g.globalAlpha=1-p;txt('Ha ha!',230+k*200,1400-p*220,48,'#fff','#EA580C');g.restore()}pop(t,s0+3*CLL+.2,'So funny! 😂',540,1000,66,'#fff','#EA580C')}}
function clVerse(k,t,s0){const L=Math.floor((t-s0+.25)/CLL),lt=t-s0-L*CLL;
  if(k==='V1'){fairBg(t,{});
    if(L===0){const d=Math.sin(t*Math.PI/.6315);elephant(1,330,1880,{s:1.0,t,trunk:.8+d*.2,rot:d*.05});kangaroo(800,1880,.95,t,{dir:-1,dance:1,hop:clb(t)*50});clNotes(t);pop(t,s0+.2,'Dance, dance! 💃',540,1000,64,'#fff','#DB2777')}
    else if(L===1){parrot(540,1500,1.6,t,{talk:Math.sin(t*12)>0});rr(480,1620,160,14,6,'#92400E');speech(540,1180,'How do you do? 👋','#16A34A');clKids(t,{ids:[2,3],sp:600,s:.7,cheer:1})}
    else{tiger(400,1880,1.0,t,{drum:1});drumKit(700,1880,1.2,t,1);const b=Math.max(0,Math.cos(t*Math.PI*2/.6315));g.save();g.globalAlpha=b;txt('BOOM!',700,1440-b*40,80*(1+b*.2),'#fff','#DC2626');g.restore();if(L===3)clNotes(t,1300);pop(t,s0+L*CLL+.2,L===2?'Big bass drum! 🥁':'Boom, boom, boom! 🎶',540,1000,62,'#fff','#DC2626')}}
  else if(k==='V2'){fairBg(t,{dusk:1});
    if(L===0){panda(540,1880,1.1,t,{juggle:1});clKids(t,{ids:[0,1],sp:680,s:.65,cheer:1});pop(t,s0+.2,'Juggle, juggle! 🔴',540,1000,64,'#fff','#DC2626')}
    else if(L===1){g.save();g.globalAlpha=.85;['#EF4444','#F97316','#FACC15','#22C55E','#3B82F6','#8B5CF6'].forEach((c,i)=>{g.strokeStyle=c;g.lineWidth=28;g.beginPath();g.arc(540,1700,440-i*28,Math.PI,0);g.stroke()});g.restore();peacock(540,1880,1.0,t,{open:.6+.4*Math.abs(Math.sin(t*2))});pop(t,s0+CLL+.2,'Rainbow dance! 🌈',540,1000,64,'#fff','#7C3AED')}
    else if(L===2){lionC(540,1880,1.5,t,{roar:Math.sin(t*4)>0});speech(540,1160,'Let\'s sing together! 🎤','#D97706');clNotes(t,1350)}
    else{lionC(540,1880,1.1,t,{});panda(230,1880,.6,t,{});bear(860,1880,.6,t,{up:1,hop:clb(t)*30});clKids(t,{ids:[2,3],sp:280,s:.6,cheer:1,h:40});confetti(t,s0+3*CLL,50);pop(t,s0+3*CLL+.2,'Hip hip hooray! 👏',540,1000,64,'#fff','#DB2777')}}
  else{ // V3: evening into night
    fairBg(t,{dusk:L<2,night:L>=2});
    if(L===0){bubblePool(540,1820,1.1,t);hippo(380,1810,.8,t,{});pop(t,s0+.2,'Splish, splash! 💦',540,1000,66,'#fff','#0284C7')}
    else if(L===1){fox(540,1880,1.15,t,{laugh:1,hop:clb(t)*20});clKids(t,{ids:[0,1],sp:680,s:.65,cheer:1});for(let k=0;k<4;k++){const p=((t*.8+k/4)%1);g.save();g.globalAlpha=1-p;txt('Hee hee!',230+k*200,1400-p*220,46,'#fff','#EA580C');g.restore()}pop(t,s0+CLL+.2,'Super cool fox! 😎',540,1000,62,'#fff','#EA580C')}
    else{clKids(t,{ids:[0,1,2,3],sp:200,s:.65,h:5});for(let k=0;k<14;k++){const a=Math.abs(Math.sin(t*2+k));ell(100+rnd(k)*880+Math.sin(t+k)*30,1300+rnd(k+4)*400,6+a*4,6+a*4,'rgba(253,230,138,'+(.3+a*.7)+')')}
      if(L===2)pop(t,s0+2*CLL+.2,'Goodnight, moon! 🌙',540,1000,62,'#fff','#4338CA');else{zzz(800,1400,t,1.1);pop(t,s0+3*CLL+.2,'So soft and bright ✨',540,1000,60,'#fff','#4338CA')}}}}
function clFinal(t,s0){const L=Math.floor((t-s0+.25)/CLL);fairBg(t,{night:1});for(let k=0;k<12;k++){const on=(Math.floor(t*3)+k)%2;ell(-60+k*100,1150+Math.sin((k+.5)/12*Math.PI)*60,10,10,on?'#FDE047':'#F472B6')}
  if(L===0||L===1){clKids(t,{ids:[0,1,2,3],sp:200,s:.65,cheer:1,h:50});kangaroo(150,1880,.6,t,{hop:clb(t)*50});bear(930,1880,.55,t,{up:1,hat:1});clNotes(t,1300);pop(t,s0+L*CLL+.2,L?'Dance all night! 💃':'What a fair! 🎡',540,1000,64,'#fff','#DB2777')}
  else{rockingChairM(540,1880,1.0,t);clKids(t,{ids:[0,1],sp:700,s:.65,cheer:1});if(L===3){for(let j=0;j<5;j++){const p=((t*.6+j/5)%1);g.save();g.globalAlpha=1-p;txt('👋',540+Math.sin(j*2.2)*300,1450-p*260,58,null,null);g.restore()}}pop(t,s0+L*CLL+.2,L===2?'Rock-a-rock! 🪑':'Goodbye! 👋',540,1000,66,'#fff','#7C3AED')}}
function drawFair(t){g.setTransform(1,0,0,1,0,0);g.fillStyle='#000';g.fillRect(0,0,W,H);
  g.save();g.translate(540,1765);g.scale(1.3,1.3);g.translate(-540,-1860);
  const i=CLS.findIndex((s0,j)=>t>=s0-.25&&t<(j<6?CLS[j+1]:CLEND+1)-.25);
  if(t<CLS[0]-.25){fairBg(t,{});const q=easeOut(prog(t,1,7));for(let k=0;k<6;k++)balloon(140+k*160,lerp(2000,1250,clamp(q*1.2-k*.05)),.6,['#EF4444','#3B82F6','#FACC15','#A855F7','#22C55E','#F97316'][k],t,k);
    g.save();g.translate(540,1340);g.scale(backOut(prog(t,1.5,2.5)),backOut(prog(t,1.5,2.5)));rr(-300,-70,600,140,30,'#DC2626');g.lineWidth=8;g.strokeStyle='#FDE047';g.beginPath();g.roundRect(-300,-70,600,140,30);g.stroke();txt('Animal Fair 🎪',0,4,64,'#fff',null);g.restore();
    clKids(t,{ids:[0,1],sp:500,s:.7,cheer:1});pop(t,5,'Welcome! 🎈',540,1000,66,'#fff','#DB2777')}
  else if(i>=0){const k=CLK[i],s0=CLS[i];if(k==='C')clChorus(t,s0,i/2);else if(k==='F')clFinal(t,s0);else clVerse(k,t,s0)}
  g.restore();
  if(t>=CLCARD){const q=easeOut(prog(t,CLCARD,CLCARD+.8));g.save();g.globalAlpha=q*.75;g.fillStyle='#4C1D95';g.fillRect(0,0,W,H);g.restore();g.save();g.globalAlpha=q;
    popcornLogo(W/2,520,.85*backOut(prog(t,CLCARD,CLCARD+1)),0);txt('A Popcorn Productions video',W/2,880,46,'#FFE14D',null,'center',600);txt('See you at the fair! 🎪',W/2,990,64,'#fff','#DB2777');
    const sp=backOut(prog(t,CLCARD+.5,CLCARD+1.3));g.save();g.translate(W/2,1140);g.scale(sp,sp);rr(-250,-58,500,116,58,'#E11D48');g.lineWidth=6;g.strokeStyle='#fff';g.stroke();txt('▶  SUBSCRIBE',0,0,54,'#fff',null);g.restore();g.restore()}
  if(t<CLCARD){cltitle(t);clcap(t);g.save();g.globalAlpha=.9;popcornLogo(92,172,.24,0);g.restore()}
  if(t<.6){g.fillStyle=`rgba(0,0,0,${1-t/.6})`;g.fillRect(0,0,W,H)}
  const f=prog(t,CLEND-1.2,CLEND);if(f>0){g.fillStyle=`rgba(0,0,0,${f})`;g.fillRect(0,0,W,H)}
}
function cltitle(t){g.save();g.translate(615,170);const p=backOut(prog(t,.3,1.3));g.scale(p,p);g.fillStyle='#DC2626';g.beginPath();g.roundRect(-300,-66,600,132,66);g.fill();g.lineWidth=8;g.strokeStyle='#FDE047';g.stroke();txt('The Animal Fair 🎪',0,2,56,'#FFFFFF',null);g.restore()}
function clcap(t){const i=CLCAPS.findIndex(([a,b])=>t>=a&&t<b);if(i<0)return;const [a,b,s]=CLCAPS[i];
  const al=Math.min(clamp((t-a)/.12),clamp((b-t)/.12));g.save();g.globalAlpha=al;let fs=62;g.font=`700 ${fs}px Fredoka, Baloo2`;let w=g.measureText(s).width;
  if(w>920){fs=Math.floor(fs*920/w);g.font=`700 ${fs}px Fredoka, Baloo2`;w=g.measureText(s).width}
  const h=120,y0=395;g.fillStyle='rgba(153,27,27,.92)';g.beginPath();g.roundRect(W/2-w/2-45,y0-h/2,w+90,h,40);g.fill();g.lineWidth=6;g.strokeStyle='#FDE047';g.stroke();
  const prg=clamp((t-a)/(CLL*.9));const x=W/2-w/2;g.textAlign='left';g.textBaseline='middle';g.fillStyle='#fff';g.fillText(s,x,y0+2);
  g.save();g.beginPath();g.rect(x,y0-60,w*prg,120);g.clip();g.fillStyle='#FFE14D';g.fillText(s,x,y0+2);g.restore();g.restore()}
window.draw=drawFair;
