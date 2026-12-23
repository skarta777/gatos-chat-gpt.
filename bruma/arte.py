from math import *
from .ritmo import recorrido as curve, pulso
import random
from . import tinta as lib
b=[]
D='#18172e';W='#fff6cf';A='#50ffef';R='#ff3859'
def ease(x):
 x=min(1,max(0,x));return x*x*(3-2*x)
def g(x=0,y=0,s=1,a=0,h=None,o=1):b.append(f'<g opacity="{o}" transform="translate({x} {y}) rotate({a}) scale({s} {s if h==None else h})">')
def end():b.append('</g>')
def p(d,f=D,w=0,c=D):b.append(f'<path d="M{d}" fill="{f}" stroke="{c}" stroke-width="{w}"/>')
def l(d,w,c=D):p(d,'none',w,c)
def e(x,y,r,f,h=None,w=0,c=D):b.append(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r if h==None else h}" fill="{f}" stroke="{c}" stroke-width="{w}"/>')
def rect(x,y,u,v,c):b.append(f'<rect x="{x}" y="{y}" width="{u}" height="{v}" fill="{c}"/>')
def grad(n,colors,rad=False):
 k='radialGradient' if rad else 'linearGradient';at='' if rad else 'x2="0" y2="1"'
 b.append(f'<{k} id="{n}" {at}>'+''.join(f'<stop offset="{i/(len(colors)-1)}" stop-color="#{c[:6]}" stop-opacity="{0 if len(c)>6 else 1}"/>' for i,c in enumerate(colors))+f'</{k}>')
D='#100f21'
def start():
 b.clear()
 grad('sky',['33335b','df6071','ffcb81','f78756','51406a','19142e'])
 grad('sun',['fffce0','ffaf49','ff671000'],True)
 grad('glow',['ffffff','43fff4','00baff00'],True)
 grad('fire',['ffffff','ff752a','f4150000'],True)
def raster():return lib.image(''.join(b))
def forest(t,X,H):
 start()
 rect(0,0,540,960,'url(#sky)')
 e(403-X*.04,H-201,327,'url(#sun)');e(403-X*.04,H-201,82,'#fffbd7')
 for j,col in enumerate(['#c46470','#874663','#462e52','#251e38']):
  z=1.55**j
  for i in range(-2,11):
   x=(i*110-X*z*.24)%1430-450
   if x>690 or x< -160 or (j>=2 and i in [3,4,6,8]):continue
   q=random.Random(i+87*j)
   g(x,H-60+25*j,z*q.uniform(.5,1.1),q.uniform(-6,6))
   p('-19 8Q-5 -88 -6 -590L3 -590Q6 -94 19 8Z',col)
   l('-5 -28Q-1 -165 -4 -345',1.6,'#f69965')
   for k in range(6):
    y=-q.randint(88,430);s=q.choice([-1,1])
    g(0,y,s,0,1)
    p('0 0Q26 -21 36 -46L30 -23L73 -47Q33 -15 0 8Z',col)
    for m in range(4):
     xx=q.randint(18,84);yy=q.randint(-65,-36)
     e(xx,yy,q.randint(13,40),col,q.randint(6,21))
    end()
   end()
  rect(0,H-54+j*25,540,530,col)
 for j in range(5):
  g(234+j*88-X*.04,H-310,1,30,o=.08)
  p('0 0L120 870H-26Z','#ffe8ad');end()
 for i in range(32):
  q=random.Random(155+i)
  y=H+21+i**1.6
  x=(q.randint(0,880)-X*(1+i*.04))%880-180
  l(f'{x} {y}h{q.randrange(12,201)}',q.randint(2,8),'#543149')
 return raster()

