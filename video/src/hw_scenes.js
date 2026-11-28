// ================= "Spooky Dance Song" (Halloween) — Popcorn Productions =================
const HWL=3.936, HW0=.4, HWS=4*HWL;
const hws=k=>HW0+k*HWS;
const HWCARD=138.0, HWEND=148.4;
const HWCH=['It\'s Halloween-o-ween, let\'s dance tonight!','Ghosts and pumpkins shining bright!','Wiggle, twist and jump so high,','Spooky fun under the sky!'];
const HWPLAN=[['C',HWCH],['bat',['Move your arms like a flying bat,','Flap, flap, flap, just like that!','Tiptoe soft, the witches creep,','Giggle out, no time to sleep!']],['C',HWCH],
 ['bones',['Shake your bones the skeleton way,','Rattle and clatter, hooray, hooray!','Spin around like a ghostly swirl,','Dance with every boy and girl!']],['C',HWCH],
 ['monster',['March like monsters, big and tall,','Stomp your feet and don\'t you fall!','Clap your hands with spooky cheer,','Halloween\'s the best time of year!']],['C',HWCH],
 ['bridge',['Smile and laugh, don\'t be afraid,','Fun and friends in every parade!','One more jump and spin around,','Spooky beats and happy sound!']],
 ['final',['Happy Halloween, dance all night!','Spooky fun feels just right!','That\'s right! 🎃',null]]];
const HWCAPS=[];HWPLAN.forEach(([k,ls],i)=>ls.forEach((s,l)=>{if(s)HWCAPS.push([hws(i)+l*HWL-.25,hws(i)+(l+1)*HWL-.25+(i===8&&l===2?.5:0),s])}));
const hwb=t=>Math.abs(Math.sin(Math.PI*(t-.395)/.492));
const HWK=[[0,'witch'],[1,'cat'],[2,'pumpkin'],[3,'ghost']];
function skeleton(x,y,s,t,o={}){g.save();g.translate(x,y-(o.hop||0));g.scale(s,s);const B='#F8FAFC',sh=Math.sin(t*12)*(o.shake?.25:0);
  g.strokeStyle=B;g.lineWidth=16;g.lineCap='round';[[-30,0],[30,0]].forEach(([dx],i)=>{g.beginPath();g.moveTo(dx*.5,-150);g.lineTo(dx+Math.sin(t*10+i*3)*(o.shake?14:0),-70);g.lineTo(dx,0);g.stroke()});
  ell(0,-160,48,22,B);rr(-8,-300,16,140,8,B);for(let k=0;k<4;k++){g.lineWidth=10;g.beginPath();g.ellipse(0,-270+k*28,46-k*4,12,0,0,Math.PI);g.stroke()}
  [-1,1].forEach(d=>{g.lineWidth=14;g.beginPath();g.moveTo(d*20,-290);g.lineTo(d*80,-240+Math.sin(t*12+d)*30*(o.shake?1:0));g.lineTo(d*110,-300+Math.sin(t*12+d)*40);g.stroke()});
  g.save();g.translate(0,-360);g.rotate(sh);ell(0,0,62,58,B);ell(-22,-4,16,18,'#1F2937');ell(22,-4,16,18,'#1F2937');ell(0,18,6,8,'#1F2937');g.strokeStyle='#1F2937';g.lineWidth=4;g.beginPath();g.arc(0,26,22,.2,Math.PI-.2);g.stroke();
  for(let k=-2;k<=2;k++){g.beginPath();g.moveTo(k*8,36);g.lineTo(k*8,46);g.stroke()}g.restore();g.restore()}
