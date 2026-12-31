// Renders story.html to story-confirm-email.png (1080x1920) and reports the lowest text edge.
const {chromium}=require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+path.join(__dirname,'story.html'));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
console.log(JSON.stringify(await p.evaluate(()=>{let b=0,t=1e4,r=0;document.querySelectorAll('.wrap *').forEach(e=>{const q=e.getBoundingClientRect();if(q.height){b=Math.max(b,q.bottom);t=Math.min(t,q.top);r=Math.max(r,q.right)}});return {top:Math.round(t),bottom:Math.round(b),right:Math.round(r)}})));
await p.screenshot({path:path.join(__dirname,'story-confirm-email.png')});await b.close()})();
