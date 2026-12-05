function bsThumb(m){const t=1.5;
 if(m==='thumbA'){bsSky(t,'#061433','#123A73','#1F5C8F');
  const sg=g.createLinearGradient(0,860,0,H);sg.addColorStop(0,'#1E3A8A');sg.addColorStop(1,'#0B1A45');g.fillStyle=sg;g.fillRect(0,860,W,220);
  g.save();g.translate(1350,940);g.scale(1,.3);glow(0,0,380,'rgba(254,240,138,.45)');g.restore();
  softCloud(1700,820,1.2,'#2E4A86');softCloud(980,880,1.0,'#2A4380');
  g.save();g.translate(1350,470);g.rotate(.05);glow(0,0,560,'rgba(254,240,138,.42)');crescent(0,0,400,'#FEF08A',.35);g.save();g.translate(-40,160);g.rotate(-.55);baby(200,-55,1.3,t,{blanket:'#C4B5FD',cap:'#A5F3FC'});g.restore();g.restore();
  g.save();g.globalAlpha=1;txt('z',1610,250,70,'#E0F2FE','#1E3A8A');txt('z',1660,180,90,'#E0F2FE','#1E3A8A');txt('Z',1725,95,110,'#E0F2FE','#1E3A8A');g.restore();
  title3d('BABY',470,200,190,'#BAE6FD','#0284C7',28,'#0C2A4D');title3d('SLEEP',470,390,190,'#FDE68A','#F59E0B',28,'#7C2D12');title3d('MUSIC',470,575,170,'#FBCFE8','#EC4899',28,'#831843');
  g.save();g.translate(470,760);rr(-270,-62,540,124,62,'#0EA5E9');g.lineWidth=8;g.strokeStyle='#fff';g.stroke();g.fillStyle='#000';txt('1 HOUR 💤',0,4,74,'#fff',null);g.restore();
  g.save();g.translate(470,905);txt('Fall asleep fast 🌙',0,0,60,'#E0F2FE',null);g.restore();popcornLogo(1820,1000,.16,0)}
 else{fireflyForest(t,1);g.fillStyle='rgba(4,19,31,.25)';g.fillRect(0,0,W,H);
  g.save();g.translate(1390,740);g.scale(1.55,1.55);g.translate(-960,-880);fox(960,880,1,t);fox(1110,915,.45,t+1,'#FB923C');g.restore();
  g.save();txt('z',1170,540,70,'#ECFCCB','#065F46');txt('z',1220,460,90,'#ECFCCB','#065F46');txt('Z',1290,370,110,'#ECFCCB','#065F46');g.restore();
  title3d('LULLABY',470,210,170,'#A7F3D0','#059669',28,'#064E3B');title3d('FOR BABIES',470,390,130,'#FDE68A','#F59E0B',26,'#7C2D12');
  g.save();g.translate(470,570);rr(-270,-62,540,124,62,'#059669');g.lineWidth=8;g.strokeStyle='#fff';g.stroke();g.fillStyle='#000';txt('1 HOUR 💤',0,4,74,'#fff',null);g.restore();
  g.save();g.translate(470,720);txt('Calm sleep music 🌙',0,0,58,'#ECFCCB',null);g.restore();popcornLogo(1820,1000,.16,0)}}
