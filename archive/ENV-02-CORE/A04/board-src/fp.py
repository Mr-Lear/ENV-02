import json,csv
FP=json.load(open('pads.json',encoding='utf8'))
nets={};foot={}
for l in csv.DictReader(open('../Release/Circuit/PinMap.csv',encoding='utf-8-sig')):
 if l['PCB']=='PCB-A':nets.setdefault(l['Ref'],{})[l['Pad']]=l['Net']
for l in csv.DictReader(open('../CORE-EVT-A/Footprint-Map.csv',encoding='utf-8-sig')):
 foot[l['Ref']]=l['Footprint']
def geom(p):
 d=p['defaultPad']
 return [p['num'],*[round(x*.0254,3) for x in [p['centerX'],p['centerY'],d['width'],d['height']]],p['padAngle']]
