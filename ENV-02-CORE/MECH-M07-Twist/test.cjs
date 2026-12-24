const {chromium}=require('playwright'),{pathToFileURL}=require('url'),assert=require('assert');
(async()=>{const b=await chromium.launch({channel:'msedge',headless:true})
try{const p=await b.newPage({viewport:{width:1260,height:860}});let errors=[];p.on('pageerror',e=>errors.push(e.message));await p.context().setOffline(true)
await p.goto(pathToFileURL(require('path').resolve('M07.html')).href)
console.log(errors,await p.evaluate(()=>typeof gl+' '+document.getElementById('cad').width))
p.setDefaultTimeout(3000)
await p.screenshot({path:'view.png'});await p.click('#eyes');await p.click('#tight');await p.waitForTimeout(2250)
console.log(await p.innerText('#mode'),await p.innerText('#v'))
await p.screenshot({path:'locked.png'});await p.click('#eyes');await p.click('#cap');await p.click('#loose');await p.waitForTimeout(2300)
console.log(await p.innerText('#mode'),await p.innerText('#v'))
await p.setViewportSize({width:375,height:820});await p.waitForTimeout(330);console.log(await p.evaluate(()=>[document.documentElement.scrollWidth,gl&&gl.getError()]),errors)
await p.screenshot({path:'phone.png'});assert(!errors.length)
}finally{await b.close()}})().catch(e=>{console.error(e.message.slice(0,150));process.exitCode=1})