def face(t,alert=0):
 # Profile with separated iris, lid, eyebrow, loose strands and earring
 p('-46 17L-48 -42L43 -45L48 -8L44 1L58 18L49 20Q48 32 40 45Q39 50 15 44L-19 75L-48 52Z','#c45649',2.6)
 p('-8 -24L42 -23L46 -9L43 1L56 17L45 17L48 23L38 25L46 27L39 42Q11 40 -7 18Z','#ffb579')
 p('41 -19L45 -8L42 1L55 16L47 15L39 7Z','#ffe1a1')
 p('-9 -24L43 -22L42 -10L21 -17L28 -4L3 -9L10 17Z','#da6048')
 p('-2 21L17 41L-21 60Z','#713445')
 g(25,1,1,-8,(1+.27*alert)*(1-.95*exp(-((t-3.28)/.045)**2)))
 p('-17 -8Q4 -5 15 -4Q13 12 -4 8Z','#ffefd8',1.2)
 g(-3*alert+3*pulso((t-3.31)/.18)*alert,1.9*alert)
 e(6+alert*1.5,1,6,D,8);e(6+alert*1.5,2,4.9,'#f84c1b',6)
 e(7,0,2.7,D,5);e(9,-1,1.8,W);l('4 6l4 -1',1.3,'#ffea3d');end()
 p('-23 -13Q-1 -5 17 -7L13 -2Q-6 -3 -23 -13');end()
 p(f'1 {-23-alert*5}Q26 -13 41 {-9-alert*3}L37 -6Z')
 l('38 25l10 -2',1.7);l('41 30h4',1,'#9d3e44')
 for i in range(5):l(f'{5+3*i} {15-i*.7}l-3 5',.7,'#903139')
 p('22 14L28 19L31 13L35 27L29 22L26 27Z','#9f2436')
 p('-12 38Q-21 41 -49 49L-40 39L-76 54L-55 22L-99 30L-72 3L-100 -11L-69 -15L-84 -45L-47 -39L-52 -67L-27 -55L-12 -83L2 -65L29 -77L24 -59L68 -61Q59 -32 36 -26L49 -16L15 -21L3 12L-3 -7Z',D,2)
 p('-91 -10L-47 -9L-73 -37L-29 -30L-40 -55L-16 -44L-9 -67L-4 -50L19 -67L8 -49L52 -56Q-35 -13 -51 -10L-69 -7Z','#333552')
 p('65 -61L46 -41L52 -52L21 -47Z','#ff9254')
 p('-4 -42L-40 -10L-12 -23L-24 -1L16 -42Z','#555578')
 for j in range(3):
  g(9-19*j,-35,1,9*sin(t*6+j))
  p('-7 0L16 -12Q11 24 -17 53Q1 17 -7 0Z');end()
 e(-27,12,10,'#da6951',14,2);l('-32 11q7 -12 9 6',2,'#72333a')
 g(-27,24,1,17+15*sin(t*6));e(0,1,3,W);p('-2 4L3 4L1 25L-3 19Z','#63ede3',1);end()
def blade(t,grip=1):
 p('20 -7Q213 -12 326 -39Q313 -21 274 -16Q166 4 20 8Z','#9debf7',2)
 p('31 1Q251 -12 321 -36Q294 -10 31 7Z','white')
 l('-76 0H25',18);l('-75 0H26',12,'#743249')
 for i in range(9):p(f'{-72+i*10} 0l4 -6l5 6l-5 6Z','#fea75b')
 e(23,0,7,D,31);e(25,0,4,'#ffb24c',28);e(26,0,2,'#8c2930',19)
 p('-56 19Q-43 -13 -15 -15Q13 -12 9 13L-9 24L-44 33Z','#67293c',2)
 for i in range(4):
  g(4-11*i,-6-3*sin(i),1,-10-(1-grip)*(15+i*9))
  l('0 7V-4',13);l('0 7V-4',10,'#c45542');l('1 -7h2',2,'#ffd48d');end()
 l('6 10Q-5 4 -11 10',10);l('6 10Q-5 4 -11 10',7,'#f48c58')
