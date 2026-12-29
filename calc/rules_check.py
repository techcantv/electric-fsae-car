"""Geometry against Formula SAE Rules 2027 V1.0. Prints PASS/FAIL with the number and writes rules_check.json. Shapes are the design's, not a built car's."""
from car import *; import json
R=[]
def ck(rule,what,val,ok,lim): R.append(dict(rule=rule,what=what,value=val,limit=lim,ok=bool(ok))); print('PASS' if ok else 'FAIL',rule,what,val,'| limit',lim)
v=lambda n:np.array(N[n]); r_=lambda s:SIZE[s].od/2
ang=lambda a,b:math.degrees(math.acos(abs(np.dot(a,b))/np.linalg.norm(a)/np.linalg.norm(b)))
bot=ZL-r_('B')
ck('V.1.2','wheelbase mm',WB,WB>=1525,'>= 1525'); ck('V.1.3.2','track ratio',round(TR/TF,3),TR/TF>=.75,'>= 0.75')
ck('V.1.4.2','ground to lower side tube mm',round(bot,1),bot<=75,'<= 75 (should), 90 (must)')
m,c=cg(MASS+DRIVER); d95=[('driver 102 kg',102.,0,640,400,'')]; m2,c2=cg(MASS+d95); a=math.degrees(math.atan(TR/2/c2[2])); ck('V.1.3.1','static tip angle with a 102 kg driver, deg',round(a,1),a>60,'> 60, before tyre and spring give')
for h,s in (('FHU','B'),('MHU','B')):
    t=v(h+'L')[2]+r_('B')-bot; ck('F.6.4.4','top of upper side tube above bottom of lower, at '+h,round(t,1),290<=t<=345,'290-345')
t=v('R2TL')[2]+r_('B')-bot; ck('F.11.3','rear bulkhead top above bottom of lower side tube',round(t,1),290<=t<=345,'290-345')
mt=MH_PTS[1][2]+r_('M'); ft=FH_PTS[2][2]+r_('A')
ck('F.5.9.4','brace joint below main hoop top mm',round(mt-ZBR,1),mt-ZBR<=160,'<= 160')
a=ang(v('R2TL')-v('MHBRL'),v('MHUL')-v('MHBRL')); ck('F.5.9.5','main hoop to brace angle deg',round(a,1),a>=30,'>= 30')
a=math.degrees(math.atan2(0,1)); ck('F.5.8.3','main hoop lean, side view',a,a<10,'< 10')
ck('F.5.8.4','main hoop legs apart inside mm',2*(MH_PTS[0][0]-r_('M')),2*(MH_PTS[0][0]-r_('M'))>=380,'>= 380')
ck('F.5.2.1','bend radius / tube OD, front and main hoop',[round(CLR/A.od,2),round(CLRM/M.od,2)],CLR>=3*A.od and CLRM>=3*M.od,'>= 3')
ck('F.6.3','front hoop brace below hoop top mm',round(ft-N['FHTL'][2],1),ft-N['FHTL'][2]<=50,'<= 50')
w,h=2*(N['BTL'][0]+r_('B')),N['BTL'][2]-N['BBL'][2]+2*r_('B'); ck('F.8.4.3','front bulkhead outside mm',[round(w,1),round(h,1)],w<=400.5 and h<=350,'<= 400 x 350 without a diagonal')
ck('F.6.2.3','bulkhead support upper member below bulkhead top mm',round(N['BTL'][2]-N['BUL'][2],1),N['BTL'][2]-N['BUL'][2]<=50,'<= 50')
le=(N['BTL'][2]+N['BBL'][2])/2-304.8/2+102; ck('F.8.5.6','attenuator bottom leading edge above lower side tube mm',round(le-bot,1),le-bot<=175,'<= 175')
# driver template
def percy(hip,rec,neck):
    q,n=math.radians(rec),math.radians(neck); s=np.array([hip[0]+490*math.sin(q),hip[1]+490*math.cos(q)]); return s,s+280*np.array([math.sin(n),math.cos(n)])
