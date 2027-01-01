// ---- Ninni Aa Gayi / Hindi Lullaby (1 hour). Song scenes: all motion periodic in HND/20 so the 260.4 s song loops seamlessly.
// Music-box scenes: 12 s loops (ph from bs_extra.js).
const HND=260.4;let HNP=HND/20;const hph=(t,k=1)=>TAU*t*k/HNP;
const HNC0=[[0.6,3.2,'निन्नी आ गई'],[3.2,6.5,'आँखें बंद करो'],[9,12,'निन्नी आ गई'],[12,15,'आँखें बंद करो'],[15,18.3,'चंदा मामा आए'],[18.3,22.2,'सपने सुंदर'],
 [22.5,27,'बेबी सो भी जाओ'],[27,30,'तारे नीचे आए'],[30.5,33.2,'चम चम चम ✨'],[33.2,36.4,'Teddy बोले come come come'],[36.4,39.4,'Soft pillow पे head रखो'],[39.4,42.4,'मम्मा की गोदी में सो'],
 [42.4,45.3,'टिक टिक टिक टिक'],[45.3,51,'चिड़िया रानी भी सोई'],[51,56.5,'बेबी भी अब सो जाए'],
 [57,60,'Twinkle twinkle ✨'],[60,63,'निन्नी आ गई'],[63,66.5,'आँखें बंद करो'],[66.5,69.5,'चंदा मामा आए'],[69.5,74.5,'सपने सुंदर'],
 [75,79,'Cloud पे bunny dance करे'],[79,84,'Tiny tiny stars ✨'],[84,89.5,'प्यारा सा dreamland'],
 [90,93,'Twinkle twinkle little star'],[93,96,'Little stars say good night'],[96,99,'ला ला ला 🎵'],[99,102,'बेबी मेरा superstar ⭐'],[102,105,'सो जा, सो जा'],[105,108,'कल करेंगे fun हज़ार'],
 [108,111,'निन्नी आ गई'],[111,114,'बेबी sleepy हो'],[114,120,'मम्मा पापा पास हैं'],[123,126,'Good night baby'],[126,128.4,'Sweet dreams 💤']];
const HNOFF=128.6,HNCAPS=HNC0.concat(HNC0.map(([a,b,s])=>[a+HNOFF,b+HNOFF,s]).filter(c=>c[1]<HND-.5));
function hnCaption(t){const c=HNCAPS.find(([a,b])=>t>=a&&t<b);if(!c)return;const [a,b,s]=c;const al=Math.min(clamp((t-a)/.35),clamp((b-t)/.35));
  g.save();g.globalAlpha=al;g.font='700 64px Baloo2, Fredoka';const w=g.measureText(s).width+120;g.translate(W/2,960);rr(-w/2,-58,w,116,58,'rgba(76,5,25,.72)');g.lineWidth=4;g.strokeStyle='#FBBF24';g.stroke();
  txt(s,0,4,64,'#FFF7ED',null,'center',700);g.restore()}
function hnCorner(){g.save();g.globalAlpha=.9;popcornLogo(100,100,.2,0);txt('हिंदी लोरी · 1 Hour 🌙',1650,64,34,'#FFF7ED',null);g.restore()}
// mehndi-style arch label for the music-box sections
function hnLabel(s){g.save();g.font='700 40px Baloo2, Fredoka';const w=g.measureText(s).width+120;g.translate(W/2,1006);
  g.fillStyle='rgba(124,45,18,.9)';g.beginPath();g.moveTo(-w/2,36);g.lineTo(-w/2,-14);g.quadraticCurveTo(-w/2,-38,-w/2+30,-38);g.lineTo(-30,-38);g.quadraticCurveTo(0,-62,30,-38);g.lineTo(w/2-30,-38);g.quadraticCurveTo(w/2,-38,w/2,-14);g.lineTo(w/2,36);g.closePath();g.fill();
  g.strokeStyle='#FCD34D';g.lineWidth=3;g.stroke();for(let x=-w/2+24;x<w/2-10;x+=26)ell(x,30,3,3,'#FCD34D');txt(s,0,0,40,'#FFF7ED',null);g.restore()}
// Chanda Mama — sleepy smiling moon
function chandaMama(x,y,r,sw=0){glow(x,y,r*2.6,'rgba(255,240,190,.3)');ell(x,y,r,r,'#FFF3C4');ell(x+r*.35,y-r*.3,r*.14,r*.12,'rgba(234,210,150,.6)');ell(x-r*.4,y+r*.35,r*.1,r*.09,'rgba(234,210,150,.6)');
  g.strokeStyle='#8A6D3B';g.lineWidth=r*.06;g.lineCap='round';[-1,1].forEach(d=>{g.beginPath();g.arc(x+d*r*.32,y-r*.05,r*.14,.25,Math.PI-.25);g.stroke()});g.beginPath();g.arc(x,y+r*.22,r*.22,.35,Math.PI-.35);g.stroke();
  ell(x-r*.55,y+r*.18,r*.13,r*.08,'rgba(251,146,160,.5)');ell(x+r*.55,y+r*.18,r*.13,r*.08,'rgba(251,146,160,.5)');}
