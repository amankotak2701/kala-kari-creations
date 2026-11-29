// ================= "Healthy Tasty Food Song" — Popcorn Productions =================
// audio is edited: intro trimmed 5.6s and the chicken/fish round removed
const NXL=2.4, NX0=3.095, NXBL=19.2;
const nxb=k=>NX0+k*NXBL;
const NXCARD=176.5, NXEND=179.5;
const NXF=[
 [['Carrot','🥕','#FB923C'],['Apple','🍎','#EF4444'],['Carrot orange, crunchy bite,','Helps us see in darkest night!','Apple red or green or gold,','Keeps us healthy, brave and bold!'],['Crunch! 🥕','See in the dark! 👀','Red, green or gold! 🍎','Brave and bold! 💪']],
 [['Banana','🍌','#FACC15'],['Grapes','🍇','#A855F7'],['Banana yellow, soft and sweet,','Gives us energy on our feet!','Grapes so small and purple round,','Best little snacks that can be found!'],['Soft and sweet! 🍌','Energy! ⚡','Small and round! 🍇','Yummy snack! 😋']],
 [['Strawberry','🍓','#F43F5E'],['Watermelon','🍉','#22C55E'],['Strawberry red with seeds outside,','Juicy berry, summer\'s pride!','Watermelon, big and green,','Sweetest pink you\'ve ever seen!'],['Seeds outside! 🍓','So juicy! ☀️','Big and green! 🍉','Sweet pink inside! 💗']],
 [['Broccoli','🥦','#16A34A'],['Spinach','🥬','#15803D'],['Broccoli like little trees,','Makes us strong as strong can be!','Spinach leaves so dark and green,','Helps us grow and keeps us lean!'],['Little trees! 🌳','So strong! 💪','Dark green leaves! 🥬','Grow, grow, grow! 📏']],
 [['Potato','🥔','#B45309'],['Tomato','🍅','#DC2626'],['Potato brown beneath the ground,','Fills us up so good all round!','Tomato shiny, smooth and red,','Good in salads, good with bread!'],['Under the ground! 🥔','Fills us up! 😊','Shiny and red! 🍅','Salad and bread! 🥗']],
 [['Rice','🍚','#64748B'],['Bread','🍞','#D97706'],['Rice is white or sometimes brown,','Best thing that can be found!','Bread is warm and soft too,','Gives us strength the whole day through!'],['White or brown! 🍚','So good! 😋','Warm and soft! 🍞','Strength all day! 💪']],
 [['Cheese','🧀','#EAB308'],['Eggs','🥚','#A16207'],['Cheese is creamy, yellow, bright,','Every bite is a pure delight!','Eggs are oval, white or brown,','Protein power all around!'],['Creamy cheese! 🧀','Delight! 😍','Oval eggs! 🥚','Protein power! 💪']],
 [['Milk','🥛','#3B82F6'],['Honey','🍯','#F59E0B'],['Milk is white and good to drink,','Stronger bones than you can think!','Honey sweet, a sticky treat,','Every drop just can\'t be beat!'],['Glug, glug! 🥛','Strong bones! 🦴','Sticky and sweet! 🍯','Buzz buzz! 🐝']],
 [['Peanuts','🥜','#B45309'],['Mango','🥭','#F97316'],['Peanuts crunchy in their shell,','Nutty taste we love so well!','Mango, orange, tropical fruit,','Sweet and juicy, absolute!'],['Crunchy! 🥜','Nutty! 😋','Tropical mango! 🥭','Sweet and juicy! 🧡']]];
