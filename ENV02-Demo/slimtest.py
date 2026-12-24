from pathlib import Path
s=Path('review.cjs').read_text(encoding='utf-8-sig').replace("'V3'","'lite'").replace("await click('#jump')","await click('.watchEnd summary');await click('#jump')")
s=s[:s.index("assert(await page.locator('#tower")] + """assert.equal(await page.locator('#tower [data-layer=ring]').count(),0)
await click('#bigKit');await shot('build','#build');console.log(await field('#summary'));assert.equal(await page.locator('[data-mod][aria-pressed=true]').count(),12)
for(const k of ['ble','wifi','usb']){
await click('[data-base='+k+']');console.log(k,await field('#verdict'))
assert.equal(await page.locator('#verdict').getAttribute('class'),k==='usb'?'warn':'')
}
await page.selectOption('#power','4.5');assert.equal(await page.locator('#verdict').getAttribute('class'),'warn')
await page.selectOption('#power','15');assert.equal(await page.locator('#verdict').getAttribute('class'),'')
await click('#bill summary');await click('[data-pos="1"][data-offset="-1"]');await click('#explode')
""" +s[s.index("await dl('#save')"):]
s=s.replace("v3copy","litecopy")
s=s[:s.index("assert.equal(await pop.innerText('#meters')")]+"""assert.equal(await pop.locator('[data-mod][aria-pressed=true]').count(),12);await pop.close()
await click('#bill summary');await click('[data-base=wifi]')
""" +s[s.index("for(const width"):]
s=s.replace("await click('#event')","await click('#moreScene summary');await click('#event')").replace("assert((await field('#tourNote')).startsWith('2/5'))","assert(await page.locator('[data-mod][aria-pressed=true]').count()>2)").replace("await field('#summary strong')","await field('#productName')")
s=s.replace("if(width===390){","if(width===390||width===320){await shot('mob'+width,'#choices');}if(width===390){")
Path('lite-test.cjs').write_text(s,encoding='utf-8')
