const {chromium}=require('playwright'),assert=require('assert'),url=require('url'),path=require('path');
(async()=>{const b=await chromium.launch({channel:'msedge',headless:true});try{
let p=await b.newPage({viewport:{width:1280,height:830}}),err=[];p.on('pageerror',e=>err.push(e.message));await p.context().setOffline(true);await p.goto(url.pathToFileURL(path.resolve('M09.html')).href);await p.screenshot({path:'demo.png'})
await p.click('#go');await p.waitForTimeout(1800);console.log(await p.innerText('#power'));assert((await p.innerText('#power')).includes('允许'))
await p.click('#back');await p.waitForTimeout(650);assert((await p.innerText('#power')).includes('关闭'));await p.click('#cold');await p.click('#go');await p.waitForTimeout(1500);assert((await p.innerText('#power')).includes('断电'))
for(const w of [320,375,768,1280]){await p.setViewportSize({width:w,height:810});console.log(w,await p.evaluate(()=>document.documentElement.scrollWidth))}
console.log(err)
}finally{await b.close()}})().catch(e=>{console.error(e);process.exitCode=1})