const NXCH=['Healthy, tasty, yum yum food,','Makes us happy, feels so good!','Healthy, tasty, yum yum food,','Eating well is understood!'];
const NXCHF=['Healthy, tasty, yum yum food,','Makes us happy, feels so good!','Fruits and veggies every day,','Keep the sickness far away!'];
const NXCAPS=[];NXF.forEach((b,k)=>{const s0=nxb(k);b[2].forEach((s,l)=>NXCAPS.push([s0+l*NXL-.2,s0+(l+1)*NXL-.2,s]));(k===8?NXCHF:NXCH).forEach((s,l)=>NXCAPS.push([s0+(4+l)*NXL-.2,s0+(5+l)*NXL-.2+(k===8&&l===3?.8:0),s]))});
const nxbt=t=>Math.abs(Math.sin(Math.PI*(t-.295+5.6)/.6));
function nxVerse(k,t,s0,L){const b=NXF[k],f=b[L<2?0:1],c=f[2],lt=t-s0-L*NXL;
  const gr=g.createLinearGradient(0,0,0,H);gr.addColorStop(0,shade(c,.75));gr.addColorStop(1,shade(c,.45));g.fillStyle=gr;g.fillRect(0,0,W,H);
  for(let i=0;i<16;i++){g.save();g.globalAlpha=.18;txt(f[1],(rnd(i+k*7)*W+t*30*(i%2?1:-1)+W*2)%W,520+rnd(i+3)*1300,60+rnd(i)*40,null,null);g.restore()}
  let dark=k===0&&L===1;if(dark){g.fillStyle='rgba(15,23,42,.85)';g.fillRect(0,0,W,H);for(let i=0;i<40;i++){g.globalAlpha=.4+.6*Math.abs(Math.sin(t*2+i));ell(rnd(i)*W,520+rnd(i+5)*1000,3,3,'#fff')}g.globalAlpha=1;moonFace(820,700,60,t,0,0)}
  const by=k===4&&L===0?1520:1120,bob=nxbt(t)*26;
  if(k===4&&L===0){g.fillStyle='#7C2D12';g.fillRect(0,1300,W,620);for(let i=0;i<30;i++)ell(rnd(i)*W,1330+rnd(i+2)*560,10,7,'#92400E');g.fillStyle='#22C55E';g.fillRect(0,1260,W,50)}
  g.save();g.translate(540,by-bob);const p=backOut(prog(t,s0+(L<2?0:2)*NXL-.1,s0+(L<2?0:2)*NXL+.4));g.scale(p,p);g.rotate(Math.sin(t*3)*.08);
  if(!(k===4&&L===0))glow(0,0,330,'rgba(255,255,255,.55)');txt(f[1],0,0,dark?300:380,null,null);g.restore();
  if(k===0&&L===2){txt('🍏',260,1180-bob,180,null,null);g.save();g.filter='hue-rotate(40deg) saturate(1.4)';txt('🍎',820,1180-bob,180,null,null);g.restore()}
  if(k===7&&L>=2)for(let i=0;i<4;i++){const a=t*3+i*1.6;txt('🐝',540+Math.cos(a)*300,1120+Math.sin(a*1.3)*200,70,null,null)}
  if(k===2&&L===3)for(let i=0;i<5;i++){const pp=((t*.6+i/5)%1);g.save();g.globalAlpha=1-pp;txt('💗',300+i*120,1300-pp*300,50,null,null);g.restore()}
  if(k===1&&L===1)for(let i=0;i<5;i++){const pp=((t*1.2+i/5)%1);g.save();g.globalAlpha=1-pp;txt('⚡',150+i*190,1500-pp*200,56,null,null);g.restore()}
  g.save();g.translate(540,1440);rr(-230,-55,460,110,55,c);g.lineWidth=7;g.strokeStyle='#fff';g.stroke();txt(f[0].toUpperCase(),0,4,64,'#fff',null);g.restore();
  const strong=/💪|Energy|bones|Grow/.test(b[3][L]);
  kid(0,180,1880-nxbt(t)*20,{s:.85,t,happy:1,noHat:1,noScarf:1,trunk:strong?1:.6});kid(1,900,1880-nxbt(t+.3)*20,{s:.85,t,happy:1,noHat:1,noScarf:1,trunk:strong?1:.6,dir:-1});
  if(dark){txt('👀',180,1590,70,null,null);txt('👀',900,1590,70,null,null)}
  pop(t,s0+L*NXL+.15,b[3][L],540,760,64,'#fff',shade(c,-.35))}
function nxKitchen(t){g.fillStyle='#FEF3C7';g.fillRect(0,0,W,H);for(let i=0;i<12;i++)for(let j=0;j<16;j++)if((i+j)%2)rr(i*90,480+j*90,90,90,0,'rgba(251,191,36,.12)');
  rr(330,620,420,360,20,'#BAE6FD');g.strokeStyle='#fff';g.lineWidth=14;g.strokeRect(330,620,420,360);g.beginPath();g.moveTo(540,620);g.lineTo(540,980);g.moveTo(330,800);g.lineTo(750,800);g.stroke();mandalaSun(650,720,40,t);
  rr(0,1600,W,320,0,'#D97706')}
function nxChorus(k,t,s0,L){nxKitchen(t);const b=NXF[k];
  [0,1,2,3].forEach(i=>kid(i,180+i*240,1720-nxbt(t+i*.2)*(L===1||L===3?40:10),{s:.9,t,happy:1,noHat:1,noScarf:1,trunk:L===1||L===3?1:.5,dir:i<2?1:-1}));
  rr(40,1560,1000,60,20,'#F97316');rr(60,1610,960,320,10,'#FDBA74');for(let i=0;i<10;i++)rr(60+i*96,1610,48,320,0,'rgba(255,255,255,.18)');
  [b[0][1],b[1][1],b[0][1],b[1][1]].forEach((e,i)=>{const x=180+i*240;ell(x,1560,95,26,'#fff');ell(x,1554,75,18,'#F1F5F9');txt(e,x,1515,90,null,null)});
  if(L===0||L===2)for(let i=0;i<4;i++){const pp=((t*.9+i/4)%1);g.save();g.globalAlpha=1-pp;txt('Yum!',180+i*240,1060-pp*160,50,'#fff','#EA580C');g.restore()}
  if(L===1||L===3)for(let i=0;i<6;i++){const pp=((t*.5+i/6)%1);g.save();g.globalAlpha=1-pp;txt('💖',120+i*170,1300-pp*300,54,null,null);g.restore()}
  const msg=k===8?['Yum yum! 😋','Feels so good! 💖','Fruits & veggies! 🥕🍎','Stay healthy! 💪']:['Yum yum! 😋','Feels so good! 💖','Yum yum food! 🍽️','Eat well! ✅'];pop(t,s0+(4+L)*NXL+.15,msg[L],540,860,64,'#fff','#EA580C')}
