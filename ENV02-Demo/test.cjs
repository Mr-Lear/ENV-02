const {chromium}=require('playwright'),fs=require('fs'),{pathToFileURL}=require('url'),path=require('path'),assert=require('assert')
;(async()=>{
const b=await chromium.launch({channel:'msedge',headless:true})
try{
const context=await b.newContext({viewport:{width:1440,height:920},acceptDownloads:true})
const page=await context.newPage()
let err=[],remote=[]
page.on('pageerror',e=>err.push(e.message));page.on('request',r=>{if(r.url().startsWith('http'))remote.push(r.url())})
await page.context().setOffline(true)
const url=pathToFileURL(path.resolve('../ENV-02-模块化环境感知终端-交互产品手册.html')).href
await page.goto(url);page.setDefaultTimeout(4500)
const snap=async (f,id)=>{await page.evaluate(s=>window.scrollTo({top:s?document.querySelector(s).getBoundingClientRect().top+scrollY-68:0,behavior:'instant'}),id);await page.waitForTimeout(200);await page.screenshot({path:f+'.png'})}
await snap('desk')
console.log('errors',err,await page.title(),await page.locator('#mods button').count())
await snap('config','#build')
await snap('job','#field')
await snap('compare','#models')
for(let i=0;i<5;i++){
await page.locator('#tabs button').nth(i).click()
await page.locator('#sceneImg').evaluate(img=>img.decode())
await page.locator('#useJob').click()
await page.waitForTimeout(650)
console.log(i,await page.locator('#summary strong').innerText())
assert(!(await page.locator('#verdict').getAttribute('class')))
await page.locator('#explode').click()
await page.locator('#replay').click()
}
await page.locator('#reset').click()
const click=sel=>page.locator(sel).click()
await click('#choices [data-base=ble]')
await click('[data-mod=co2]');await click('[data-mod=pm]');await click('#flip')
await click('[data-mod=cam]');assert((await page.locator('#message').innerText()).includes('替换'))
await click('[data-replace=co2]')
assert(await page.locator('#verdict').getAttribute('class')==='warn')
await click('[data-mod=light]');await page.selectOption('#power','1');assert(await page.locator('#verdict').getAttribute('class')==='warn')
await page.selectOption('#power','3')
const download=async sel=>{const [dl]=await Promise.all([page.waitForEvent('download'),click(sel)]);console.log(dl.suggestedFilename(),fs.statSync(await dl.path()).size)}
await download('#save')
const [file]=await Promise.all([page.waitForEvent('download'),click('#make')])
const filePath=path.resolve('reload.html')
await file.saveAs(filePath)
const popup=await page.context().newPage()
popup.on('pageerror',e=>err.push('share '+e.message))
await popup.goto(pathToFileURL(filePath).href)
console.log('share',await popup.title(),await popup.locator('#summary strong').innerText())
assert((await popup.innerText('#summary strong')).includes('光谱舱'))
assert(await popup.locator('img').evaluateAll(imgs=>imgs.every(i=>i.naturalWidth>0)))
await popup.close()
await click('#tour');await page.waitForTimeout(3650);assert((await page.innerText('#tourNote')).startsWith('2/5'));await click('#tour')
await click('#play');await page.waitForTimeout(630);await click('#event');await download('#csv')
for(let w of [320,390,768,1024,1440]){
await page.setViewportSize({width:w,height:844})
const size=await page.evaluate(()=>document.documentElement.scrollWidth)
console.log('width',w,size)
if(w===390){await snap('mobile');await snap('mobile2','#build')}
if(w===768)await snap('tablet')
if(size>w)err.push('overflow '+w)
}
console.log('err',err,'remote',remote);assert(!err.length&&!remote.length)
}finally{await b.close()}
})().catch(e=>{console.error(e);process.exitCode=1})