function diya(x,y,s,fl){g.save();g.translate(x,y);g.scale(s,s);glow(0,-26,70*(.85+.15*fl),'rgba(253,186,116,.55)');g.fillStyle='#B45309';g.beginPath();g.moveTo(-34,-6);g.quadraticCurveTo(0,30,34,-6);g.closePath();g.fill();rr(-34,-10,68,8,4,'#D97706');
  g.fillStyle='#FDE047';g.beginPath();g.moveTo(0,-14);g.quadraticCurveTo(10+2*fl,-30,0,-48-6*fl);g.quadraticCurveTo(-10,-30,0,-14);g.fill();ell(0,-22,4,7,'#FFF');g.restore()}
function rangoli(x,y,r,t,k){g.save();g.translate(x,y);g.scale(1,.38);const C=['#F472B6','#FBBF24','#34D399','#60A5FA','#F87171'];for(let i=0;i<5;i++){const rr_=r*(1-i*.18);for(let p=0;p<8;p++){const a=p*TAU/8+i*.2;ell(Math.cos(a)*rr_*.6,Math.sin(a)*rr_*.6,rr_*.28,rr_*.12,C[(i+k)%5],a)}}ell(0,0,r*.16,r*.16,'#FFF');g.restore()}
function hnBaby(x,y,s,t){g.save();g.translate(x,y);g.scale(s,s*(1+Math.sin(hph(t,3))*.02));ell(0,0,70,62,'#F2C9A0');rr(-74,-52,148,40,20,'#F472B6');ell(0,-58,40,22,'#F472B6');ell(0,-82,14,14,'#FDE047');
  g.strokeStyle='#5B3A29';g.lineWidth=5;g.lineCap='round';[-24,24].forEach(ex=>{g.beginPath();g.arc(ex,0,11,.3,Math.PI-.3);g.stroke()});ell(-40,22,11,7,'rgba(244,114,182,.5)');ell(40,22,11,7,'rgba(244,114,182,.5)');ell(0,30,7,5,'#C2410C');ell(-12,-18,4,4,'#1F2937');g.restore()}
// SONG A: baby asleep in a cloth jhoola in a moonlit courtyard, diyas + rangoli
function hnJhoola(t){const sk=g.createLinearGradient(0,0,0,H);sk.addColorStop(0,'#160B3A');sk.addColorStop(.6,'#3B1C6B');sk.addColorStop(1,'#5B2A6E');g.fillStyle=sk;g.fillRect(0,0,W,H);
  for(let i=0;i<110;i++){const a=.25+.6*Math.abs(Math.sin(hph(t,2)+i*1.7));ell(rnd(i+200)*W,rnd(i+250)*520,1.3+rnd(i)*1.7,1.3+rnd(i)*1.7,`rgba(255,255,255,${a})`)}
  chandaMama(1560,230,110);
  // courtyard wall with arches
  g.fillStyle='#7C2D12';g.fillRect(0,560,W,260);for(let k=0;k<6;k++){const x=120+k*340;g.fillStyle='#4C1D0B';g.beginPath();g.moveTo(x-90,820);g.lineTo(x-90,660);g.quadraticCurveTo(x,560,x+90,660);g.lineTo(x+90,820);g.fill()}
  rr(0,548,W,22,0,'#9A3412');for(let k=0;k<40;k++)ell(24+k*48,548,14,10,'#C2410C');
  // marigold torans
  for(let k=0;k<3;k++){g.strokeStyle='#15803D';g.lineWidth=4;const x0=k*700-40;g.beginPath();g.moveTo(x0,572);g.quadraticCurveTo(x0+350,660,x0+700,572);g.stroke();for(let j=1;j<14;j++){const u=j/14,x=x0+u*700,y=572+Math.sin(u*Math.PI)*44;ell(x,y,11,11,j%2?'#F59E0B':'#F97316')}}
  g.fillStyle='#C2410C';g.fillRect(0,820,W,260);const fl=g.createLinearGradient(0,820,0,H);fl.addColorStop(0,'rgba(0,0,0,.25)');fl.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=fl;g.fillRect(0,820,W,260);
  rangoli(960,900,300,t,0);
  [[300,900],[520,960],[1400,960],[1620,900],[180,1010],[1740,1010]].forEach(([x,y],i)=>diya(x,y,1,Math.sin(hph(t,8)+i*2)*.5+.5));
  // jhoola: two ropes from a beam, cloth sling, sways
  rr(560,120,800,30,12,'#78350F');const sw=Math.sin(hph(t,1))*.05;g.save();g.translate(960,140);g.rotate(sw);
  g.strokeStyle='#D6B37A';g.lineWidth=7;g.beginPath();g.moveTo(-260,0);g.lineTo(-200,520);g.moveTo(260,0);g.lineTo(200,520);g.stroke();
  g.fillStyle='#BE185D';g.beginPath();g.moveTo(-220,500);g.quadraticCurveTo(0,700,220,500);g.lineTo(200,560);g.quadraticCurveTo(0,760,-200,560);g.fill();
  for(let k=0;k<9;k++)ell(-170+k*42,560+Math.sin(k/8*Math.PI)*120,7,7,'#FDE047');hnBaby(0,560,1,t);
  g.strokeStyle='#FBBF24';g.lineWidth=5;g.beginPath();g.moveTo(-220,500);g.quadraticCurveTo(0,640,220,500);g.stroke();g.restore();zz(1120,560,t,1)}