function drawFood(t){g.setTransform(1,0,0,1,0,0);g.fillStyle='#000';g.fillRect(0,0,W,H);
  const k=Math.floor((t-NX0+.2)/NXBL);
  if(t<NX0-.2){nxKitchen(t);const q=backOut(prog(t,.3,1.3));['🥕','🍎','🍌','🥦','🍇','🥛'].forEach((e,i)=>{const a=i/6*Math.PI*2+t;txt(e,540+Math.cos(a)*300*q,1150+Math.sin(a)*300*q,110,null,null)});pop(t,.8,'Let\'s eat healthy! 🍽️',540,1150,64,'#fff','#16A34A')}
  else if(k>=0&&k<9&&t<NXCARD){const s0=nxb(k),L=Math.floor((t-s0+.2)/NXL);if(L<4)nxVerse(k,t,s0,L);else nxChorus(k,t,s0,Math.min(3,L-4))}
  else{nxKitchen(t);for(let i=0;i<10;i++){const a=i/10*Math.PI*2+t*.5;txt(['🥕','🍎','🍌','🍇','🍓','🥦','🍅','🧀','🥛','🥭'][i],540+Math.cos(a)*330,1150+Math.sin(a)*330,90,null,null)}}
  if(t>=NXCARD){const q=easeOut(prog(t,NXCARD,NXCARD+.6));g.save();g.globalAlpha=q*.75;g.fillStyle='#14532D';g.fillRect(0,0,W,H);g.restore();g.save();g.globalAlpha=q;
    popcornLogo(W/2,520,.85*backOut(prog(t,NXCARD,NXCARD+.8)),0);txt('A Popcorn Productions video',W/2,880,46,'#FFE14D',null,'center',600);txt('Eat healthy, stay happy! 🍎',W/2,990,60,'#fff','#16A34A');
    const sp=backOut(prog(t,NXCARD+.3,NXCARD+1.0));g.save();g.translate(W/2,1140);g.scale(sp,sp);rr(-250,-58,500,116,58,'#E11D48');g.lineWidth=6;g.strokeStyle='#fff';g.stroke();txt('▶  SUBSCRIBE',0,0,54,'#fff',null);g.restore();g.restore()}
  if(t<NXCARD){nxtitle(t);nxcap(t);g.save();g.globalAlpha=.9;popcornLogo(92,172,.24,0);g.restore()}
  if(t<.4){g.fillStyle=`rgba(0,0,0,${1-t/.4})`;g.fillRect(0,0,W,H)}
  const f=prog(t,NXEND-.8,NXEND);if(f>0){g.fillStyle=`rgba(0,0,0,${f})`;g.fillRect(0,0,W,H)}
}
function nxtitle(t){g.save();g.translate(615,170);const p=backOut(prog(t,.2,1.0));g.scale(p,p);g.fillStyle='#16A34A';g.beginPath();g.roundRect(-340,-66,680,132,66);g.fill();g.lineWidth=8;g.strokeStyle='#FDE047';g.stroke();txt('Healthy Food Song 🍎',0,2,56,'#FFFFFF',null);g.restore()}
function nxcap(t){const i=NXCAPS.findIndex(([a,b])=>t>=a&&t<b);if(i<0)return;const [a,b,s]=NXCAPS[i];
  const al=Math.min(clamp((t-a)/.1),clamp((b-t)/.1));g.save();g.globalAlpha=al;let fs=62;g.font=`700 ${fs}px Fredoka, Baloo2`;let w=g.measureText(s).width;
  if(w>920){fs=Math.floor(fs*920/w);g.font=`700 ${fs}px Fredoka, Baloo2`;w=g.measureText(s).width}
  const h=120,y0=395;g.fillStyle='rgba(21,128,61,.92)';g.beginPath();g.roundRect(W/2-w/2-45,y0-h/2,w+90,h,40);g.fill();g.lineWidth=6;g.strokeStyle='#FDE047';g.stroke();
  const prg=clamp((t-a)/(NXL*.9));const x=W/2-w/2;g.textAlign='left';g.textBaseline='middle';g.fillStyle='#fff';g.fillText(s,x,y0+2);
  g.save();g.beginPath();g.rect(x,y0-60,w*prg,120);g.clip();g.fillStyle='#FFE14D';g.fillText(s,x,y0+2);g.restore();g.restore()}
window.draw=drawFood;
