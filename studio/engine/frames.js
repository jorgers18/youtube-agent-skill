// Render one scene's animation frames. Usage: node frames.js scene.html frames.json outdir
// frames.json: [{svg, ts (text scale), to (text opacity), bz (background zoom)}, ...]
const {chromium}=require('playwright'); const fs=require('fs');
(async()=>{const [html,fj,out]=process.argv.slice(2);const fr=JSON.parse(fs.readFileSync(fj));
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+html);
for(let i=0;i<fr.length;i++){await p.evaluate(f=>{document.getElementById('fg').innerHTML=f.svg;
 const t=document.getElementById('txt');t.style.transform=`scale(${f.ts})`;t.style.opacity=f.to;
 document.getElementById('bgs').style.transform=`scale(${f.bz})`;},fr[i]);
 await p.screenshot({path:`${out}/f${String(i).padStart(5,'0')}.jpg`,type:'jpeg',quality:90});}
await b.close();})();