// SONG B: baby asleep on a giant lotus leaf, floating diyas, Chanda Mama reflected
function hnLotus(t){const sk=g.createLinearGradient(0,0,0,620);sk.addColorStop(0,'#081A3A');sk.addColorStop(1,'#1E3A8A');g.fillStyle=sk;g.fillRect(0,0,W,620);
  for(let i=0;i<120;i++){const a=.25+.6*Math.abs(Math.sin(hph(t,2)+i*1.3));ell(rnd(i+300)*W,rnd(i+330)*560,1.4+rnd(i)*1.6,1.4+rnd(i)*1.6,`rgba(255,255,255,${a})`)}
  chandaMama(420,220,100);
  g.fillStyle='#0F2B4F';g.beginPath();g.moveTo(0,620);[[160,560],[300,590],[520,540],[760,600],[1120,560],[1380,590],[1600,540],[1920,580]].forEach(([a,b])=>g.lineTo(a,b));g.lineTo(W,620);g.fill();
  // temple silhouette
  g.fillStyle='#0B1F3A';rr(1480,470,240,150,0,'#0B1F3A');g.beginPath();g.moveTo(1520,470);g.quadraticCurveTo(1600,320,1680,470);g.fill();rr(1596,300,8,40,2,'#0B1F3A');ell(1600,296,10,10,'#FBBF24');
  const wt=g.createLinearGradient(0,620,0,H);wt.addColorStop(0,'#123A6B');wt.addColorStop(1,'#071A33');g.fillStyle=wt;g.fillRect(0,620,W,460);
  g.save();g.translate(420,700);g.scale(1,.3);glow(0,0,240,'rgba(255,243,196,.35)');g.restore();
  for(let r=0;r<6;r++)for(let i=0;i<10;i++){const x=(i*220+r*110+((t%HNP)/HNP)*220)%(W+220)-110;g.strokeStyle=`rgba(147,197,253,${.2-r*.025})`;g.lineWidth=2.5;g.beginPath();g.moveTo(x-40,660+r*60);g.quadraticCurveTo(x,652+r*60,x+40,660+r*60);g.stroke()}
  // lily pads + lotuses
  [[240,900,90],[1640,820,80],[1500,1000,100],[420,1020,70]].forEach(([x,y,r],i)=>{ell(x,y,r,r*.35,'#166534');lotus(x+10,y-14,.6+i*.05)});
  for(let i=0;i<6;i++){const p=((t%HNP)/HNP+i/6)%1,x=-100+p*(W+200),y=(i%2?700:1030)+Math.sin(hph(t,2)+i)*6;diya(x,y,i%2?.55:.8,Math.sin(hph(t,8)+i*2)*.5+.5)}
  // big leaf with baby
  const by=Math.sin(hph(t,1))*6;g.save();g.translate(0,by);ell(960,860,330,100,'#15803D');ell(960,850,310,88,'#22C55E');g.strokeStyle='#15803D';g.lineWidth=4;for(let k=0;k<8;k++){const a=Math.PI+k*Math.PI/7;g.beginPath();g.moveTo(960,850);g.lineTo(960+Math.cos(a)*300,850+Math.sin(a)*80);g.stroke()}
  rr(800,800,320,50,25,'#FDE68A');hnBaby(860,790,.9,t);lotus(1180,830,.9);g.restore();zz(990,640,t,1);
  // fireflies
  for(let i=0;i<20;i++){const a=hph(t)+i*TAU/20,x=960+Math.cos(a*(i%2?1:-1))*(500+i*20),y=500+Math.sin(a*2)*80+i*6,f=.4+.6*Math.abs(Math.sin(hph(t,4)+i));g.globalAlpha=f;glow(x,y,26,'rgba(253,224,71,.6)');ell(x,y,4,4,'#FEF9C3');g.globalAlpha=1}}
