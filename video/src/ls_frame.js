// ===== Learning Songs compilation frame (1920x1080) =====
const LSS=[['ABC Song','✏️','Alphabet A-Z'],['This Old Man','🧮','Count 1 to 10'],['Insects Song','🐞','20 insect names'],['Healthy Food Song','🍎','Fruits & veggies'],['Spring Time Family Band','🥁','Musical instruments'],['School Days Song','🎒','Going to school']];
window.LMODE=window.LMODE||0;
function lsbg(t){const sk=g.createLinearGradient(0,0,0,H);sk.addColorStop(0,'#FEF3C7');sk.addColorStop(1,'#FDE68A');g.fillStyle=sk;g.fillRect(0,0,W,H);
  for(let i=0;i<10;i++)for(let j=0;j<6;j++)if((i+j)%2)rr(i*200,j*200,200,200,0,'rgba(251,191,36,.12)');
  const ch='ABC123★✏️';for(let i=0;i<22;i++){const p=((t/12+rnd(i))%1);const x=rnd(i+5)*W,y=H+60-p*(H+160);if(x>630&&x<1290)continue;g.save();g.globalAlpha=.35;g.translate(x,y);g.rotate(Math.sin(Math.PI*2*t/12+i)*.3);txt('ABCDE12345'[i%10],0,0,60+rnd(i+2)*40,['#EF4444','#3B82F6','#22C55E','#A855F7','#F97316'][i%5],null);g.restore()}}
function lspanelL(t){rr(40,40,560,1000,30,'#92400E');rr(64,64,512,952,20,'#14532D');
  g.fillStyle='#000';popcornLogo(320,190,.32,0);
  g.save();g.font='700 92px Fredoka, Baloo2';g.textAlign='center';g.fillStyle='#FDE047';g.fillText('LEARNING',320,420);g.fillStyle='#fff';g.fillText('SONGS',320,530);g.font='700 44px Fredoka, Baloo2';g.fillStyle='#BBF7D0';g.fillText('for Kids',320,600);g.restore();
  ['A','B','C','1','2','3'].forEach((c,i)=>{const x=150+(i%3)*170,y=720+Math.floor(i/3)*150,b=Math.abs(Math.sin(t*Math.PI/1.5+i))*12;rr(x-55,y-55-b,110,110,22,['#EF4444','#F59E0B','#22C55E','#3B82F6','#A855F7','#EC4899'][i]);txt(c,x,y-b+4,72,'#fff',null)});
  rr(120,1000,400,20,6,'#E5E7EB')}
function lspanelR(t,k){g.save();rr(1300,40,590,1000,30,'rgba(255,255,255,.7)');g.restore();g.fillStyle='#000';txt('🎵 Now playing',1595,105,42,'#1E3A8A',null);
  LSS.forEach(([n,e,sub],i)=>{const y=210+i*128,on=i===k,x0=1320;g.save();if(on){rr(x0,y-55,550,112,26,'#3B82F6');g.lineWidth=5;g.strokeStyle='#1E3A8A';g.stroke()}else rr(x0,y-55,550,112,26,'#FFFFFF');
    g.fillStyle='#000';txt(e,x0+55,y+2,54,null,null);g.font='700 '+(n.length>18?28:34)+'px Fredoka, Baloo2';g.textAlign='left';g.textBaseline='middle';g.fillStyle=on?'#fff':'#1E3A8A';g.fillText((i+1)+'. '+n,x0+105,y-14);
    g.font='600 26px Fredoka, Baloo2';g.fillStyle=on?'#DBEAFE':'#64748B';g.fillText(sub,x0+130,y+24);g.restore();if(on){const b=Math.abs(Math.sin(t*3));txt('▶',x0+525-b*6,y+2,30,'#FDE047',null)}});
  g.save();g.translate(1595,1000);rr(-230,-36,460,72,36,'#E11D48');txt('▶  SUBSCRIBE',0,2,36,'#fff',null);g.restore()}
function lsframe(){g.save();g.shadowColor='rgba(0,0,0,.3)';g.shadowBlur=40;rr(648,-10,624,1100,24,'#0F172A');g.restore();g.lineWidth=10;g.strokeStyle='#3B82F6';g.beginPath();g.roundRect(650,-6,620,1092,22);g.stroke()}
function drawLS(t){g.setTransform(1,0,0,1,0,0);lsbg(t);const m=window.LMODE;
  if(m==='outro'){popcornLogo(W/2,220,.42,0);title3d('GREAT LEARNING!',W/2,480,140,'#93C5FD','#2563EB',26,'#1E3A8A');txt('A Popcorn Productions video',W/2,640,52,'#92400E',null);
    const sp=backOut(clamp((t-.6)/.8));g.save();g.translate(W/2,800);g.scale(sp,sp);rr(-300,-70,600,140,70,'#E11D48');g.lineWidth=7;g.strokeStyle='#fff';g.stroke();txt('▶  SUBSCRIBE',0,2,66,'#fff',null);g.restore();return}
  lspanelL(t);lspanelR(t,m);lsframe()}
window.draw=drawLS;
