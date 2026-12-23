from personaje import *
from functools import lru_cache
from types import SimpleNamespace

def estado(t):
    # Acercamiento, dos intentos, aterrizaje, estornudo y recuperación.
    k=max(0,min(1,(t-2.2)/.94))
    k=k*k*(3-2*k)
    salida=max(0,t-4.24)
    k*=max(0,1-5*salida)
    a=pulse(t,1.06,.25)
    b=pulse(t,2.09,.23)
    est=pulse(t,4.35,.12)
    resp=pulse(t,4.08,.21)
    ang=9*sin(4*t)*(1-k)+9*resp-17*est+6*pulse(t,4.57,.14)
    x=300+36*(a-b)
    y=259+6*cos(2*pi*t/3)-31*(a+b)-27*resp+57*est
    bx=(300-195*cos(pi*t/1.06))*(1-k)+k*x
    by=(124+53*cos(6*t)+18*(a+b))*(1-k)+k*(y-2)
    if t>4.24:
        bx=300+202*salida+52*sin(salida*6)
        by=248-179*salida+32*sin(7*salida)
    return SimpleNamespace(**locals())

@lru_cache
def cielo(color):
    return p('M0 0H600V600H0Z',color,0)+el(145,110,80,80,'#fff1ad')+p('M0 307 Q90 124 368 276 Q498 149 600 215 V600 H0Z','#89c994',0)

def paisaje(s):
    return ''.join(g(el(0,0,77,13,w)+el(12,-12,37,22,w),x+14*sin(s.t),y) for x,y in [(25,127),(467,90)])+p('M0 313 Q250 226 600 346 V600 H0Z','#b4d978',0)+el(308,516,230,39,'#74ad68')

def cuerpo(s):
    h=g(p('M0 0 C114 -27 13 -156 84 -149 C159 -138 142 72 0 57Z',w,7),430,424,14*sin(s.t*4))
    return h+el(300,393,181,136,w,7)+el(300,453,144,63,'#eae4eb')+''.join(el(300+112*j,491,52,39,w,7)+el(300+112*j,500,19,14,pink) for j in (-1,1))

def ropa(s):
    return p('M160 320 Q300 386 440 320 L434 360 Q300 417 166 360Z','#277693',6)+g(p('M0 0 Q-65 -58 -50 28 L0 12 L51 28 Q69 -60 0 0Z','#ff7153',5)+el(0,6,15,15,'#ffc452',4),300,388,8*sin(s.t*5))

def cara(s):
    mirada=max(-1,min(1,(s.bx-s.x)/120))
    feliz=3.42<s.t<3.85 or 4.8<s.t<5.55 or abs(s.t-.48)<.046
    h=rostro(s.t,mirada, max(s.a,s.b,s.resp),s.est,feliz)
    return g(h,s.x,s.y,s.ang,.91+.08*s.est,.91-.14*s.est+.05*s.resp)

def patas(s):
    h=''
    for j,v in [(-1,s.b),(1,s.a)]:
        h+=g(el(0,0,43,55,w,7)+el(0,11,21,16,pink)+''.join(el(q,-18+abs(q)/3,7,10,pink) for q in (-21,0,21)),300+j*(109+70*v),413-220*v+11*sin(s.t*4+j)+16*s.est,j*(30-54*v),1,1+.22*v)
    return h

def mariposa(t,color):
    h=''
    for j in [-1,1]:
        wing=p('M0 0 C-9 -57 79 -59 35 -1 C64 34 6 47 0 0Z',color,4)+el(27,-23,10,10,'#ffe590')+el(23,12,7,7,'#fff3d1')
        h+=g(wing,a=j*(.58+.4*sin(32*t)),b=1)
    return h+el(0,0,5,19,ink)+p('M0 -12 q-1 -11 -10 -13 M0 -12 q1 -11 10 -13',s=2)

def flor():
    return ''.join(g(el(0,-15,10,14,'#fffbe4'),r=a) for a in range(0,360,60))+el(0,0,10,10,'#ffb436')

def efectos(s):
    h=''
    if s.est>.05:
        for j in (-1,1):
            for k in range(3):
                h+=g(p('M0 0 l30 4',s=6).replace(ink,w),300+j*200,220+40*k,25*(k-1)*j,j*s.est,s.est)
    for i in range(9):
        h+=g(flor(),37+i*69,568+24*sin(i*8),10*sin(s.t*4+i),.69+.3*cos(i))
    if 3.18<s.t<4.07:
        h+=heart(485,197-64*(s.t-3.18),sin((s.t-3.18)*3.5))
    return h

def capas(plan):
    return [lambda s:cielo(plan['cielo']), paisaje,cuerpo,ropa,cara,patas,
            lambda s:g(mariposa(s.t,plan['alas']),s.bx,s.by,17*sin(6*s.t),.89-.44*s.k), efectos]