function lotus(x,y,s){g.save();g.translate(x,y);g.scale(s,s);[[-1.1,'#F9A8D4'],[1.1,'#F9A8D4'],[-.55,'#F472B6'],[.55,'#F472B6'],[0,'#EC4899']].forEach(([a,c])=>{g.save();g.rotate(a*.7);g.fillStyle=c;g.beginPath();g.moveTo(0,0);g.quadraticCurveTo(-28,-40,0,-80);g.quadraticCurveTo(28,-40,0,0);g.fill();g.restore()});ell(0,-6,14,8,'#FDE047');g.restore()}
// MB A: Chanda Mama over a palace jharokha, peacock asleep on the ledge
function peacock(x,y,s,t){g.save();g.translate(x,y);g.scale(s,s);const fan=.92+.04*Math.sin(ph(t,6));
  for(let k=-6;k<=6;k++){const a=k*.13*fan;g.save();g.rotate(a);g.fillStyle='#065F46';g.beginPath();g.moveTo(60,-10);g.quadraticCurveTo(140,-40,330,-20);g.quadraticCurveTo(140,10,60,10);g.fill();ell(300,-14,26,18,'#0D9488');ell(300,-14,15,11,'#1D4ED8');ell(304,-14,6,5,'#FDE047');g.restore()}
  ell(0,0,80,52,'#1D4ED8');ell(-60,-60,30,40,'#1E40AF',.3);ell(-82,-104,30,28,'#1D4ED8');for(let k=0;k<3;k++){g.strokeStyle='#1E3A8A';g.lineWidth=3;g.beginPath();g.moveTo(-82,-130);g.lineTo(-92+k*10,-160);g.stroke();ell(-92+k*10,-162,5,5,'#0D9488')}
  closedEye(-90,-108,7,'#FFF');g.fillStyle='#9CA3AF';g.beginPath();g.moveTo(-110,-102);g.lineTo(-128,-96);g.lineTo(-110,-92);g.fill();g.restore()}
function hnPalace(t){const sk=g.createLinearGradient(0,0,0,H);sk.addColorStop(0,'#1E0B3A');sk.addColorStop(1,'#4C1D63');g.fillStyle=sk;g.fillRect(0,0,W,H);stars(t,100,401,700);
  chandaMama(1380,330,170);for(let i=0;i<3;i++){const x=((i*800+(t/LP)*160)%(W+600))-300;softCloud(x,170+i*140,.8,'#5B3A86')}
  // palace wall + jharokha
  g.fillStyle='#E0B47C';g.fillRect(0,0,600,H);g.fillStyle='#C99A62';for(let y=0;y<H;y+=60)g.fillRect(0,y,600,4);
  g.fillStyle='#3B1155';g.beginPath();g.moveTo(140,820);g.lineTo(140,380);g.quadraticCurveTo(320,180,500,380);g.lineTo(500,820);g.fill();g.strokeStyle='#FDE68A';g.lineWidth=10;g.stroke();
  const wl=.8+.2*Math.sin(ph(t,4));glow(320,560,260*wl,'rgba(253,186,116,.35)');
  // hanging lanterns
  [[230,330],[410,330]].forEach(([x,y],i)=>{const sw=Math.sin(ph(t,6)+i)*.06;g.save();g.translate(x,y-100);g.rotate(sw);g.strokeStyle='#FDE68A';g.lineWidth=3;g.beginPath();g.moveTo(0,0);g.lineTo(0,100);g.stroke();glow(0,140,80,'rgba(253,186,116,.5)');rr(-24,100,48,70,14,'#F59E0B');rr(-28,96,56,10,4,'#B45309');rr(-28,166,56,10,4,'#B45309');g.restore()});
  rr(100,820,600,60,10,'#B45309');rr(80,870,640,30,8,'#92400E');for(let k=0;k<12;k++)rr(110+k*50,900,20,70,6,'#B45309');
  peacock(470,780,1,t);zz(330,640,t,.9);
  // distant domes
  g.fillStyle='#2E1050';[[900,200],[1150,160],[1500,220],[1780,180]].forEach(([x,w])=>{rr(x-w/2,880,w,200,0,'#2E1050');g.beginPath();g.ellipse(x,880,w*.42,w*.5,0,Math.PI,0);g.fill();rr(x-3,820-w*.5+20,6,40,2,'#2E1050')});
  for(let i=0;i<14;i++){const x=780+i*82,on=rnd(i+410)>.4;if(on){g.globalAlpha=.6+.4*Math.sin(ph(t,6)+i);ell(x,960+rnd(i+411)*60,7,10,'#FCD34D');g.globalAlpha=1}}}
// MB B: baby elephant asleep under a banyan tree, fireflies
function babyElephant(x,y,s,t){g.save();g.translate(x,y);g.scale(s,s*(1+Math.sin(ph(t,4))*.02));const C='#9CA3AF',D='#6B7280';
  ell(60,0,170,90,C);ell(-110,-30,90,80,C);ell(-60,-50,60,72,D,.2);ell(-60,-50,44,56,'#F9A8D4',.2);
  g.strokeStyle=C;g.lineWidth=34;g.lineCap='round';g.beginPath();g.moveTo(-170,0);g.quadraticCurveTo(-210,70,-150,90);g.stroke();
  closedEye(-140,-48,10,'#1F2937');ell(-110,-10,12,7,'rgba(244,114,182,.5)');ell(-20,70,46,22,D);ell(150,70,46,22,D);
  rr(-70,-110,120,40,10,'#DC2626');for(let k=0;k<4;k++)ell(-56+k*30,-70,7,7,'#FDE047');g.restore()}