function monsterM(x,y,s,t,o={}){g.save();g.translate(x,y-(o.hop||0));g.scale(s*(o.dir||1),s);const C=o.c||'#22C55E';
  const st=o.march?Math.sin(t*Math.PI/.492):0;rr(-60,-90,40,90+st*10,16,shade(C,-.2));rr(20,-90,40,90-st*10,16,shade(C,-.2));
  ell(0,-200,110,130,C);for(let k=0;k<8;k++)ell(-90+k*26,-320+Math.abs(k-3.5)*8,16,24,shade(C,-.15));
  ell(0,-240,40,40,'#fff');ell(8,-240,18,20,'#1F2937');ell(14,-248,6,6,'#fff');rr(-50,-190,100,40,18,'#7F1D1D');g.fillStyle='#fff';for(let k=0;k<4;k++){g.beginPath();g.moveTo(-40+k*24,-190);g.lineTo(-28+k*24,-172);g.lineTo(-16+k*24,-190);g.fill()}
  const arm=o.clap?Math.abs(Math.sin(t*Math.PI/.492))*.8:0;[-1,1].forEach(d=>{g.save();g.translate(d*100,-210);g.rotate(d*(o.clap?-1.2+arm:.3));rr(-14,0,28,100,14,C);g.restore()});
  ell(-60,-330,14,30,'#A855F7',-.3);ell(60,-330,14,30,'#A855F7',.3);g.restore()}
function hwKids(t,o={}){const n=o.n||4,y=o.y||1860,sp=o.sp||190,x0=540-(n-1)*sp/2;
  for(let i=0;i<n;i++){const [k,c]=HWK[i%4];const h=o.jump?Math.abs(Math.sin(Math.PI*(t-.395)/(.492*2)+i*.4))*120:hwb(t+i*.15)*(o.h??30);
    let x=x0+i*sp;if(o.tiptoe)x+=Math.sin(t*1.5)*60;if(o.spin){g.save();g.translate(x,y);g.scale(Math.cos(t*4+i),1);costumeKid(k,0,0,o.s||.8,t,{c,hop:h,cheer:o.cheer});g.restore()}
    else costumeKid(k,x,y,o.s||.8,t,{c,hop:h,cheer:o.cheer||o.flap,dir:o.dir})}}
function hwChorus(t,s0){const L=Math.floor((t-s0+.25)/HWL);hauntedHouse(540,1640,.75,t);
  pumpkin(215,1720,.7,t,{lit:L>=1,glow:L>=1});pumpkin(865,1720,.7,t,{lit:L>=1,glow:L>=1});
  if(L>=1)for(let k=0;k<3;k++)ghost(280+k*260,1250-k*30,.5,t,{k,wave:1});
  hwKids(t,{jump:L===2,cheer:L!==1,h:40});
  pop(t,s0+.2,['Let\'s dance! 💃','Shine bright! ✨','Jump! 🦘','Spooky fun! 🌙'][Math.max(0,L)],540,1000,66,'#fff','#EA580C');
  if(L===1)pop(t,s0+HWL+.2,'Boo! 👻',260,1300,64,'#fff','#7C3AED');if(L===2)pop(t,s0+2*HWL+.2,'Wiggle! Twist!',540,1000,62,'#fff','#DB2777');if(L===3)pop(t,s0+3*HWL+.2,'Spooky fun! 🌙',540,1000,62,'#fff','#7C3AED')}
