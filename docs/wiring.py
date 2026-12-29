"""Two wiring diagrams as SVG: the high voltage circuit and the shutdown circuit."""
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
class S:
    def __init__(s,w,h): s.w,s.h,s.o=w,h,[]
    def box(s,x,y,w,h,t,sub='',fill='#ffffff',st='#1f2a33',fs=13,dash=''):
        s.o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5" fill="{fill}" stroke="{st}" stroke-width="1.6" {"stroke-dasharray=%s6 4%s"%(chr(34),chr(34)) if dash else ""}/>')
        L=t.split('|'); n=len(L)+len([q for q in sub.split('|') if q]); y0=y+h/2-(n-1)*fs*.62+fs*.35
        for i,l in enumerate(L): s.o.append(f'<text x="{x+w/2}" y="{y0+i*fs*1.24}" font-size="{fs}" font-weight="600" text-anchor="middle" fill="#14202a">{l}</text>')
        for j,l in enumerate([q for q in sub.split('|') if q]): s.o.append(f'<text x="{x+w/2}" y="{y0+(len(L)+j)*fs*1.24}" font-size="{fs-2}" text-anchor="middle" fill="#46545f">{l}</text>')
    def line(s,pts,c='#e06500',w=4,dash=''): s.o.append(f'<polyline points="{" ".join(f"{a},{b}" for a,b in pts)}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" {"stroke-dasharray=%s7 5%s"%(chr(34),chr(34)) if dash else ""}/>')
    def text(s,x,y,t,fs=12,a='start',c='#14202a',b=False): s.o.append(f'<text x="{x}" y="{y}" font-size="{fs}" text-anchor="{a}" fill="{c}" {"font-weight=%s600%s"%(chr(34),chr(34)) if b else ""}>{t}</text>')
    def save(s,f): open(f,'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {s.w} {s.h}" font-family="Inter, DejaVu Sans, sans-serif"><rect width="{s.w}" height="{s.h}" fill="#fff"/>'+''.join(s.o)+'</svg>')