function hnBanyan(t){const sk=g.createLinearGradient(0,0,0,H);sk.addColorStop(0,'#052E2B');sk.addColorStop(.6,'#0F4C45');sk.addColorStop(1,'#1F5F3F');g.fillStyle=sk;g.fillRect(0,0,W,H);stars(t,90,501,500);
  chandaMama(1650,180,80);
  g.fillStyle='#14532D';g.beginPath();g.moveTo(0,760);for(let x=0;x<=W;x+=40)g.lineTo(x,740+Math.sin(x/230)*24);g.lineTo(W,H);g.lineTo(0,H);g.fill();
  // banyan: trunk + canopy + hanging roots
  rr(280,300,160,500,40,'#5B3A1F');for(let i=0;i<12;i++){const x=rnd(i+520)*1300+120,len=280+rnd(i+521)*300,sw=Math.sin(ph(t,6)+i)*8;g.strokeStyle='#6B4423';g.lineWidth=5;g.beginPath();g.moveTo(x,250);g.quadraticCurveTo(x+sw,250+len/2,x+sw*1.4,250+len);g.stroke()}
  [[200,200,240],[520,150,260],[860,190,250],[1180,170,230],[1400,240,180],[60,280,160]].forEach(([x,y,r],i)=>{ell(x,y,r,r*.55,i%2?'#166534':'#15803D')});
  // little hut with lamp
  rr(1350,560,300,200,6,'#D6A35C');g.fillStyle='#92400E';g.beginPath();g.moveTo(1320,570);g.lineTo(1500,440);g.lineTo(1680,570);g.fill();const wl=.8+.2*Math.sin(ph(t,4));glow(1420,650,120*wl,'rgba(253,186,116,.5)');rr(1390,620,70,60,6,'#FCD34D');rr(1530,640,70,120,30,'#78350F');
  babyElephant(820,800,1.05,t);zz(660,640,t,1);diya(1180,880,1,Math.sin(ph(t,1))*.5+.5);
  for(let i=0;i<28;i++){const a=ph(t)*(i%2?1:-1)+i*TAU/28,x=900+Math.cos(a)*(400+i*18),y=540+Math.sin(a*2)*110+i*4,f=.3+.7*Math.abs(Math.sin(ph(t,3)+i));g.globalAlpha=f;glow(x,y,24,'rgba(190,242,100,.6)');ell(x,y,4,4,'#ECFCCB');g.globalAlpha=1}}
// MB C: two parrots asleep in a mango-tree hollow, stars & shooting star
function parrot(x,y,s,c,t,d){g.save();g.translate(x,y);g.scale(s*d,s*(1+Math.sin(ph(t,4)+d)*.02));ell(0,0,46,60,c);ell(10,10,30,44,'#86EFAC');ell(-6,-56,36,34,c);closedEye(-14,-62,7,'#1F2937');
  g.fillStyle='#DC2626';g.beginPath();g.moveTo(-34,-58);g.quadraticCurveTo(-60,-50,-44,-30);g.lineTo(-30,-44);g.fill();g.fillStyle='#15803D';g.beginPath();g.moveTo(20,40);g.lineTo(50,130);g.lineTo(0,50);g.fill();g.restore()}
function hnMango(t){const sk=g.createLinearGradient(0,0,0,H);sk.addColorStop(0,'#0C0A3E');sk.addColorStop(1,'#312E81');g.fillStyle=sk;g.fillRect(0,0,W,H);stars(t,160,601,H);
  chandaMama(300,220,90);
  const p=(t%LP)/LP;if(p<.35){const q=p/.35;g.globalAlpha=Math.sin(Math.PI*q);g.strokeStyle='#FEF9C3';g.lineWidth=4;g.beginPath();g.moveTo(1300+q*400,80+q*150);g.lineTo(1220+q*400,40+q*150);g.stroke();ell(1300+q*400,80+q*150,5,5,'#FFF');g.globalAlpha=1}
  rr(1080,380,260,700,60,'#6B3F1E');g.strokeStyle='#6B3F1E';g.lineWidth=60;g.lineCap='round';g.beginPath();g.moveTo(1200,520);g.quadraticCurveTo(900,420,700,460);g.stroke();
  [[1200,260,330],[860,330,220],[1500,330,220],[640,420,150]].forEach(([x,y,r],i)=>ell(x,y,r,r*.6,i%2?'#14532D':'#166534'));
  for(let i=0;i<10;i++){const x=700+rnd(i+610)*900,y=260+rnd(i+611)*240,sw=Math.sin(ph(t,6)+i)*3;g.strokeStyle='#14532D';g.lineWidth=3;g.beginPath();g.moveTo(x,y-20);g.lineTo(x+sw,y);g.stroke();ell(x+sw,y+22,16,22,'#FBBF24',.2)}
  ell(1210,700,110,130,'#3B2412');ell(1210,700,90,110,'#24160B');parrot(1170,720,.9,'#22C55E',t,1);parrot(1255,725,.85,'#4ADE80',t,-1);zz(1340,560,t,.9);
  g.fillStyle='#1E1B4B';g.beginPath();g.moveTo(0,H);g.lineTo(0,960);for(let x=0;x<=W;x+=40)g.lineTo(x,950+Math.sin(x/170)*20);g.lineTo(W,H);g.fill();
  for(let i=0;i<8;i++){const x=80+i*120;rr(x-3,900,6,80,2,'#1E1B4B');ell(x,895,18,12,'#1E1B4B')}}
