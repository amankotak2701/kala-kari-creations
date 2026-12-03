// ================= "Baa Baa Black Sheep" Short — Popcorn Productions (edited audio, 66.5s) =================
const BBV=[0.3,18.46,36.83], BBOFF=[0,3.3,6.6,9.9,13.4], BBBR=54.03, BBCARD=63.6, BBEND=66.5;
const BBSH=[['black','#374151','#1F2937','little boy'],['white','#FFFFFF','#E5E7EB','little girl'],['brown','#B45309','#92400E','old man']];
const BBCAPS=[];BBSH.forEach(([c],k)=>{const v=BBV[k];const who=BBSH[k][3];[`Baa, baa, ${c} sheep, have you any wool?`,'Yes sir, yes sir, three bags full!','One for the master, one for the dame,',`And one for the ${who}`,'Who lives down the lane!'].forEach((s,l)=>BBCAPS.push([v+BBOFF[l]-.2,v+(l<4?BBOFF[l+1]:17.3)-.2,s]))});
['Giving, caring, sharing, helping,','Shows your way of loving!','Loving, caring, sharing, helping,','Are our ways of living!'].forEach((s,l)=>BBCAPS.push([BBBR+l*2.4-.2,BBBR+(l+1)*2.4-.2+(l===3?.6:0),s]));
const bbb=t=>Math.abs(Math.sin(Math.PI*(t-.03)/.828));
function sheepC(x,y,s,t,o={}){const d=o.dir||1,W1=o.w||'#FFFFFF',W2=o.w2||'#E5E7EB',F=o.face||'#3F3A36';g.save();g.translate(x,y-(o.hop||0));g.scale(s*d,s);
  const lg=(lx,p)=>{const a=o.walk?Math.sin(t*8+p)*.35:0;g.save();g.translate(lx,-60);g.rotate(a);rr(-10,0,20,62,8,F);ell(0,62,12,7,'#111827');g.restore()};lg(-55,0);lg(40,Math.PI);
  const puffs=[[-70,-90,40],[-30,-115,44],[20,-115,44],[60,-90,40],[-55,-55,38],[0,-60,46],[50,-55,38],[-10,-90,50]];puffs.forEach(([px,py,r])=>ell(px,py,r+4,r+4,W2));puffs.forEach(([px,py,r])=>ell(px,py,r,r,W1));ell(-95,-95,16,14,W1);lg(-30,Math.PI);lg(62,0);
  g.save();g.translate(95,-120);g.rotate(o.nod?Math.sin(t*8)*.18:0);ell(-28,-28,26,13,F,-.5);ell(30,-30,26,13,F,.5);ell(-26,-28,16,7,'#F9A8D4',-.5);ell(0,0,40,48,F);[[-20,-40,18],[0,-48,20],[20,-40,18]].forEach(([a,b,r])=>ell(a,b,r,r,W1));
  ell(-14,-4,9,11,'#fff');ell(14,-4,9,11,'#fff');ell(-12,-2,5,7,'#111827');ell(16,-2,5,7,'#111827');ell(-22,14,8,5,'rgba(244,114,182,.7)');ell(22,14,8,5,'rgba(244,114,182,.7)');
  g.strokeStyle='#fff';g.lineWidth=4;g.beginPath();g.arc(0,20,10,.2,Math.PI-.2);g.stroke();g.restore();g.restore()}
function woolBag(x,y,s,c,n){g.save();g.translate(x,y);g.scale(s,s);g.fillStyle='#D6B48A';g.beginPath();g.moveTo(-60,0);g.quadraticCurveTo(-75,-110,-30,-130);g.lineTo(30,-130);g.quadraticCurveTo(75,-110,60,0);g.closePath();g.fill();
  rr(-34,-150,68,26,10,'#A16207');for(let i=0;i<4;i++)ell(-30+i*20,-150,14,14,c);txt('WOOL',0,-55,30,'#7C2D12',null);if(n)txt(String(n),0,-95,34,'#7C2D12',null);g.restore()}
function bbFarm(t){farmBg(t,{noSun:1});mandalaSun(880,1000,50,t);g.fillStyle='#22C55E';g.fillRect(-300,1880,W+600,300);
  g.fillStyle='#FDE68A';g.beginPath();g.moveTo(620,1500);g.quadraticCurveTo(800,1700,1200,1760);g.lineTo(1200,1840);g.quadraticCurveTo(760,1780,560,1500);g.fill()}
