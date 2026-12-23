from escena import cara, ThreadPoolExecutor, Path, tempfile, ET, perf_counter, json
from agua import *

def vista(t,u,j,s):
 h=p('M0 0H600V600H0Z','#ffaca1',0)+el(437,239,123,123,'#ffedab')
 for x,y in [(50,82),(310,53),(559,160)]:
  h+=g(el(0,0,73,13,'#ffe4c7')+el(-17,-9,31,19,'#ffe4c7'),x+9*sin(t),y)
 h+=p('M0 253 L90 159 L235 262 L318 213 L400 270 L600 182 V400 H0Z','#a684ac',0)
 h+=p('M0 271 Q180 181 390 306 Q580 224 600 241 V388 H0Z','#685c87',0)
 h+=wave(t,312,'#4099ae')
 for k in range(16):
  h+=el(442+42*sin(k*17),320+8*k,66+27*sin(t*4+k),2,'#ffdd99')
 for x in [22,238]:
  h+=g(p('M-18 0 H18 V100 H-18Z','#874344',5),x,390)
 h+=p('M-8 374 H289 V414 H-8','#ce7047')+p('M-8 374 H290 V389 H-8','#ffbe74',4)
 h+=g(p('M0 0 C-106 5 -44 -127 -84 -123 C-139 -101 -112 49 0 42Z',w),98,303,12*sin(4*t))
 return h+el(155,287,116,96,w,7)+el(148,337,81,39,'#e8e0ed')+el(85,369,38,25,w,6)+el(226,369,38,25,w,6)

def actor(t,u,j,s):
 shock=pulse(t,2.88,.58)
 h=g(cara(t,shock,.45*s,0,0),-300,-200)
 h=g(h,173+14*cos(t*2)-19*s,157-21*j+11*s,9-18*j+s*22*sin(t*26),.734)
 h+=g(p('M-40 -7 L20 22 L108 -18 Q80 44 -40 21Z','#fc4754',4),134,238)
 x=502-47*j
 y=116-58*j+9*sin(t*4)
 h+=p(f'M155 331 Q354 {41-85*j} {x} {y}',s=12)+p(f'M155 331 Q354 {41-85*j} {x} {y}',s=5).replace(ink,'#e39842')
 by=452-128*j+6*sin(t*7)+22*pulse(t,1.43,.15)
 h+=p(f'M{x} {y} Q{x+14} 201 {x} {by}',s=2)+el(x,by,11,18,'#f94c46',3)+el(x,by,10,4,w)
 return h+el(176,306,28,26,w,6)+el(224,253-14*j,26,27,w,6)

def salto(t,u,j,s):
 if 0<u<1:
  return fish(490-189*u,495-1240*u*(1-u),t,65-139*u,1.08)
 return ''

def frente(t,u,j,s):
 h=wave(t,470,'#39bcc6')
 for a,b in [(490,1.74),(301,3.42)]:
  v=t-b
  if 0<v<1.15:
   h+=el(a,474,116*v,23*v,'none',4).replace(ink,w)
  h+=spray(a,477,v,.78 if a>400 else 1.65)
 if u<0 or u>=1:
  z=(t-3.44)%6
  h+=fish(301-243*z if z<2 else 730-57*z,518+14*sin(6*t),t,8*cos(t*6),.9)
 for k in range(6):
  h+=el(100*k+29+13*sin(5*t+k),490+k%3*38,23,3,'#a7f7eb')
 if 3.8<t<5:
  for i in (-1,1):
   h+=el(163+67*i,173+150*(t-3.8)**2,6,13,'#66dafa',2)
 return h

def layer(fn):
 return [fn(t,(t-1.74)/1.7,pulse(t,1.97,.39),pulse(t,4.22,.47)) for t in (i/24 for i in range(144))]
if __name__=='__main__':
 start=perf_counter()
 out=Path(tempfile.mkdtemp(prefix='lote-',dir='.'))
 with ThreadPoolExecutor(max_workers=4) as pool:
  for i,parts in enumerate(zip(*pool.map(layer,[vista,actor,salto,frente]))):
   data=svg(''.join(parts))
   assert len(ET.fromstring(data)) > 10
   (out/f'{i:03}.svg').write_text(data)
 (out/'tiempo.json').write_text(json.dumps({'s':perf_counter()-start}))
