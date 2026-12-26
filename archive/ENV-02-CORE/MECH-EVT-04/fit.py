from stack import *
def rounded(w,h,r,ystart,yend):
    blank=rect(0,(ystart+yend)/2,w,yend-ystart,A+1.7-h/2,A+1.7+h/2)
    return cq.Workplane(obj=blank).edges('|Y').fillet(r).val()
wide=body.cut(rounded(15.4,9.4,2.2,ri-1,R+1))
assert wide.isValid() and len(wide.Solids())==1
wide.exportStep('step/Sleeve_wide.step')
wide.exportStl('stl/Sleeve_wide.stl',relative=False,tolerance=.02,angularTolerance=.08)
def check_usb():
    fits={}
    for key,gauge in [('12-6-R3',plug),('14-8-R4',plug_big),('12-6-R1.5',rounded(12,6,1.5,ri-.55,R+12)),('14-8-R1.5',rounded(14,8,1.5,ri-.55,R+12))]:
        gauge.exportStep('step/USB_'+key+'.step')
        row={}
        for name,sl in [('M03',body),('wide',wide)]:
            row[name]={'overlap_mm3':round(gauge.intersect(sl).Volume(),4),'clear_mm':round(gauge.distance(sl),4)}
        row['mask_mm']=round(gauge.distance(parts['J301_Edge_mask'][0]),4)
        fits[key]=row
        assert row['wide']['overlap_mm3']==0
    Path('usb.json').write_text(json.dumps(fits,indent=2))
    print(fits)
if __name__=='__main__':check_usb()

