from formas import *
def pulse(t,c,d):
 return exp(-((t-c)/d)**2)
def fish(x,y,t,angle,scale):
 a=g(p('M23 0 Q67 -45 56 -9 L52 0 Q70 39 23 4Z','#ff6330',4),0,0,14*sin(t*19))
 a+=p('M-25 -10 Q0 -53 20 -13Z','#ff632b',4)+el(0,0,39,24,'#ff902b',4)
 a+=p('M-33 10 Q-4 10 28 6 Q-2 35 -33 10','#ffda79',0)
 a+=el(-20,-4,9,10,w,2)+el(-23,-4,5,6,ink)+el(-25,-6,1.7,2,w)
 a+=p('M-36 5 q7 6 12 0',s=2.6)+g(p('M0 0 Q31 -12 19 4 Q12 14 0 0','#ff6538',2.5),2,3,18*sin(t*22))
 a+=el(7,-13,7,2.5,'#ffdd88')
 return g(a,x,y,angle,scale)
def spray(x,y,u,size=1):
 if not 0<u<1.1:return ''
 h=''
 for k in range(24):
  v=u-.016*(k%6)
  if v<0:continue
  b=(310+280*(.5+.5*sin(31*k)))
  dy=v*(570*v-b)
  if dy>0:continue
  dx=v*250*cos(k*7)
  h+=g(el(0,0,5+k%4,11+k%5,'#65dcf9',2)+el(-2,-4,2,4,w),dx,dy,40*cos(k*7))
 return g(h,x,y,0,size)
def wave(t,y,c):
 return p(f'M-20 {y} '+ ' '.join(f'L{x} {y+5*sin(x/26+t*5)}' for x in range(-20,625,5))+' V640 H-20Z',c,0)