function hwVerse(k,t,s0){const L=Math.floor((t-s0+.25)/HWL),lt=t-s0-L*HWL;
  if(k==='bat'){if(L<2){for(let j=0;j<4;j++)bat(250+j*190,1280+Math.sin(t*3+j)*40,.7,t,j);hwKids(t,{flap:1,cheer:1,h:50});pop(t,s0+L*HWL+.2,L?'Flap, flap, flap! 🦇':'Like a bat! 🦇',540,1000,66,'#fff','#7C3AED')}
    else{hwKids(t,{tiptoe:L===2,h:L===2?8:40,cheer:L===3});witchHat(540,1380,.9);if(L===3)for(let j=0;j<4;j++){const p=((t*.8+j/4)%1);g.save();g.globalAlpha=1-p;txt('hee hee!',230+j*200,1450-p*220,46,'#fff','#DB2777');g.restore()}
      pop(t,s0+L*HWL+.2,L===2?'Shh... tiptoe! 🧙':'Giggle! 😆',540,1000,64,'#fff','#7C3AED')}}
  else if(k==='bones'){if(L<2){skeleton(540,1860,1.1,t,{shake:1,hop:hwb(t)*20});hwKids(t,{n:4,sp:200,s:.6,h:40,cheer:1});pop(t,s0+L*HWL+.2,L?'Rattle, clatter! 💀':'Shake your bones! 🦴',540,1000,64,'#fff','#475569')}
    else if(L===2){for(let j=0;j<5;j++){const a=t*2.5+j/5*Math.PI*2;ghost(540+Math.cos(a)*300,1350+Math.sin(a)*120,.5,t,{k:j,wave:1})}hwKids(t,{spin:1,h:20});pop(t,s0+2*HWL+.2,'Spin around! 🌀',540,1000,66,'#fff','#2563EB')}
    else{hwKids(t,{h:60,cheer:1});skeleton(870,1860,.55,t,{shake:1});pop(t,s0+3*HWL+.2,'Everybody dance! 🎉',540,1000,64,'#fff','#DB2777')}}
  else if(k==='monster'){const mx=L===0?lerp(-100,300,clamp(lt/HWL)):300;monsterM(mx,1860,.8,t,{march:L<2,clap:L===2,c:'#22C55E',hop:L===1?hwb(t)*40:0});monsterM(mx+460,1860,.7,t,{march:L<2,clap:L===2,c:'#3B82F6',dir:-1,hop:L===1?hwb(t+.2)*40:0});
    if(L>=1)hwKids(t,{n:2,sp:220,s:.7,h:L===1?50:30,cheer:L>=2});
    if(L===1){g.save();g.translate(Math.sin(t*40)*6,0);g.restore()}
    pop(t,s0+L*HWL+.2,['March! 👣','Stomp, stomp! 💥','Clap clap! 👏','Best time of year! 🎃'][L],540,1000,66,'#fff','#16A34A');if(L===3)confetti(t,s0+3*HWL,40)}
  else if(k==='bridge'){if(L===0){pumpkin(540,1640,1.8,t,{lit:1,glow:1});hwKids(t,{h:30,cheer:1,s:.7,sp:240});pop(t,s0+.2,'Don\'t be afraid! 😊',540,1000,64,'#fff','#EA580C')}
    else if(L===1){const q=prog(t,s0+HWL,s0+2*HWL);const list=[['kid0'],['ghost'],['pumpkin'],['skel'],['cat'],['monster'],['kid1']];list.forEach(([w],j)=>{const x=lerp(1250,-900,q)+j*300;
      if(w==='ghost')ghost(x,1820,.8,t,{k:j,wave:1});else if(w==='pumpkin')pumpkin(x,1860,.9,t,{lit:1,hop:hwb(t+j*.1)*30});else if(w==='skel')skeleton(x,1860,.75,t,{shake:1});else if(w==='cat')blackCat(x,1860,1.0,t,{dir:-1,hop:hwb(t)*20});else if(w==='monster')monsterM(x,1860,.6,t,{march:1,c:'#F97316',dir:-1});else costumeKid(w==='kid0'?0:1,x,1860,.8,t,{c:w==='kid0'?'witch':'cat',hop:hwb(t+j*.1)*30,dir:-1})});
      pop(t,s0+HWL+.2,'Halloween parade! 🎃👻',540,1000,60,'#fff','#7C3AED')}
    else if(L===2){hwKids(t,{jump:1,spin:Math.floor(lt/.984)%2});pop(t,s0+2*HWL+.2,'Jump and spin! 🌀',540,1000,64,'#fff','#2563EB')}
    else{hwKids(t,{h:50,cheer:1});for(let j=0;j<6;j++){const p=((t*.5+j/6)%1);g.save();g.globalAlpha=1-p;txt(j%2?'♫':'♪',200+j*130,1450-p*280,60,['#FDE047','#F97316','#A3E635'][j%3],null);g.restore()}pop(t,s0+3*HWL+.2,'Happy sounds! 🎶',540,1000,64,'#fff','#EA580C')}}
  else{ // final + outro party
    hauntedHouse(540,1640,.75,t);pumpkin(215,1720,.7,t,{lit:1,glow:1});pumpkin(865,1720,.7,t,{lit:1,glow:1});for(let k=0;k<3;k++)ghost(280+k*260,1250-k*30,.5,t,{k,wave:1});
    hwKids(t,{h:60,cheer:1});candyBucket(540,1900,.8,t);for(let j=0;j<8;j++){const p=((t*.4+j/8)%1);candy(rnd(j)*W,500+p*1300,.8,t*3+j,['#EF4444','#22C55E','#3B82F6','#FACC15'][j%4])}
    confetti(t,s0,50);pop(t,s0+.2,'Happy Halloween! 🎃',540,1000,64,'#fff','#EA580C');pop(t,s0+2*HWL+.1,'That\'s right! 👍',540,1000,70,'#fff','#16A34A')}}
