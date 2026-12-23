from math import *
ink='#472631'
w='#fffefa'
pink='#ff999c'
def el(x,y,a,b,c,s=0):
 return f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="{c}" stroke="{ink}" stroke-width="{s}"/>'
def p(d,c='none',s=6):
 return f'<path d="{d}" fill="{c}" stroke="{ink}" stroke-width="{s}"/>'
def g(body,x=0,y=0,r=0,a=1,b=None):
 return f'<g transform="translate({x} {y}) rotate({r}) scale({a} {a if b is None else b})">{body}</g>'
def svg(body):
 return f'<svg xmlns="http://www.w3.org/2000/svg" width="864" height="864" viewBox="0 0 600 600" stroke-linecap="round" stroke-linejoin="round">{body}</svg>'
def heart(x,y,a):
 return g(p('M0 22 C-55 -9 -17 -33 0 -13 C17 -33 55 -9 0 22','#ff4464',3),x,y,-12,a)
def bun(n):
 holes=''.join(el(x,y,37,39,'black') for x,y in [(-13,-77),(24,-78),(-53,-70),(-85,-46),(59,-63),(91,-37)][:n*2])
 h='<defs><mask id="bite" maskUnits="userSpaceOnUse" x="-160" y="-120" width="320" height="240"><rect x="-160" y="-120" width="320" height="240" fill="white"/>'+holes+'</mask></defs><g mask="url(#bite)">'
 h+=p('M-110 31 Q-121 84 -73 82 H73 Q121 84 110 31Z','#ef943b')
 h+=p('M-107 19 Q-134 32 -108 51 Q-58 64 83 55 Q134 54 110 18Z','#873b25')
 h+=p('M-107 10 L-53 48 L-11 31 L67 44 L111 15Z','#ffcf34',4)
 h+=p('M-109 -4 Q-138 22 -91 23 L94 23 Q138 18 103 -4Z','#ed3f26',4)
 h+=p('M-109 -23 Q-150 18 -102 8 Q-84 25 -53 7 Q-19 27 6 7 Q34 27 61 5 Q90 27 102 7 Q141 15 111 -21Z','#84c939',5)
 h+=p('M-118 -20 C-113 -106 112 -106 118 -20 Q121 -4 98 -4 H-98 Q-121 -4 -118 -20Z','#f59436')
 h+=p('M-107 -26 C-90 -86 81 -91 106 -32 Q-15 -11 -107 -26','#ffbd56',0)
 for i in range(11):
  x=i*17-85
  h+=g(el(0,0,5,2.4,'#fff7ca'),x,-61+x*x/350+11*(i%2),sin(i*7)*45)
 return h+'</g>'
