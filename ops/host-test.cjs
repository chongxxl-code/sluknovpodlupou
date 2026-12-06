const {chromium}=require('playwright-core');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const dist=process.env.ATLAS_DIST || 'dist';
(async()=>{
 const origin=new URL(process.env.ATLAS_PREVIEW_URL).origin;
 for(const path of ['/','/?lang=de','/index.html','/404.html','/media/view-dc3ec9dbeaf1b5cd.webp','/missing']){
   const r=await fetch(origin+path);assert.equal(r.status,401);assert.equal((await r.arrayBuffer()).byteLength,0);
 }
 const auth={Authorization:'Basic '+Buffer.from('atlas:'+process.env.ATLAS_PREVIEW_PASSWORD).toString('base64')};
 for(const path of ['index.html',...fs.readdirSync(dist+'/media').map(n=>'media/'+n)]){
   const r=await fetch(origin+'/'+path,{headers:auth});assert.equal(r.status,200);assert.deepEqual(Buffer.from(await r.arrayBuffer()),fs.readFileSync(dist+'/'+path));
 }
 assert.equal((await fetch(origin+'/missing',{headers:auth})).status,404);
 console.log('Anonymous 401 across six paths; authorized HTML and all seven WebP byte-identical to dist; missing path 404.');
 const b=await chromium.launch({channel:'msedge',headless:true});
 try {
 for(const [width,lang] of [[1280,'cs'],[390,'de']]){
 const ctx=await b.newContext({viewport:{width,height:844},hasTouch:width<500,httpCredentials:{origin,username:'atlas',password:process.env.ATLAS_PREVIEW_PASSWORD}});
 const p=await ctx.newPage();const errors=[];p.on('pageerror',e=>errors.push(String(e)));
 await p.goto(origin+'/?lang='+lang);assert.equal(await p.locator('html').getAttribute('lang'),lang);
 assert.equal(await p.locator('#cover-image').evaluate(async e=>{await e.decode();return e.naturalWidth}),1505);
 await p.click('#cover-zoom');await p.locator('#mem-dialog').waitFor({state:'visible'});await p.keyboard.press('Escape');
 await p.click('#navdem');await p.locator('#tabs button').nth(1).click();
 assert.equal(await p.locator('#tabs [aria-pressed=true]').count(),1);
 await p.selectOption('#cx-station','Varnsdorf');await p.selectOption('#border-town','14626410');assert.match(await p.innerText('#border-summary'),/Oppach/);
 await p.click('#cs');await p.click('#map-info-title');await p.click('#mapload');await p.waitForFunction(()=>!document.querySelector('#mapload').disabled,{},{timeout:40000});
 const status=await p.innerText('#mapstatus');assert.match(status,/Živá data/);assert.equal(await p.locator('[data-street]').count(),83);
 await p.route('**/MapServer/*/query?**',route=>route.abort());await p.click('#mapload');await p.waitForFunction(()=>!document.querySelector('#mapload').disabled);
 assert.match(await p.innerText('#mapstatus'),/Obnova se nezdařila/);assert.equal(await p.locator('[data-street]').count(),83);
 assert.ok(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));assert.deepEqual(errors,[]);
 console.log(width,lang,'PASS: gallery, graphs, town comparison, live RUIAN and failed refresh',status);await ctx.close();
 }
 }finally{await b.close()}
})().catch(e=>{console.error(e.message);process.exitCode=1});
