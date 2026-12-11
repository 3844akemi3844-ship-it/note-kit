const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file:///home/user/note-kit/banner/carousel/reel6.html');await p.waitForTimeout(2000);await p.evaluate(()=>document.fonts.ready);
await (await p.$('#r')).screenshot({path:'/home/user/note-kit/banner/carousel/reel6-1080x1920.png'});await b.close();})();