function bbLane(t){sky('#7DD3FC','#E0F2FE');mandalaSun(860,1000,50,t);hills(t,'#A3E635','#84CC16','#65A30D');g.fillStyle='#4ADE80';g.fillRect(-300,1500,W+600,700);
  g.fillStyle='#FDE68A';g.beginPath();g.moveTo(-300,1900);g.quadraticCurveTo(400,1700,780,1560);g.lineTo(860,1580);g.quadraticCurveTo(500,1760,-300,2000);g.fill();
  g.save();g.translate(800,1620);g.scale(.75,.75);g.translate(-800,-1620);house(800,1620,1,t,'#F472B6');g.restore();for(let i=0;i<8;i++)marigold(80+i*120,1700+(i%2)*60,.6,['#F472B6','#FBBF24','#A78BFA'][i%3])}
function bbVerse(k,t,v){const L=Math.min(4,Math.floor((t-v+.2)/3.3)),lt=t-v,[cname,w1,w2,who]=BBSH[k];const face=k===0?'#111827':'#3F3A36';
  const bt=[v+BBOFF[1]+.5,v+BBOFF[1]+1.4,v+BBOFF[1]+2.3];
  if(L<=1){bbFarm(t);sheepC(470,1840,1.4,t,{w:w1,w2,face,nod:L===1,hop:L===1?bbb(t)*20:0});
    if(L===0){g.save();g.translate(640,1180);rr(-200,-60,400,120,50,'#fff');g.lineWidth=5;g.strokeStyle='#2563EB';g.stroke();g.fillStyle='#fff';g.beginPath();g.moveTo(-60,55);g.lineTo(-110,110);g.lineTo(-10,58);g.fill();txt('Any wool? 🧶',0,3,48,'#2563EB',null);g.restore()}
    else{g.save();g.translate(380,1220);rr(-170,-55,340,110,50,'#fff');g.lineWidth=5;g.strokeStyle='#16A34A';g.stroke();txt('Yes sir! 🐑',0,3,48,'#16A34A',null);g.restore();
      for(let i=0;i<3;i++){const p=backOut(prog(t,bt[i],bt[i]+.45));if(p<=0)continue;g.save();g.translate(330+i*190,1560);g.scale(p,p);g.translate(-(330+i*190),-1560);woolBag(330+i*190,1560,1.0,w1,i+1);g.restore()}
      if(t>bt[2]+.5)pop(t,bt[2]+.5,'Three bags full! 🧶',540,1000,60,'#fff','#7C3AED')}}
  else if(L===2){bbFarm(t);sheepC(540,1860,.95,t,{w:w1,w2,face});farmer(230,1880,.8,t,{pose:lt-BBOFF[2]>1?'up':'sway'});adult('dadi',850,1880,{s:.78,t,pose:lt-BBOFF[2]>2.2?'up':'sway',happy:1,dir:-1});
    [[230,1440,0],[850,1440,1.2]].forEach(([x,y,d],i)=>{const go=easeOut(prog(t,v+BBOFF[2]+d,v+BBOFF[2]+d+.9));woolBag(lerp(540,x,go),lerp(1560,y,go)-Math.sin(go*Math.PI)*220,.85,w1,0)});
    pop(t,v+BBOFF[2]+.1,'For the master & the dame! 🎁',540,1000,52,'#fff','#DC2626')}
  else{bbLane(t);const go=easeOut(prog(t,v+BBOFF[3],v+BBOFF[3]+1.4));const rx=560;
    if(k===2)adult('dada',rx,1840,{s:.85,t,pose:go>=1?'up':'wave',happy:1,dir:-1});else kid(k===0?0:1,rx,1840,{s:.95,t,happy:1,noHat:1,noScarf:1,trunk:go>=1?1:.6,dir:-1});
    woolBag(lerp(80,rx+90,go),lerp(1500,1560,go)-Math.sin(go*Math.PI)*300,.9,w1,0);sheepC(200,1900,.7,t,{w:w1,w2,face,hop:bbb(t)*15});
    pop(t,v+BBOFF[3]+.1,`For the ${who}! 💝`,540,1000,58,'#fff','#DB2777');
    if(L===4)for(let j=0;j<5;j++){const p=((t*.7+j/5)%1);g.save();g.globalAlpha=1-p;txt('♥',rx+Math.sin(j*2)*110,1350-p*220,46,'#F472B6',null);g.restore()}}}
