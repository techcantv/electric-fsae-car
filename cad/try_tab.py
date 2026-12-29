import json,os,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','cad')); from susp_cad import *
OUT=os.environ['CAD_OUT']; import glob
parts=[os.path.basename(p)[:-9] for p in glob.glob(OUT+'/*.part.txt')]
asm=open(OUT+'/main.asm.txt').read(); import re
uses=dict(re.findall(r'use (\S+) = part\("(\S+?)\.part"',asm))
stand={}
for n,f_ in uses.items():
    if f_=='tyre': stand[n]=[{"cylinder":["520 mm","196 mm"],"turn":[0,"90 deg",0]}]
    elif f_ in ('t_main_hoop','t_front_hoop','nose','seat','t_sis_low'): pass
    else: stand[n]=[]
tab={"title":"Try it","about":"Drive it with the pedal and the wheel","show":"world","format":"4.160","physics":8,"result":"simulated","place":"airfield",
 "design":{"standIns":stand,"flexible":["chain"]+[u for u in uses if uses[u] in('spring_f',)]},
 "sliders":[{"name":"Accelerator","id":"gas","range":[0,100],"value":45,"unit":"%"},{"name":"Steering","id":"turnw","range":["-45 deg","45 deg"],"value":"0 deg","step":"5 deg","shownAs":"angle (deg)"}],
 "materials":{"rubber":{"like":"rubber","friction":1.0}},"let":{"wheel_torque":"120 N·m * 54 / 14 * 0.95"},
 "actors":{"driver":{"model":"man","at":["seat",0,"600 mm","110 mm"],"facing":"-90 deg","pose":"sit"}},
 "electronics":{"loop":{"pedal":"smooth(go * gas / 100, 0.4 s)"},
   "outputs":[{"motor":"drive","effort":"wheel_torque * pedal","speed":"1200 rpm","most":"450 N·m"},{"motor":"steer","to":"turnw","speed":"180 deg/s","most":"60 N·m"},
     {"noise":"whine","spinSpeed":"3000 rpm * pedal","count":14,"level":"0.5 * pedal"}]},
 "camera":{"from":["-40 deg","9 deg"],"at":["steering_wheel",0,"500 mm","450 mm"],"span":"4200 mm"},
 "scenes":[{"title":"Pull away","duration":"6 s","expect":["travel of design over 3 m","design stays upright"],"inputs":[],
   "readouts":[{"name":"Speed","speed":"design","shownAs":"speed (km/h)"}],
   "steps":[{"t":"0.5 s","for":"0.3 s","set":"go","to":1,"button":"Press the accelerator"},{"t":"4.5 s","for":"0.3 s","set":"go","to":0,"button":"Lift off"}]}]}
json.dump(tab,open(OUT+'/try_it.tab.txt','w'),indent=1,ensure_ascii=False)
