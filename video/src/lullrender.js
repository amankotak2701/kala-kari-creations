const {chromium}=require('playwright');const {spawn}=require('child_process');const path=require('path');
(async()=>{const [mode,dur,out]=process.argv.slice(2);const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080}});
await p.goto('file://'+path.resolve(__dirname,'lull.html'));await p.evaluate(()=>window.ready);await p.evaluate(m=>{window.LMODE=isNaN(+m)?m:+m},mode);
const grab=async t=>Buffer.from((await p.evaluate(t=>{draw(t);return document.getElementById('c').toDataURL('image/jpeg',0.93)},t)).split(',')[1],'base64');
if(out.endsWith('.jpg')){require('fs').writeFileSync(out,await grab(Number(dur)));await b.close();return}
const fps=30,N=Math.round(Number(dur)*fps);const ff=spawn('ffmpeg',['-y','-v','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p',out],{stdio:['pipe','inherit','inherit']});
for(let i=0;i<N;i++){const buf=await grab(i/fps);if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r))}ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close()})();