// MB D: river ghats at night, bunny asleep in a little boat, paper boats with diyas
function hnRiver(t){const sk=g.createLinearGradient(0,0,0,600);sk.addColorStop(0,'#0F0A2E');sk.addColorStop(1,'#3B2A6B');g.fillStyle=sk;g.fillRect(0,0,W,600);stars(t,120,701,520);chandaMama(1500,190,90);
  // ghats + temples on the far bank
  g.fillStyle='#24184A';for(let k=0;k<6;k++)rr(0,470+k*22,1100-k*60,22,0,k%2?'#2A1C55':'#241848');
  [[180,150],[420,110],[700,170],[950,120]].forEach(([x,w],i)=>{g.fillStyle='#1B1238';rr(x-w/2,330,w,140,0,'#1B1238');g.beginPath();g.moveTo(x-w/2,330);g.quadraticCurveTo(x,330-w*1.3,x+w/2,330);g.fill();rr(x-3,330-w*1.3-30,6,40,2,'#1B1238');
    if(i%2==0){g.globalAlpha=.7+.3*Math.sin(ph(t,4)+i);glow(x,420,60,'rgba(253,186,116,.5)');rr(x-14,400,28,40,10,'#FCD34D');g.globalAlpha=1}});
  const wt=g.createLinearGradient(0,600,0,H);wt.addColorStop(0,'#2A2160');wt.addColorStop(1,'#0B0A2A');g.fillStyle=wt;g.fillRect(0,600,W,480);
  g.save();g.translate(1500,680);g.scale(1,.3);glow(0,0,260,'rgba(255,243,196,.35)');g.restore();
  for(let r=0;r<7;r++)for(let i=0;i<10;i++){const x=(i*220+r*110+(t/LP)*220)%(W+220)-110;g.strokeStyle=`rgba(196,181,253,${.2-r*.025})`;g.lineWidth=2.5;g.beginPath();g.moveTo(x-40,640+r*60);g.quadraticCurveTo(x,632+r*60,x+40,640+r*60);g.stroke()}
  for(let i=0;i<7;i++){const p=((t/LP)+i/7)%1,x=-120+p*(W+240),y=(i%2?690:1000)+Math.sin(ph(t,3)+i)*5;g.save();g.translate(x,y);const sc=i%2?.6:.9;g.scale(sc,sc);g.fillStyle='#F8FAFC';g.beginPath();g.moveTo(-50,0);g.lineTo(50,0);g.lineTo(30,22);g.lineTo(-30,22);g.fill();g.fillStyle='#E2E8F0';g.beginPath();g.moveTo(-20,0);g.lineTo(0,-34);g.lineTo(20,0);g.fill();diya(0,-30,.5,Math.sin(ph(t,1)+i)*.5+.5);g.restore()}
  // little wooden boat with sleeping bunny
  const by=Math.sin(ph(t,6))*6,rk=Math.sin(ph(t,6))*.03;g.save();g.translate(900,850+by);g.rotate(rk);g.fillStyle='#92400E';g.beginPath();g.moveTo(-280,-30);g.quadraticCurveTo(0,90,280,-30);g.lineTo(240,-40);g.lineTo(-240,-40);g.fill();rr(-250,-50,500,18,9,'#B45309');
  rr(-120,-90,240,50,25,'#FBCFE8');sleepBunny(0,-90,.8);rr(150,-200,8,160,3,'#78350F');glow(154,-210,90,'rgba(253,186,116,.5)');rr(136,-236,36,46,10,'#F59E0B');g.restore();zz(1010,640,t,1)}
