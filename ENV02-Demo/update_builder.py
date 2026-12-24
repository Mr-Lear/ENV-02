from pathlib import Path
p=Path('builder.js')
s=p.read_text('utf-8-sig').replace('base="ble",ids=["co2","pm"]','base="wifi",ids=["co2","voc","probe","cam"]')
s=s.replace("}else if(k==='cam'){","""}else if(k==='ring'){
face+='<path d="M-128 0v'+h+'a128 29 0 0 0 256 0V0a128 29 0 0 1-256 0" fill="#147467"/><path d="M-198 30H-96" stroke="#375052" stroke-width="6" stroke-linecap="round"/><rect x="-116" y="22" width="26" height="14" rx="4" fill="#16383a"/><text x="0" y="49" text-anchor="middle" font-size="12" font-weight="bold" fill="#b2ffe1">5 V　IN</text>'
}else if(k==='cam'){""").replace('<ellipse rx="128" ry="29" fill="url(#metal)"/>','')
s=s.replace("parts=['base',...ids];if(!ids.some(k=>mods[k].top))parts.push('lid')","parts=plan().parts").replace("k==='lid'?9:mods[k].h","k==='lid'?9:k==='ring'?ring.h*2.48:mods[k].h").replace("let y=210+total/2","const frame=Math.max(420,total+102);svg.setAttribute('viewBox','0 '+(210-frame/2)+' 460 '+frame);let y=210+total/2").replace("k==='lid'?'顶盖':","k==='ring'?'独立供电':k==='lid'?'顶盖':").replace('delay:180*(i-1)','delay:Math.min(180,1100/parts.length)*(i-1)').replace('亲手组装一台','选配设备')
s=s.replace("$('qty').textContent=ids.length+' / 2'","")
s=s[:s.index("$('order').innerHTML")]+"showSegments(msg)\n"+s[s.index('draw(animate)\n}'):]
s=s[:s.index('function toggle(k)')]+Path('stack.js').read_text('utf-8-sig')+s[s.index('function move()'):]
s=s.replace("function move(){stop();","function move(){stopWatch();stop();").replace("base=j.base;ids=j.ids.slice();","base=j.base;ids=j.ids.slice();starts=[];$('feed').value='auto';").replace("ids=[];separated=false;render()","ids=[];starts=[];$('feed').value='auto';separated=false;render()")
s=s.replace("$('meters').innerText","$('feed').selectedOptions[0].textContent,$('meters').innerText").replace("...ids.map(k=>mods[k].name","...plan().parts.filter(k=>!['base','lid'].includes(k)).map(k=>k==='ring'?'独立供电环 · 外接 5 V 供电':mods[k].name")
s=s.replace("['co2','pm'],'换班 · 把 VOC 换成 CO₂，比较换气前后的室内环境。'","['voc','pm','co2','probe','cam'],'换班 · 加入 CO₂、接触温度与视觉舱，自动分段供电。'").replace("['co2','cam'],'夜班 · 保留 CO₂，更换视觉舱，给异常加上授权快照。'","big,'夜班 · 八舱值守，查看独立供电环与各段负载。'").replace("stop();base='wifi';","stopWatch();stop();starts=[];$('feed').value='auto';base='wifi';")
s=s.replace("JSON.stringify([base,ids,$('power').value])","JSON.stringify([base,ids,$('power').value,$('feed').value,starts])").replace("const [m,list,supply]","const [m,list,supply,f='auto',r=[]]").replace("list.length<=2","list.length<=Object.keys(mods).length&&new Set(list).size===list.length&&['auto','manual','base'].includes(f)&&Array.isArray(r)&&r.every(k=>list.includes(k))&&(!list.includes('light')||list.at(-1)==='light')").replace("base=m;ids=list.slice();","base=m;ids=list.slice();starts=r.slice();$('feed').value=f;")
s=s.replace("fullName(base,ids)+'。'+bases[base].hint","bases[base].name+' · 已选 '+ids.length+' 只传感舱，配 '+(plan().segments.length-1)+' 只供电环。点击「查看选定组合」核对装配顺序与供电。'")
p.write_text(s,encoding='utf-8',newline='\n')
