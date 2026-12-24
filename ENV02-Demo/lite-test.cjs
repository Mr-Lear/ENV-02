const {chromium}=require('playwright'),fs=require('fs'),{pathToFileURL}=require('url'),path=require('path'),assert=require('assert')
;(async()=>{
const b=await chromium.launch({channel:'msedge',headless:true})
try{
const ctx=await b.newContext({viewport:{width:1440,height:944},acceptDownloads:true,reducedMotion:'reduce'})
await ctx.setOffline(true)
const page=await ctx.newPage(),err=[]
page.on('pageerror',e=>{err.push(e.message);console.log(e.message)});page.setDefaultTimeout(4200)
await page.goto(pathToFileURL(path.resolve('../sensor-device/index.html')).href)
const shot=async(f,selector)=>{await page.evaluate(s=>window.scrollTo({top:s?document.querySelector(s).getBoundingClientRect().top+scrollY-65:0,behavior:'instant'}),selector);await page.waitForTimeout(200);await page.screenshot({path:'lite'+f+'.png'})}
const click=sel=>page.locator(sel).click()
const field=async(sel)=>await page.textContent(sel)
await shot('hero');await shot('watch','#watch')
for(const name of ['pic','data','all']){await click('[data-view='+name+']');console.log(name,await field('#alertTitle'))}
await click('.watchEnd summary');await click('#jump');await click('#ack');assert((await field('#inbox')).includes('已确认'))
const dl=async sel=>{const [file]=await Promise.all([page.waitForEvent('download'),click(sel)]);console.log(file.suggestedFilename(),fs.statSync(await file.path()).size);return file}
await dl('#exportIncident')
await click('#loadWatch')
assert.equal(await page.locator('#tower [data-layer=ring]').count(),0)
await click('#bigKit');await shot('build','#build');console.log(await field('#summary'));assert.equal(await page.locator('[data-mod][aria-pressed=true]').count(),12)
for(const k of ['ble','wifi','usb']){
await click('[data-base='+k+']');console.log(k,await field('#verdict'))
assert.equal(await page.locator('#verdict').getAttribute('class'),k==='usb'?'warn':'')
}
await page.selectOption('#power','4.5');assert.equal(await page.locator('#verdict').getAttribute('class'),'warn')
await page.selectOption('#power','15');assert.equal(await page.locator('#verdict').getAttribute('class'),'')
await click('#bill summary');await click('[data-pos="1"][data-offset="-1"]');await click('#explode')
await dl('#save');const file=await dl('#make')
await file.saveAs('litecopy.html');const pop=await ctx.newPage();pop.on('pageerror',e=>err.push(e.message));await pop.goto(pathToFileURL(path.resolve('litecopy.html')).href)
assert.equal(await pop.textContent('#summary'),await field('#summary'));assert.equal(await pop.locator('[data-mod][aria-pressed=true]').count(),12);await pop.close()
await click('#bill summary');await click('[data-base=wifi]')
for(const width of [320,390,768,1024,1440]){
await page.setViewportSize({width,height:844})
let w=await page.evaluate(()=>document.documentElement.scrollWidth);console.log(width,w);if(w>width)err.push('overflow '+width)
if(width===390||width===320){await shot('mob'+width,'#choices');}if(width===390){await shot('mwatch','#watch');await shot('mbuild','#build');await shot('mhero')}
}
for(let i=0;i<6;i++){await page.locator('#tabs button').nth(i).click();await click('#useJob');console.log(i,await field('#productName'))}
await click('#moreScene summary');await click('#event');assert.equal(await field('#clock'),'08:15');await click('#reset');await click('#tour');await page.waitForTimeout(3550);assert(await page.locator('[data-mod][aria-pressed=true]').count()>2);await click('#tour')
console.log('errors',err);assert(!err.length)
}finally{await b.close()}
})().catch(e=>{console.log(e.message.slice(0,400),e.stack.split('\n').slice(-3));process.exitCode=1})
