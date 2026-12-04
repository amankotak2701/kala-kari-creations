// ===== Bedtime Lullabies compilation frame (1920x1080) =====
const LSONGS=[['Ninni Aa Gayi','निन्नी आ गई','🌙'],['Twinkle Twinkle Little Star','','⭐'],['Rock-a-Bye Baby','','👶'],['Hush Little Baby','','🐦'],['Music Box Lullabies','50 min calm sleep music','🎶']];
window.LMODE=window.LMODE||0; // 0..4 = song index, 'intro', 'outro'
function lsky(t){const sk=g.createLinearGradient(0,0,0,H);sk.addColorStop(0,'#0B1446');sk.addColorStop(.65,'#312E81');sk.addColorStop(1,'#4C1D95');g.fillStyle=sk;g.fillRect(0,0,W,H);
  for(let i=0;i<140;i++){const a=.35+.65*Math.abs(Math.sin(Math.PI*2*t/6+i*1.7));ell(rnd(i)*W,rnd(i+50)*H,1.5+rnd(i+9)*2.5,1.5+rnd(i+9)*2.5,`rgba(255,255,255,${a})`)}
  for(let i=0;i<10;i++){const a=.4+.6*Math.abs(Math.sin(Math.PI*2*t/4+i));starShape(rnd(i+200)*W,rnd(i+300)*H*.9,8+a*8,0,`rgba(253,224,71,${a})`)}
  for(let i=0;i<3;i++){const x=((t/12+i/3)%1)*(W+600)-300;g.save();g.globalAlpha=.18;ell(x,150+i*330,220,60,'#fff');ell(x+120,130+i*330,140,55,'#fff');g.restore()}
  const sp=(t%12)/12;if(sp>.55&&sp<.75){const q=(sp-.55)/.2;g.save();g.globalAlpha=Math.sin(q*Math.PI);g.strokeStyle='#fff';g.lineWidth=4;g.beginPath();g.moveTo(300+q*600,80+q*250);g.lineTo(220+q*600,40+q*250);g.stroke();g.restore()}}
function lpanelL(t){moonFace(320,700,120,t,0,0);zzz(420,580,t,1.2);
  popcornLogo(320,170,.36,0);title3d('BEDTIME',320,370,96,'#C4B5FD','#7C3AED',18,'#3B0764');title3d('LULLABIES',320,490,86,'#FDE68A','#F59E0B',18,'#7C2D12');
  g.save();g.translate(320,950);rr(-230,-44,460,88,44,'#E11D48');g.lineWidth=5;g.strokeStyle='#FDE68A';g.stroke();g.fillStyle='#000';txt('⏰ 1 HOUR 💤',0,2,44,'#fff',null);g.restore()}
function lpanelR(t,k){txt('🎵 Now playing',1592,110,42,'#FDE68A',null);
  LSONGS.forEach(([n,h,e],i)=>{const y=200+i*150,on=i===k,x0=1310;g.save();if(on){g.globalAlpha=1;rr(x0,y-55,570,120,30,'rgba(253,224,71,.95)');g.lineWidth=5;g.strokeStyle='#fff';g.stroke()}else{g.globalAlpha=.85;rr(x0,y-55,570,120,30,'rgba(255,255,255,.12)')}g.fillStyle='#000';
    txt(e,x0+60,y+5,54,null,null);g.font='700 '+(n.length>18?30:36)+'px Fredoka, Baloo2';g.textAlign='left';g.textBaseline='middle';g.fillStyle=on?'#3B0764':'#fff';g.fillText((i+1)+'. '+n,x0+110,h?y-14:y+4);
    if(h){g.font='700 28px Baloo2, Fredoka';g.fillStyle=on?'#6D28D9':'#E9D5FF';g.fillText(h,x0+140,y+26)}g.restore();
    if(on){const b=Math.abs(Math.sin(t*3));txt('▶',x0+548-b*6,y+4,34,'#7C3AED',null)}});
  g.save();g.translate(1592,1000);rr(-240,-42,480,84,42,'#E11D48');txt('▶  SUBSCRIBE',0,2,40,'#fff',null);g.restore()}
function lframe(){g.save();g.shadowColor='rgba(253,224,71,.55)';g.shadowBlur=40;rr(648,-10,624,1100,24,'#1E1B4B');g.restore();g.lineWidth=6;g.strokeStyle='#FDE68A';g.beginPath();g.roundRect(650,-6,620,1092,22);g.stroke()}
const MBN={mb0:'Twinkle Twinkle Little Star',mb1:"Brahms' Lullaby",mb2:'Are You Sleeping? (Round)',mb3:'Moonlight Lullaby',mb4:'Little Star Dreams'};
function mbScene(t,m){const k=+m.slice(2);moonFace(960,330,150,t,0,0);glow(960,330,320,'rgba(253,230,138,.18)');
  const fl=Math.sin(Math.PI*2*t/12)*14;bigCloud(960,840+fl,1.6,'rgba(224,231,255,.95)');
  teddy(800,780+fl,.62,t,0);zzz(860,600+fl,t,1.1);owl(1130,770+fl,.55,t);
  [[300,700],[1620,640],[170,930],[1750,930]].forEach(([x,y],i)=>{g.save();g.globalAlpha=.9;starFace(x,y+Math.sin(Math.PI*2*t/6+i)*10,46,t,i,0);g.restore()});
  popcornLogo(110,110,.22,0);g.save();g.globalAlpha=.9;txt('Bedtime Lullabies · 1 Hour',1650,70,34,'#E0E7FF',null);g.restore();
  g.save();g.translate(960,1010);g.font='700 44px Fredoka, Baloo2';const w=g.measureText('🎶 Music Box: '+MBN[m]).width+90;rr(-w/2,-42,w,84,42,'rgba(76,29,149,.85)');g.lineWidth=4;g.strokeStyle='#FDE68A';g.stroke();g.fillStyle='#000';txt('🎶 Music Box: '+MBN[m],0,2,44,'#fff',null);g.restore()}
function drawLull(t){g.setTransform(1,0,0,1,0,0);lsky(t);const m=window.LMODE;if(typeof m==='string'&&m.startsWith('mb')){mbScene(t,m);return}
  if(m==='intro'||m==='outro'){moonFace(1560,330,140,t,0,0);zzz(1680,200,t,1.4);
    const p=m==='intro'?backOut(clamp(t/1.0)):1;g.save();g.translate(W/2,H/2);g.scale(p,p);g.translate(-W/2,-H/2);
    popcornLogo(W/2,200,.42,0);
    if(m==='intro'){title3d('BEDTIME',W/2,450,170,'#C4B5FD','#7C3AED',26,'#3B0764');title3d('LULLABIES',W/2,640,150,'#FDE68A','#F59E0B',26,'#7C2D12');txt('1 Hour of sleepy songs & music box lullabies 🌙💤',W/2,820,56,'#fff',null)}
    else{title3d('SWEET DREAMS!',W/2,470,150,'#C4B5FD','#7C3AED',26,'#3B0764');txt('A Popcorn Productions video',W/2,640,52,'#FDE68A',null);
      const sp=backOut(clamp((t-.6)/.8));g.save();g.translate(W/2,800);g.scale(sp,sp);rr(-300,-70,600,140,70,'#E11D48');g.lineWidth=7;g.strokeStyle='#fff';g.stroke();txt('▶  SUBSCRIBE',0,2,66,'#fff',null);g.restore();
      txt('Good night, little one 🌙',W/2,960,46,'#fff',null)}
    g.restore();return}
  lpanelL(t);lpanelR(t,m);lframe()}
window.draw=drawLull;