def ronin(t,run=0,strike=0):
 a=run*sin(t*11)
 g(0,0,1,0,1,.43);e(-58,334,172,D,14);end()
 for s in [-1,1]:
  v=s*a
  hip=-60+22*s-32*run
  x=-55+73*s*(1-run)+run*(-27+129*v)
  y=320-run*(42+44*s*cos(t*11)+28*v*v)
  dx=x-hip;dy=y-163
  bend=sqrt(max(0,102**2-(dx*dx+dy*dy)/4))/hypot(dx,dy)
  kx=hip+dx*.5+dy*bend;ky=163+dy*.5-dx*bend
  d=f'{hip} 163L{kx} {ky}L{x} {y}'
  l(d,45);l(d,36,'#21203b' if s<0 else '#353351')
  g(x,y,1,run*(18-27*v))
  p('-21 -20H16Q20 0 44 2Q61 18 41 19H-24Z',D)
  l('-18 13L41 13',3,'#97716c');end()
  l(f'{kx-12} {ky}l15 -4',4,'#936675')
 g(0,0,1,run*18+strike*.04)
 g(6,78,1,27*a-19*run+12*sin(t*3)+strike*.48+(-52*ease((t-4.9)/.8) if t>=4.9 else 0));g(-6,-78)
 l('6 78Q-68 142 -159 119',36);l('6 78Q-68 142 -159 119',28,'#272945')
 e(-163,119,17,'#642f46',15,4);end();end()
 p('-52 39Q-103 52 -94 107L-77 166L-119 266Q-10 280 40 219L25 164Q78 66 4 44Z','#202543',4)
 for j in range(4):
  g(-32,85+j*19,1,6)
  p('-52 -10Q-4 7 68 -4L63 11Q8 21 -53 6Z','#393958',3);l('-46 3Q9 17 59 8',2,'#db905d');end()
 l('-83 164Q-11 185 31 166',17);l('-81 162Q-14 181 28 164',6,'#ffaf57')
 w=sin(t*8)*31;v=sin(t*8-2)*45
 p(f'-29 57C-144 {5+w} -200 {88+v} -364 {21+w}Q-272 {130+v} -167 83T-29 90Z','#ba193a',3)
 p(f'-44 60Q-84 {23+w} -193 66T-317 {52+v}Q-192 100 -153 64T-44 74Z','#ff5639')
 g(0,3*sin(t*5),1,2*cos(t*6)-strike*.11);face(t);end()
 p('-84 36Q-25 54 20 49L31 68Q-12 101 -94 65Z','#cc203b',3)
 p('-79 42Q-23 65 21 52L6 62L-32 67L-21 62Z','#ff6a36')
 g(-45,85,1,-26*a+strike)
 l('0 0Q-36 74 7 77L84 42',40);l('0 0Q-36 74 7 77L84 42',32,'#363653')
 for j in range(3):
  g(0,j*14,1,-15);p('-44 -4Q3 -35 32 -11L26 3L-46 13Z','#542543',3);l('-40 9L25 0',2,'#fe9557');end()
 g(89,40,.89,-27);blade(t);end();end();end()
def alien(t):
 g(0,13*sin(5*t),1,6*sin(t*3))
 for s in [-1,1]:
  g(0,0,s,0,1)
  for j in range(3):
   u=sin(t*5+2*j+s)*47
   d=f'{37+j*16} 35C{71+u} 146 {144+u} {63+j*36} {136+j*31} {200+u}'
   l(d,24-j*4);l(d,15-j*4,'#22415a');l(d,2,A)
  p('22 -34Q112 -60 119 -167Q151 -40 58 9Z','#293457',4)
  p('60 -33Q118 -81 119 -158Q126 -49 60 -33Z',A)
  end()
 p('0 -104C148 -77 91 47 0 109C-102 48 -126 -79 0 -104Z',D,4)
 for s in [-1,1]:
  g(0,0,s,0,1)
  p('3 -97Q94 -81 87 -28L63 16L82 10L50 59L51 32L9 70L39 -6Z','#a3ced1')
  p('9 -89L68 -35L40 -50L53 -17L29 -35Z','#fff8cb')
  p('6 18L87 -39Q68 31 6 18Z');p('14 13L78 -27Q52 17 14 13Z',A)
  e(47,-4,4,D,9);e(47,0,47,'url(#glow)',23)
  p('4 42L23 36L5 90Z','#528498');end()
 e(0,-33,16,'#532148',35,3);e(0,-32,9,A,26);e(0,-32,4,D,21)
 end()
def camera(t):
 if t<1.55:return 246*t+176*curve(t/1.55),665-132*curve(t/1.55),3
 if t<2.2:return 696+58*curve((t-1.55)/.65),570,10
 if t<3.15:return 110*curve((t-2.2)/.95),690,4
 if t<3.9:return 649+33*curve((t-3.15)/.75),688,12
 if t<4.9:return 130*curve(t-3.9),650,4
 return 150+65*curve((t-4.9)/1.1),670,3
