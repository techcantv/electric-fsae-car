import math
def mh(rec,neck,zf,yf=170,hip=(585,195),pad=60):
    r,n=math.radians(rec),math.radians(neck)
    s=(hip[0]+490*math.sin(r),hip[1]+490*math.cos(r)); h=(s[0]+280*math.sin(n),s[1]+280*math.cos(n))
    ym=h[0]+150+10+pad                      # 10 mm helmet gap + pad, plate, tube radius
    dy,dz=h[0]-yf,h[1]-zf; R=math.hypot(dy,dz); th=math.atan2(dz,dy)+math.asin(205/R)
    return s,h,ym,zf+(ym-yf)*math.tan(th)
for rec in (30,35,40):
    for neck in (0,10,20,30):
        print(rec,neck,[tuple(round(v) for v in mh(rec,neck,zf)[1])+(round(mh(rec,neck,zf)[2]),round(mh(rec,neck,zf)[3])) for zf in (660,700,740)])