// MB E: rooftop (chhat) under the stars, baby & cloth doll asleep on a charpai, kite on the railing
function hnRooftop(t){const sk=g.createLinearGradient(0,0,0,H);sk.addColorStop(0,'#0A1033');sk.addColorStop(1,'#2D2A6E');g.fillStyle=sk;g.fillRect(0,0,W,H);stars(t,170,801,700);chandaMama(330,200,85);
  // neighbouring rooftops
  [[1100,520,260],[1380,470,220],[1640,540,300]].forEach(([x,y,w],i)=>{rr(x,y,w,400,0,i%2?'#1E1B4B':'#232058');for(let r=0;r<2;r++)for(let c=0;c<2;c++){if(rnd(i*5+r*2+c+90)<.4)continue;g.globalAlpha=.7+.3*Math.sin(ph(t,6)+i+r);rr(x+40+c*(w-110),y+50+r*90,34,44,6,'#FCD34D');g.globalAlpha=1}});
  // string lights
  g.strokeStyle='#4B5563';g.lineWidth=3;g.beginPath();g.moveTo(0,420);g.quadraticCurveTo(500,520,1000,420);g.stroke();lights(Array.from({length:16},(_,k)=>{const u=(k+.5)/16;return [u*1000,420+Math.sin(u*Math.PI)*76]}),t,8);
  // roof floor + parapet
  g.fillStyle='#B08968';g.fillRect(0,720,W,360);g.fillStyle='#9C7A5B';for(let x=0;x<W;x+=120)g.fillRect(x,720,4,360);rr(0,660,1000,70,0,'#C9A27E');for(let k=0;k<10;k++)rr(20+k*100,600,60,60,6,'#C9A27E');
  // kite tied to the railing
  const ks=Math.sin(ph(t,6))*.08;g.strokeStyle='rgba(255,255,255,.6)';g.lineWidth=2;g.beginPath();g.moveTo(940,620);g.quadraticCurveTo(1000,400,820,230);g.stroke();g.save();g.translate(820,230);g.rotate(ks);g.fillStyle='#F43F5E';g.beginPath();g.moveTo(0,-60);g.lineTo(45,0);g.lineTo(0,60);g.lineTo(-45,0);g.fill();g.fillStyle='#FDE047';g.beginPath();g.moveTo(0,-60);g.lineTo(45,0);g.lineTo(0,0);g.fill();g.strokeStyle='#F43F5E';g.lineWidth=3;g.beginPath();g.moveTo(0,60);g.quadraticCurveTo(20,90,-5,120);g.stroke();g.restore();
  // matka
  ell(1700,880,70,64,'#C2410C');rr(1660,800,80,30,10,'#9A3412');ell(1680,860,20,10,'rgba(255,255,255,.2)');
  // charpai with baby + doll
  g.save();g.translate(1000,880);rr(-330,0,660,40,8,'#92400E');[-310,290].forEach(x=>rr(x,30,26,120,6,'#78350F'));g.strokeStyle='#FDE68A';g.lineWidth=3;for(let k=-300;k<300;k+=24){g.beginPath();g.moveTo(k,2);g.lineTo(k+24,38);g.stroke()}
  rr(-300,-40,600,50,20,'#A78BFA');rr(-60,-50,340,60,26,'#F9A8D4');for(let k=0;k<6;k++)ell(-30+k*55,-20,9,9,'#FDE047');hnBaby(-150,-70,.85,t);
  // rag doll
  g.save();g.translate(-20,-70);ell(0,0,28,26,'#FCD9A8');g.fillStyle='#1F2937';ell(-26,10,8,24,'#1F2937');ell(26,10,8,24,'#1F2937');ell(0,-16,30,14,'#1F2937');closedEye(-10,2,5,'#1F2937');closedEye(10,2,5,'#1F2937');ell(0,16,5,3,'#E11D48');rr(-24,24,48,50,14,'#F97316');g.restore();
  g.restore();zz(860,700,t,1)}
const HNMB={hnmb0:['♪ चंदा मामा लोरी · Chanda Mama Lori',hnPalace],hnmb1:['♪ नन्हा हाथी लोरी · Little Elephant Lori',hnBanyan],hnmb2:['♪ तारों की लोरी · Lori of the Stars',hnMango],hnmb3:['♪ नदिया की लोरी · River Lori',hnRiver],hnmb4:['♪ गुड़िया की लोरी · Little Doll Lori',hnRooftop]};
// v2 (all-original loris, no title card, calm from the first frame): hv0..hv5, 12 s loops
const HV={hv0:['♪ झूला लोरी · Jhoola Lori',t=>hnJhoola(t)],hv1:['♪ चंदा मामा लोरी · Chanda Mama Lori',t=>hnPalace(t)],hv2:['♪ नदिया की लोरी · River Lori',t=>hnRiver(t)],
  hv3:['♪ नन्हा हाथी लोरी · Little Elephant Lori',t=>hnBanyan(t)],hv4:['♪ गुड़िया की लोरी · Little Doll Lori',t=>hnRooftop(t)],hv5:['♪ तारों की लोरी · Lori of the Stars',t=>hnMango(t)]};