zoom=1.0
def actors(t):
 start()
 if t<1.55:
  v=curve(t/1.55)
  g(192+124*v,393-9*cos(t*22)-62*v,.87*(2.32*zoom)**v,-9);ronin(t,1);end()
  x=750-2.11*(246*t+176*curve(t/1.55))
  if x>-180: p(f'{x} 0h118l-105 960h-92Z',D)
 elif t<2.2:
  v=curve((t-1.55)/.65)
  g(419-210*v,513-70*v,3.9*1.3**v,-42+29*v)
  l('-230 78L-39 18',64);l('-230 78L-39 18',54,'#3f395e')
  blade(t,v);e(31,-12,76*max(.01,sin(pi*v)),'url(#glow)');end()
 elif t<3.15:
  v=curve((t-2.2)/.95)
  g(362-68*v,354-41*v,.78*1.44**v);alien(t);end()
  g(203-174*v,575+72*v,2.7-.55*v,-6)
  p('-175 250Q-133 16 0 14Q117 0 171 215Z','#24213d',4)
  p('-87 -2L-125 -56L-66 -44L-66 -93L-17 -59L26 -118L30 -71L95 -93L79 -37L131 -43L92 -9L110 31L64 18L52 75L-76 63Z')
  p('-98 34Q-20 64 76 34L91 75Q1 126 -115 73Z','#bd1933',3);end()
 elif t<3.9:
  v=curve((t-3.15)/.75)
  g(220-190*v,458+20*v,5.8*(1.74*zoom)**v,-10);face(t,1-v);end()
  e(389-113*v,377,73*v,'url(#fire)')
 elif t<4.9:
  u=t-3.9;v=curve(u);hit=pulso((u-.24)/.31,.56,.36)
  shake=exp(-13*max(0,u-.41))*sin(77*(u-.41)) if u>.49 else 0
  g(270+18*shake,480-10*shake,1.02*1.24**sin(pi*v),-21+38*v+3*shake);g(-270,-480)
  recoil=ease((u-.39)/.36)
  g(401-101*v+320*ease((u-.45)/.61),401-125*recoil,.74,36*recoil);alien(t);end()
  g(12+342*v,475-111*sin(pi*u),.81,6);ronin(t,.65,-63*ease(u/.26)+108*hit);end()
  if .27<u<.86:
   g(211,452,.90,6+123*hit,o=ease((u-.27)/.12)*(1-ease((u-.54)/.32)))
   for j,c in enumerate(['#d51636','#ff5c18','#ffc036',W]):
    g(0,0,1-j*.046)
    p('-442 105Q-90 -445 422 -79Q222 -212 139 -159L208 -156Q19 -150 -95 -77L-42 -82Q-292 -59 -442 105Z',c);end()
   end()
  end();end()
 else:
  v=curve((t-4.9)/1.1)
  g(164+86*v,377+9*v+17*sin(4*pi*(t-4.9))*(1-v),1.8*.55**v,8-11*v);ronin(t,0,39-26*pulso(v)+3*sin(4*t));end()
 if 4.31<t<4.40:
  g(o=.52*(1-(t-4.31)/.09));rect(0,0,540,960,W);end()
 q=random.Random(330)
 for j in range(66):
  x=(q.randrange(900)-t*q.randrange(30,167))%660-60;y=(q.randrange(1100)-t*q.randrange(22,105))%1080-60
  g(x,y,q.uniform(.22,1.35),100*t+j*12)
  p('-6 0Q-2 -6 9 1Q4 4 -6 0Z','#ffb34d' if j%3 else '#ff6747');end()
 if t>4.30:
  u=t-4.30
  for i in range(91):
   g(346,380,1,q.randint(0,360),o=1-ease(u/1.6))
   r=q.uniform(30,570)*sqrt(u)
   p(f'{r} 0l{q.randint(8,91)/(1+10*u)} -4l-7 7Z',A if i%2 else W);end()
 if t>5.76:g(o=ease((t-5.76)/.24));rect(0,0,540,960,D);end()
 return raster()