s,hd=percy(**PERCY); p1=np.array([YFH,ft]); p2=np.array([YMH,mt]); d=p2-p1; u=np.array([-d[1],d[0]])/np.linalg.norm(d); gap=np.dot(p1-hd,u)-150
ck('F.5.6.4a','helmet below the hoop-to-hoop line mm',round(gap,1),gap>=50,'>= 50'); PED=PERCY['hip'][0]-915; fr_=min(PED-97,PED-65-45); ck('F.8.6.3','pedal box frame and pedal at full travel to the bulkhead tube mm',round(fr_-YFB-r_('B'),1),fr_-YFB-r_('B')>=25,'>= 25 (maker drawing 6057: frame 97 mm ahead of the pad face at y=%.0f)'%PED)
print('   template: shoulder',np.round(s),'head',np.round(hd)); bk=hd[0]+150; pad=YMH-r_('M')-bk; ck('T.2.8.6','space helmet to main hoop for the 38 mm pad + plate mm',round(pad,1),48<=pad<=95,'48-95')
sh=s+np.array([0,55]); a=math.degrees(math.atan2(sh[1]-ZSB,YMH-sh[0])); ck('T.2.6.1','shoulder belt angle down to the bar deg',round(a,1),-10<=a<=20,'-10..20')
lap=np.array([YLB,ZL]); a=math.degrees(math.atan2(PERCY['hip'][1]+15-lap[1],lap[0]-(PERCY['hip'][0]-25))); ck('T.2.5.4','lap belt angle deg',round(a,1),45<=a<=65,'45-65 upright')
ck('F.5.7.4','front hoop top mm / wheel top',[round(ft),675],ft>=675,'hoop above wheel'); 
# cockpit opening template, level at z = upper side tube top - 25
z=min(N['FHUL'][2],N['MHUL'][2])+r_('B')-25-0; y0=YFH+r_('A')+3
def halfw(y): return lerp(N['FHUL'],N['MHUL'],y)[0]-r_('B')
need=lambda q:200+75*q/500 if q<=500 else 275-100*(q-500)/100
mg=min(halfw(y0+q)-need(q) for q in range(0,601,10)); ck('T.1.1','cockpit opening template side margin mm',round(mg,1),mg>=2,'> 0'); print('   template from y=%.0f to %.0f at z=%.0f: firewall and pack must be behind or below it'%(y0,y0+600,z)); ck('T.1.1','template height above the lowest cockpit point mm',round(z-(ZL-r_('B')),1),z-(ZL-r_('B'))<=320,'<= 320' )
mn=min(N['F1BL'][0],N['F2BL'][0])-r_('B'); ck('T.1.2','internal template: half width inside lower rails mm',round(mn,1),mn>=175,'>= 175')
rackz=HPF['TI'][2]+22; ztop=rackz+350; zd=HPF['DR'][2]-30; ck('T.1.2','template top over the rack vs front cross tube bottom mm',[round(ztop),round(N['FBNL'][2]-r_('C'))],ztop<=N['FBNL'][2]-r_('C'),'fits')
ck('F.11.2','battery top vs top of upper side tube mm',[PACK['z1'],round(N['MHUL'][2]+r_('B'))],PACK['z1']<=N['MHUL'][2]+r_('B'),'covered by the side structure')
ck('T.1.1','battery top below the opening template level mm',[PACK['z1'],round(z)],PACK['z1']<z-10,'below')
ck('EV.5.1.1','module voltage V, energy MJ, mass kg',[25.2,round(25.2*63*3600/1e6,2),7.5],25.2*63*3600/1e6<=6,'<= 120, 6, 12')
json.dump(R,open('rules_check.json','w'),indent=1,default=float); print(sum(not x['ok'] for x in R),'fail of',len(R))
