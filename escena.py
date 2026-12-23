from formas import *
from motor import ThreadPoolExecutor, Path, ET, tempfile
from time import perf_counter
import json

def fondo(t,l,q,n,u):
 h=el(300,300,480,480,'#ffcf86')+el(300,277,264,265,'#ffe8ae')
 for i in range(14):
  h+=g(p('M0 -16 Q1 0 13 0 Q1 1 0 16 Q-1 1 -13 0 Q-1 -1 0 -16',w,0),300+258*cos(i*pi/7),293+252*sin(i*pi/7),0,.7+.3*cos(t*5+i))
 h+=el(300,533,226,31,'#e9a368')
 h+=g(p('M0 5 C140 50 124 -114 74 -89 C41 -73 97 -20 0 -41Z',w,8),433,465,14*sin(5*t))
 return h+el(300,394,189,147,w,8)+el(300,473,154,55,'#e4dfe3')+''.join(el(300+i*119,508,54,39,w,7)+el(300+i*119,516,21,13,pink) for i in (-1,1))

def cara(t,l,q,n,u):
 h=p('M-157 -33 Q-187 -192 -129 -156 L-68 -115 Q0 -132 68 -115 L129 -156 Q187 -192 157 -33 C250 156 -250 156 -157 -33Z',w,8)
 for i in (-1,1):
  z=p('M99 -102 L140 -135 Q149 -126 144 -67Z',pink,0)+el(103,32,30+q*7,15,pink)
  z+=p('M143 18 l47 -11 M145 33 l43 9',s=5)
  if l>.55 or q>.2 or t>5:
   z+=p('M41 4 Q62 -22 83 4',s=9)
  else:
   z+=el(61,0,20,27,ink)+el(55,-10,7,8,w)+el(68,7,3,3,w)
  h+=g(z,a=i,b=1)
 h+=p('M-11 13 Q0 8 11 13 Q0 33 -11 13',pink,4)
 if l>.26:
  h+=el(0,49,36*l,31*l,ink)+el(0,63,20*l,10*l,pink)
 else:
  h+=p('M-26 30 Q-14 48 0 29 Q14 48 26 30',s=5)
 return g(h,300,225+21*l+7*q+4*sin(t*4),4*sin(t*3),1+.035*q,1-.04*q)

def manos(t,l,q,n,u):
 h=bun(n)
 for i in (-1,1):
  h+=g(el(0,0,37,49,w,7)+p('M-11 -42 l0 14 M5 -45 l0 14',s=4),112*i,29,32*i)
 return g(h,300,393-l*98+5*sin(6*t),-4*sin(3*t),1-.045*l,1-.14*l)

def fx(t,l,q,n,u):
 h=''
 if 0<u<.65:
  for i in range(9):
   h+=el(300+sin(i*4)*u*280,287-180*u+u*u*790-i*6,6*(1-u),5*(1-u),'#e88a31',2)
 if t>4.65:
  for i in (-1,1):
   h+=heart(300+i*205,207-85*(t-4.65),max(.01,sin((t-4.65)*2.3)))
 return h

def frame(i):
 t=i/24
 u=(t-.95)%1.65
 n=min(3,max(0,floor((t-.95)/1.65)+1))
 l=max(0,cos(min(abs(t-k) for k in (.95,2.60,4.25))*2.7))**2
 q=sin(14*u)**2 if n and u<1 else 0
 return t,l,q,n,u

def layer(fn):
 return [fn(*frame(i)) for i in range(144)]

if __name__=='__main__':
 start=perf_counter()
 out=Path(tempfile.mkdtemp(prefix='lote-',dir='.'))
 with ThreadPoolExecutor(max_workers=4) as pool:
  for i,parts in enumerate(zip(*pool.map(layer,[fondo,cara,manos,fx]))):
   data=svg(''.join(parts))
   assert ET.fromstring(data).find('.//{*}mask') is not None
   (out/f'{i:03}.svg').write_text(data)
 (out/'tiempo.json').write_text(json.dumps({'s':perf_counter()-start}))