window.draw=function(t){g.setTransform(1,0,0,1,0,0);const m=window.LMODE;
  if(HV[m]){HNP=12;HV[m][1](t);hnCorner();hnLabel(HV[m][0]);return}
  if(m==='hvoutro'){HNP=12;hnLotus(t);g.fillStyle='rgba(10,10,40,.5)';g.fillRect(0,0,W,H);popcornLogo(W/2,220,.4,0);title3d('शुभ रात्रि',W/2,480,150,'#FDE68A','#F59E0B',26,'#7C2D12');txt('Sweet dreams · A Popcorn Productions video',W/2,660,50,'#FFF7ED',null);return}
  if(m==='hvthumbA'||m==='hvthumbB'){HNP=12;hvThumb(m);return}
  if(m==='hn0'){hnJhoola(t);hnCorner();hnCaption(t)}
  else if(m==='hn1'){hnLotus(t);hnCorner();hnCaption(t)}
  else if(HNMB[m]){HNMB[m][1](t);hnCorner();hnLabel(HNMB[m][0])}
  else if(m==='hnintro'||m==='hnoutro'){(m==='hnintro'?hnJhoola:hnMango)(m==='hnintro'?3+t:t);g.fillStyle='rgba(30,10,40,.55)';g.fillRect(0,0,W,H);const p=m==='hnintro'?backOut(clamp(t/1.0)):1;g.save();g.translate(W/2,H/2);g.scale(p,p);g.translate(-W/2,-H/2);popcornLogo(W/2,170,.4,0);
    if(m==='hnintro'){title3d('हिंदी लोरी',W/2,420,180,'#FDE68A','#F59E0B',26,'#7C2D12');title3d('1 HOUR LORI',W/2,610,120,'#FBCFE8','#DB2777',22,'#500724');txt('Hindi lullabies for babies to sleep 🌙💤',W/2,770,54,'#fff',null)}
    else{title3d('शुभ रात्रि!',W/2,400,150,'#FDE68A','#F59E0B',26,'#7C2D12');title3d('GOOD NIGHT',W/2,560,110,'#FBCFE8','#DB2777',22,'#500724');const sp=backOut(clamp((t-.6)/.8));g.save();g.translate(W/2,750);g.scale(sp,sp);rr(-300,-70,600,140,70,'#E11D48');g.lineWidth=7;g.strokeStyle='#fff';g.stroke();txt('▶  SUBSCRIBE',0,2,66,'#fff',null);g.restore();txt('A Popcorn Productions video',W/2,910,48,'#FDE68A',null)}
    g.restore()}
  else if(m==='hnthumbA'||m==='hnthumbB')hnThumb(m)};
function hnThumb(m){if(m==='hnthumbA'){g.save();g.translate(W/2,H/2);g.scale(1.15,1.15);g.translate(-W/2+120,-H/2+60);hnJhoola(1.5);g.restore();const sh=g.createLinearGradient(0,0,0,500);sh.addColorStop(0,'rgba(20,5,30,.85)');sh.addColorStop(1,'rgba(20,5,30,0)');g.fillStyle=sh;g.fillRect(0,0,W,500);
    popcornLogo(150,130,.28,0);title3d('हिंदी लोरी',W/2+40,170,180,'#FDE68A','#F59E0B',26,'#7C2D12');g.save();g.translate(1640,900);g.rotate(-.08);rr(-220,-70,440,140,70,'#DB2777');g.lineWidth=6;g.strokeStyle='#fff';g.stroke();txt('1 HOUR 💤',0,4,80,'#fff',null);g.restore();
    g.save();g.translate(300,900);g.rotate(.06);rr(-240,-56,480,112,56,'#FDE047');txt('Baby Sleep 🌙',0,4,64,'#7C2D12',null);g.restore()}
  else{hnLotus(4);const sh=g.createLinearGradient(1920,0,900,0);sh.addColorStop(0,'rgba(5,10,40,.85)');sh.addColorStop(1,'rgba(5,10,40,0)');g.fillStyle=sh;g.fillRect(900,0,1020,H);
    popcornLogo(150,130,.28,0);title3d('हिंदी लोरी',1430,330,150,'#FDE68A','#F59E0B',24,'#7C2D12');title3d('BABY SLEEP',1430,500,100,'#BFDBFE','#3B82F6',20,'#172554');g.save();g.translate(1430,660);rr(-200,-56,400,112,56,'#DB2777');g.lineWidth=6;g.strokeStyle='#fff';g.stroke();txt('1 HOUR 💤',0,4,64,'#fff',null);g.restore()}}

function hvThumb(m){if(m==='hvthumbA'){hnPalace(2);const sh=g.createLinearGradient(W,0,700,0);sh.addColorStop(0,'rgba(20,5,35,.9)');sh.addColorStop(1,'rgba(20,5,35,0)');g.fillStyle=sh;g.fillRect(700,0,1220,H);
    g.save();g.translate(1380,330);g.scale(1.5,1.5);g.translate(-1380,-330);chandaMama(1380,330,150);g.restore();
    title3d('हिंदी लोरी',1400,640,170,'#FDE68A','#F59E0B',26,'#7C2D12');txt('बाँसुरी · Bansuri Lullaby',1400,790,64,'#FFF7ED',null);
    g.save();g.translate(1400,930);rr(-210,-58,420,116,58,'#DB2777');g.lineWidth=6;g.strokeStyle='#fff';g.stroke();txt('1 HOUR 💤',0,4,66,'#fff',null);g.restore();popcornLogo(150,130,.28,0)}
  else{hnRiver(3);const sh=g.createLinearGradient(0,H,0,420);sh.addColorStop(0,'rgba(10,8,40,.9)');sh.addColorStop(1,'rgba(10,8,40,0)');g.fillStyle=sh;g.fillRect(0,420,W,660);
    title3d('सुकून भरी लोरी',W/2,160,140,'#FDE68A','#F59E0B',24,'#7C2D12');txt('Soft Hindi Lullaby for Baby Sleep',W/2,300,60,'#FFF7ED',null);
    g.save();g.translate(W/2,990);rr(-220,-56,440,112,56,'#DB2777');g.lineWidth=6;g.strokeStyle='#fff';g.stroke();txt('1 HOUR 💤',0,4,64,'#fff',null);g.restore();popcornLogo(150,130,.28,0)}}
