const {chromium}=require('playwright');const path=require('path');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1280,height:720}});
p.on('pageerror',e=>console.log('ERR',e.message));await p.goto('file://'+path.resolve(__dirname,'lullthumb.html'));await p.evaluate(()=>window.ready);
const d=await p.evaluate(()=>{window.draw(1);return document.getElementById('c').toDataURL('image/png')});require('fs').writeFileSync('lull/thumb.png',Buffer.from(d.split(',')[1],'base64'));await b.close()})();