O='#fff1e3'; G='#eef3f6'; R='#fdeaea'
d=S(1240,760); d.text(20,30,'High voltage circuit: 86.4 V nominal, 100.8 V full. Every orange line is dangerous.',17,b=True)
d.box(20,50,720,560,'','',fill='#fffaf4',st='#e06500',dash=1); d.text(32,72,'Battery container (aluminium, grounded)',13,b=True)
for i in range(4): d.box(50,100+i*95,150,62,f'Module {i+1}','6s14p, 25.2 V max',O)
for i in range(3): d.box(75,167+i*95,100,20,'maint. plug','',R,fs=10)
[d.line([(125,162+i*95),(125,167+i*95)]) or d.line([(125,187+i*95),(125,195+i*95)]) for i in range(3)]; d.line([(200,131),(250,131)]); d.box(250,106,95,50,'300 A fuse','FWA-300B',O); d.line([(345,131),(400,131)]); d.box(400,106,110,50,'Relay +','GV200',O); d.line([(510,131),(660,131),(660,131)])
d.line([(125,447),(125,500),(250,500)]); d.box(250,475,120,50,'Current sensors','BMS + brake check',O); d.line([(370,500),(400,500)]); d.box(400,475,110,50,'Relay -','GV200',O); d.line([(510,500),(800,500)])
d.line([(380,131),(380,205),(400,205)],w=2); d.box(400,182,110,46,'Precharge','relay + 47 ohm',O,fs=12); d.line([(510,205),(560,205),(560,131)],w=2)
d.box(250,270,130,76,'BMS','Orion 2, 96-S|28 fused sense wires|48 sensors',G); d.line([(200,320),(250,308)],w=1.5); d.box(410,270,130,76,'Tractive board','precharge logic|HV lamp, ready light|isolated CAN + key',G); d.box(570,270,140,76,'Insulation monitor','Bender, trips above|50 kohm to chassis',G)
d.line([(640,131),(640,270)],w=1.5); d.line([(655,500),(655,346)],w=1.5); d.line([(475,346),(475,430),(600,430),(600,500)],w=1.5); d.line([(475,270),(475,245),(600,245),(600,131)],w=1.5)
d.line([(660,131),(800,131)]); d.box(800,106,120,50,'Manual|disconnect','',O); d.line([(920,131),(985,131),(985,250)]); d.box(900,250,190,250,'Motor controller','Sevcon Gen4 Size 6|its signals are|also high voltage',O); d.line([(800,500),(860,500),(860,440),(900,440)])
d.box(1125,250,95,70,'Motor','ME1616',O); [d.line([(1090,268+i*17),(1125,268+i*17)],w=3) for i in range(3)]; d.line([(1172,320),(1172,370),(1090,370)],w=1.5); d.text(1096,388,'encoder',11)
d.box(960,540,130,56,'Discharge','330 ohm + relay on|the tractive board',O,fs=12); d.line([(1000,540),(1000,500)],w=2); d.box(1110,540,115,56,'Test points','HV+ HV-, 5 kohm',O,fs=12); d.line([(1060,500),(1060,520),(1160,520),(1160,540)],w=1.5)
d.box(20,640,230,90,'Charger TSM2500','connected on the cart or|with the car locked off|120 / 240 V, max 98.4-100.8 V',G,fs=12); d.box(270,640,470,90,'Rules for every small high voltage wire','own DC fuse in both poles, rated above 101 V, within 150 mm of its source;|90 C insulation; 20 mm from any 12 V wire or a barrier between them|no fuse in the discharge path or the test points. The discharge resistor connects at the|controller, after the disconnect, so it still works with the disconnect pulled out',"#fff",fs=12)
d.box(760,640,465,90,'Cable','70 mm2 orange shielded, shield to chassis; motor leads in orange conduit,|clamped to take 200 N; bolted joints copper to copper, all-metal lock nuts,|torque from the maker of each terminal, then marked with paint','#fff',fs=12)
d.save('hv.svg')
q=S(1240,700); q.text(20,30,'Shutdown circuit, 12 V: the current of the two main relays goes through every one of these, in this order',17,b=True)
seq=[('12 V battery','minus to chassis'),('Fuse 10 A','own branch'),('LV master','red disc, key'),('Brake check','shutdown board'),('Insulation','shutdown board'),('Inertia switch','8-11 g'),('Stop: cockpit',''),('Stop: left',''),('Stop: right',''),('BMS','shutdown board'),('Brake over-travel','behind the pedal'),('TS master','orange disc, lock'),('Disconnect','interlock'),('Connectors','interlock loop'),('Precharge logic','tractive board'),('Relays + and -','2 coils')]
xy=[]
for i,(a,b) in enumerate(seq):
    r=i//6; c=i%6; c=c if r%2==0 else 5-c; x,y=25+c*203,60+r*112; xy.append((x,y)); q.box(x,y,165,64,a,b,G if 'board' in b else ('#fdeaea' if 'Stop' in a or 'master' in a or 'over' in a else '#fff'),fs=13)
for (a,b),(c,e) in zip(xy,xy[1:]):
    if b==e: q.line([(a+165,b+32),(c,e+32)] if c>a else [(a,b+32),(c+165,e+32)],'#1f5fa8',3)
    else: q.line([(a+82,b+64),(c+82,e)],'#1f5fa8',3)
y=410; q.text(20,y,'Signals',15,b=True)
q.box(25,y+15,270,120,'Shutdown board','in: 2 brake pressures, battery current,|BMS ok, insulation ok, reset button|out: 3 contacts, BMS and IMD lamps,|green / red status lamps',G,fs=12); q.box(325,y+15,270,120,'Tractive board','in: battery voltage, controller voltage|out: relays, two amber ready-to-move|lamps, isolated CAN and key relay',G,fs=12)
q.box(625,y+15,290,120,'Vehicle controller','in: 2 pedal sensors, 2 brake pressures,|start button, wheel speeds, temperatures|out: torque by CAN, buzzer, pump, fan,|brake light, display, log',G,fs=12); q.box(945,y+15,270,120,'BMS','CAN: current limits, cell voltages and|temperatures. Open-drain ok signal|to the shutdown board',G,fs=12)
q.text(20,585,'Two devices can only be reset by a person beside the car: the shutdown board and the tractive system master switch.',13); q.text(20,607,'The buttons, switches and interlocks carry the coil current themselves: about 7.5 A for 75 ms, then 0.3 A.',13); q.text(20,629,'The brake light also works from the pressure sensors without software. The vehicle controller can only lower the torque the driver asks for.',13); q.text(20,651,'Colours: orange is only ever high voltage. Test points: red jacks HV+ and HV-, black jack chassis.',13)
q.save('sdc.svg')