function bbBridge(t){bbFarm(t);const L=Math.min(3,Math.floor((t-BBBR+.2)/2.4));
  BBSH.forEach(([c,w1,w2],i)=>sheepC(250+i*280,1860-bbb(t+i*.2)*30,.95,t,{w:w1,w2,face:i===0?'#111827':'#3F3A36',dir:i===2?-1:1}));
  
  const ic=[['🎁','Giving'],['🤗','Caring'],['🧶','Sharing'],['🤝','Helping']];
  ic.forEach(([e,w],i)=>{const tt=BBBR+(L===0||L===2?L:L-1)*2.4+i*.55;const p=backOut(prog(t,tt,tt+.4));if((L===1||L===3)){}const x=190+i*235,y=1150;g.save();g.translate(x,y);g.scale(Math.max(p,L%2?1:0),Math.max(p,L%2?1:0));ell(0,0,95,95,'#fff');g.lineWidth=6;g.strokeStyle=['#EF4444','#F59E0B','#22C55E','#3B82F6'][i];g.beginPath();g.arc(0,0,95,0,7);g.stroke();g.fillStyle='#000';txt(e,0,-10,80,null,null);txt(w,0,60,30,['#EF4444','#F59E0B','#16A34A','#2563EB'][i],null);g.restore()});
  for(let j=0;j<7;j++){const p=((t*.5+j/7)%1);g.save();g.globalAlpha=1-p;txt('♥',540+Math.sin(j*2.2)*380,1500-p*300,52,'#F472B6',null);g.restore()}
  pop(t,BBBR+2*2.4+.1,'Loving & sharing! 💖',540,960,60,'#fff','#DB2777')}
function drawBaa(t){g.setTransform(1,0,0,1,0,0);g.fillStyle='#000';g.fillRect(0,0,W,H);
  g.save();g.translate(540,1770);g.scale(1.25,1.25);g.translate(-540,-1860);
  const k=BBV.findIndex(v=>t>=v-.2&&t<v+17.3);
  if(t<BBV[0]-.2){bbFarm(t);sheepC(420,1830,1.25,t,{w:BBSH[0][1],w2:BBSH[0][2],face:'#111827'})}
  else if(k>=0)bbVerse(k,t,BBV[k]);else if(t>=BBBR-.4)bbBridge(t);else{const kk=BBV.filter(v=>v<=t).length-1;bbVerse(kk,t,BBV[kk])}
  g.restore();
  if(t>=BBCARD){const q=easeOut(prog(t,BBCARD,BBCARD+.6));g.save();g.globalAlpha=q*.75;g.fillStyle='#14532D';g.fillRect(0,0,W,H);g.restore();g.save();g.globalAlpha=q;
    popcornLogo(W/2,520,.85*backOut(prog(t,BBCARD,BBCARD+.8)),0);txt('A Popcorn Productions video',W/2,880,46,'#FFE14D',null,'center',600);txt('Sharing is caring! 🐑💖',W/2,990,62,'#fff','#16A34A');
    const sp=backOut(prog(t,BBCARD+.3,BBCARD+1.0));g.save();g.translate(W/2,1140);g.scale(sp,sp);rr(-250,-58,500,116,58,'#E11D48');g.lineWidth=6;g.strokeStyle='#fff';g.stroke();txt('▶  SUBSCRIBE',0,0,54,'#fff',null);g.restore();g.restore()}
  if(t<BBCARD){bbtitle(t);bbcap(t);g.save();g.globalAlpha=.9;popcornLogo(92,172,.24,0);g.restore()}
  const f=prog(t,BBEND-.6,BBEND);if(f>0){g.fillStyle=`rgba(0,0,0,${f})`;g.fillRect(0,0,W,H)}
}
function bbtitle(t){g.save();g.translate(615,170);g.fillStyle='#16A34A';g.beginPath();g.roundRect(-340,-66,680,132,66);g.fill();g.lineWidth=8;g.strokeStyle='#FDE047';g.stroke();txt('Baa Baa Black Sheep 🐑',0,2,54,'#FFFFFF',null);g.restore()}
function bbcap(t){const i=BBCAPS.findIndex(([a,b])=>t>=a&&t<b);if(i<0)return;const [a,b,s]=BBCAPS[i];
  const al=Math.min(clamp((t-a)/.1),clamp((b-t)/.1));g.save();g.globalAlpha=al;let fs=62;g.font=`700 ${fs}px Fredoka, Baloo2`;let w=g.measureText(s).width;
  if(w>920){fs=Math.floor(fs*920/w);g.font=`700 ${fs}px Fredoka, Baloo2`;w=g.measureText(s).width}
  const h=120,y0=395;g.fillStyle='rgba(21,128,61,.92)';g.beginPath();g.roundRect(W/2-w/2-45,y0-h/2,w+90,h,40);g.fill();g.lineWidth=6;g.strokeStyle='#FDE047';g.stroke();
  const prg=clamp((t-a)/((b-a)*.85));const x=W/2-w/2;g.textAlign='left';g.textBaseline='middle';g.fillStyle='#fff';g.fillText(s,x,y0+2);
  g.save();g.beginPath();g.rect(x,y0-60,w*prg,120);g.clip();g.fillStyle='#FFE14D';g.fillText(s,x,y0+2);g.restore();g.restore()}
window.draw=drawBaa;
