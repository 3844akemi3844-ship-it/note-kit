const { chromium } = require('playwright');
const fs=require('fs');
const B='file:///home/user/note-kit/banner/carousel/';
const OUT='/tmp/claude-0/-home-user-note-kit/b6e87257-cf6e-5d24-b74f-969b53ed97f7/scratchpad/frames/';
const FPS=30;
const slides=[
 {html:'reel.html',dur:3.0,anim:[['.h1',0.15],['.photo',0.4],['.h2',0.9],['.line',1.4],['.en',1.45],['.sal',1.6]]},
 {html:'reel2.html',dur:3.0,anim:[['.sal',0.15],['.new',0.35],['.badge',0.5],['.tag',0.7],['.main',1.1]]},
 {html:'reel3.html',dur:3.0,anim:[['.en',0.15],['.l1',0.4],['.l2',0.8],['.photo',1.2],['.d1',1.7],['.pill',1.9],['.line',2.1],['.sal',2.15]]},
 {html:'reel4.html',dur:3.0,anim:[['.en',0.15],['.h',0.35],['.photo',0.7],['.n1',1.4],['.n2',1.45],['.line',1.7],['.sal',1.75]]},
 {html:'reel5.html',dur:3.5,anim:[['.t1',0.15],['.t2',0.3],['.t3',0.5],['.gold',0.7],['.panel',0.9],['.off',1.3],['.note',1.7],['.cta',1.95],['.sal',2.3],['.st',2.4]]},
 {html:'reel6.html',dur:3.0,anim:[['.l1',0.15],['.l2',0.6],['.photo',1.1],['.line',1.8],['.sal',1.9]]},
];
(async()=>{
 const b=await chromium.launch();
 const p=await b.newPage({viewport:{width:1080,height:1920}});
 for(let si=0;si<slides.length;si++){
  const s=slides[si];
  await p.goto(B+s.html); await p.waitForTimeout(1800); await p.evaluate(()=>document.fonts.ready);
  const dir=OUT+'s'+(si+1)+'/'; fs.mkdirSync(dir,{recursive:true});
  const n=Math.round(s.dur*FPS);
  for(let f=0;f<n;f++){
    const t=f/FPS;
    await p.evaluate(({anim,t})=>{
      for(const [sel,st] of anim){
        const els=document.querySelectorAll('#r '+sel);
        els.forEach(el=>{
          let q=Math.min(1,Math.max(0,(t-st)/0.45)); const e=1-Math.pow(1-q,3);
          el.style.opacity=e; el.style.translate='0 '+((1-e)*30)+'px';
        });
      }
    },{anim:s.anim,t});
    await (await p.$('#r')).screenshot({path:dir+String(f).padStart(4,'0')+'.png'});
  }
  console.log('slide',si+1,'frames',n);
 }
 await b.close();
})();
