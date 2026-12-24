const fs=require('fs'),sharp=require('sharp')
async function img(path,w=1300,q=85){
let data=await sharp(path).resize({width:w,withoutEnlargement:true}).webp({quality:q}).toBuffer()
return 'data:image/webp;base64,'+data.toString('base64')
}
async function build(){
const get=p=>fs.readFileSync(p,'utf8').replace(/^\uFEFF/,'')
let pics={}
for(let k of ['lab2','factory2','ai2','lab','camera','study'])pics[k]=await img('assets/'+k+'.png')
let css=get('look.css')+'\n'+get('extra.css')+'\n'+get('polish.css')+'\n'+get('watch.css')+'\n'+get('lite.css')
let js=get('lite-scenes.js')+'\n'+get('lite-builder.js')+'\n'+get('lite-watch.js')
new Function(js.replace('@@pictures@@','{}'))
const html=get('minimal.tpl').replace('@@style@@',()=>css).replace('@@script@@',()=>js).replace('@@pictures@@',JSON.stringify(pics)).replace('@@hero@@',await img('assets/hero.png',1536,91)).replace('@@watch@@',await img('assets/one.png',1350,88)).replace('@@section@@',await img('../ENV-02-CORE/MECH-M06-half/section.png',1100,88))
if(html.includes('@@'))throw Error('missing resource')
const path='../ENV-02-多模态远程监控-精简版.html'
fs.writeFileSync(path,html)
const page='../sensor-device/index.html',old=get(page)
const meta=old.slice(old.indexOf('<meta name="description"'),old.indexOf('<style>')).replace('分段独立供电','基座统一供电').replace(/一台基座，按任务叠加感知/g,'画面没变，现场变了').replace(/从实验室远程值守到机器人训练[^"]*/,'ENV-02 模块化多模态远程监控，体验声级、振动与温升联动回放，组合 12 种传感舱，基座统一供电。').replace(/体验五种应用场景[^"]*/,'绿灯还亮着，风扇还在转吗？远程回看声级、振动和温度的变化。')
fs.writeFileSync(page,html.replace('<style>',meta+'<style>'))
console.log(fs.statSync(path).size)
}
build()
