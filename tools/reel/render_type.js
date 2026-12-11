const { chromium } = require('playwright');
const fs=require('fs');
const B='file:///home/user/note-kit/banner/carousel/';
const OUT='/tmp/claude-0/-home-user-note-kit/b6e87257-cf6e-5d24-b74f-969b53ed97f7/scratchpad/frames/';
const FPS=30;
// ['T',sel,start,interval] = typewriter ; ['F',sel,start] = fade up
const slides=[
 {html:'reel.html',dur:3.8,a:[['T','.h1',0.2,0.065],['F','.photo',1.2],['T','.h2',1.55,0.065],['F','.line',2.7],['F','.en',2.75],['F','.sal',2.9]]},
 {html:'reel2.html',dur:3.9,a:[['T','.sal',0.1,0.06],['T','.new',0.6,0.05],['F','.badge',0.9],['T','.tag',1.45,0.05],['T','.main',2.55,0.11]]},
 {html:'reel3.html',dur:4.4,a:[['T','.en',0.1,0.04],['T','.l1',1.0,0.06],['T','.l2',1.7,0.075],['F','.photo',2.5],['T','.d1',2.9,0.045],['F','.pill',3.5],['F','.line',3.7],['F','.sal',3.75]]},
 {html:'reel4.html',dur:4.0,a:[['T','.en',0.1,0.04],['T','.h',0.7,0.07],['F','.photo',1.3],['T','.n1',2.0,0.045],['T','.n2',2.65,0.045],['F','.line',3.4],['F','.sal',3.45]]},
 {html:'reel5.html',dur:4.9,a:[['T','.t1',0.1,0.08],['T','.t2',0.6,0.06],['T','.t3',1.2,0.1],['F','.gold',1.85],['F','.panel',1.95],['F','.off',2.4],['T','.note',2.8,0.03],['F','.cta',3.7],['F','.sal',4.0],['F','.st',4.1]]},
 {html:'reel6.html',dur:3.5,a:[['T','.l1',0.15,0.07],['T','.l2',0.9,0.07],['F','.photo',1.75],['F','.line',2.4],['F','.sal',2.5]]},
];
(async()=>{
 const b=await chromium.launch();
 const p=await b.newPage({viewport:{width:1080,height:1920}});
 for(let si=0;si<slides.length;si++){
  const s=slides[si];
  await p.goto(B+s.html); await p.waitForTimeout(1800); await p.evaluate(()=>document.fonts.ready);
  await p.addStyleTag({content:'.ch{display:inline !important;background:none !important;padding:0 !important;margin:0 !important;box-shadow:none !important;border:0 !important;border-radius:0 !important}'});
  await p.evaluate((a)=>{
    for(const [k,sel] of a){ if(k!=='T')continue;
      document.querySelectorAll('#r '+sel).forEach(el=>{
        const w=document.createTreeWalker(el,NodeFilter.SHOW_TEXT); const ns=[]; while(w.nextNode())ns.push(w.currentNode);
        ns.forEach(n=>{ const f=document.createDocumentFragment();
          for(const ch of n.textContent){ if(/^\s$/.test(ch)){f.appendChild(document.createTextNode(ch));continue;}
            const sp=document.createElement('span'); sp.className='ch'; sp.textContent=ch; sp.style.opacity=0; f.appendChild(sp);}
          n.parentNode.replaceChild(f,n); });
      });
    }
  },s.a);
  const dir=OUT+'s'+(si+1)+'/'; fs.mkdirSync(dir,{recursive:true});
  const n=Math.round(s.dur*FPS);
  for(let f=0;f<n;f++){
    const t=f/FPS;
    await p.evaluate(({a,t})=>{
      for(const [k,sel,st,iv] of a){
        document.querySelectorAll('#r '+sel).forEach(el=>{
          if(k==='T'){ el.querySelectorAll('.ch').forEach((c,i)=>{ c.style.opacity=Math.min(1,Math.max(0,(t-(st+i*iv))/0.09)); }); }
          else { const q=Math.min(1,Math.max(0,(t-st)/0.4)); const e=1-Math.pow(1-q,3); el.style.opacity=e; el.style.translate='0 '+((1-e)*24)+'px'; }
        });
      }
    },{a:s.a,t});
    await (await p.$('#r')).screenshot({path:dir+String(f).padStart(4,'0')+'.png'});
  }
  console.log('slide',si+1,n);
 }
 await b.close();
})();
