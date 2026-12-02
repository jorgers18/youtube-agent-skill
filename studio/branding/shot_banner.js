const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:2560,height:1440}});
for(const f of process.argv.slice(2)){await p.goto('file://'+f);await p.screenshot({path:f.replace(/\.html$/,'.png')});}
await b.close();})();