function drawSpooky(t){g.setTransform(1,0,0,1,0,0);g.fillStyle='#000';g.fillRect(0,0,W,H);
  const i=Math.min(8,Math.floor((t-HW0+.25)/HWS));nightSkyH(t);g.save();g.translate(540,1765);g.scale(1.4,1.4);g.translate(-540,-1860);
  if(t<HW0-.25){hwKids(t,{})}else if(i>=0){const [k]=HWPLAN[i];if(k==='C')hwChorus(t,hws(i));else hwVerse(k,t,hws(i))}
  g.restore();
  if(t>=HWCARD){const q=easeOut(prog(t,HWCARD,HWCARD+.8));g.save();g.globalAlpha=q*.75;g.fillStyle='#2E1065';g.fillRect(0,0,W,H);g.restore();g.save();g.globalAlpha=q;
    popcornLogo(W/2,520,.85*backOut(prog(t,HWCARD,HWCARD+1)),0);txt('A Popcorn Productions video',W/2,880,46,'#FFE14D',null,'center',600);txt('Happy Halloween! 🎃👻',W/2,990,64,'#fff','#EA580C');
    const sp=backOut(prog(t,HWCARD+.5,HWCARD+1.3));g.save();g.translate(W/2,1140);g.scale(sp,sp);rr(-250,-58,500,116,58,'#E11D48');g.lineWidth=6;g.strokeStyle='#fff';g.stroke();txt('▶  SUBSCRIBE',0,0,54,'#fff',null);g.restore();g.restore()}
  if(t<HWCARD){hwtitle(t);hwcap(t);g.save();g.globalAlpha=.9;popcornLogo(92,172,.24,0);g.restore()}
  if(t<.3){g.fillStyle=`rgba(0,0,0,${1-t/.3})`;g.fillRect(0,0,W,H)}
  const f=prog(t,HWEND-1.2,HWEND);if(f>0){g.fillStyle=`rgba(0,0,0,${f})`;g.fillRect(0,0,W,H)}
}
function hwtitle(t){g.save();g.translate(615,170);const p=backOut(prog(t,.1,1.0));g.scale(p,p);g.fillStyle='#EA580C';g.beginPath();g.roundRect(-340,-66,680,132,66);g.fill();g.lineWidth=8;g.strokeStyle='#A3E635';g.stroke();txt('Spooky Dance Song 🎃',0,2,56,'#FFFFFF',null);g.restore()}
function hwcap(t){const i=HWCAPS.findIndex(([a,b])=>t>=a&&t<b);if(i<0)return;const [a,b,s]=HWCAPS[i];
  const al=Math.min(clamp((t-a)/.12),clamp((b-t)/.12));g.save();g.globalAlpha=al;let fs=62;g.font=`700 ${fs}px Fredoka, Baloo2`;let w=g.measureText(s).width;
  if(w>920){fs=Math.floor(fs*920/w);g.font=`700 ${fs}px Fredoka, Baloo2`;w=g.measureText(s).width}
  const h=120,y0=395;g.fillStyle='rgba(76,29,149,.92)';g.beginPath();g.roundRect(W/2-w/2-45,y0-h/2,w+90,h,40);g.fill();g.lineWidth=6;g.strokeStyle='#F97316';g.stroke();
  const prg=clamp((t-a)/(HWL*.9));const x=W/2-w/2;g.textAlign='left';g.textBaseline='middle';g.fillStyle='#fff';g.fillText(s,x,y0+2);
  g.save();g.beginPath();g.rect(x,y0-60,w*prg,120);g.clip();g.fillStyle='#FDBA74';g.fillText(s,x,y0+2);g.restore();g.restore()}
window.draw=drawSpooky;
