from agua import *
def rostro(t,target,jump,wet,feliz):
 chew=wet
 head=p('M-176 -16 Q-191 -176 -141 -155 L-68 -113 Q0 -126 68 -113 L141 -155 Q191 -176 176 -16 Q224 21 190 32 C223 155 -223 155 -190 32 Q-224 21 -176 -16Z',w,8)
 head+=p('M-178 55 C-120 113 120 113 178 55 C149 135 -149 135 -178 55','#e9e7ed',0)
 head+=p('M-25 -109 q-28 -41 17 -12 q-4 -37 29 8',w,5)
 for j in (-1,1):
  z=p('M94 -98 Q154 -159 154 -115 L154 -48Z','#ffa6a0',0)
  z+=el(110,32,34+chew*4,19,'#ffb5ac')+p('M153 17 l55 -14 M160 37 l48 10',s=4)
  z+=p('M95 30 l-4 7 M112 30 l-4 7 M129 30 l-4 7','#f27577',2)
  if wet>.23 or feliz:
   z+=p('M40 13 L86 -1 L45 -15' if wet>.23 else 'M42 1 Q64 -29 89 1',s=9)
  else:
   x=68+j*target*10
   y=6-10*jump
   z+=el(68,3,33,38,w,4)+el(x,y,21+4*jump,24+4*jump,ink)+el(x-7,y-9,7,8,w)+el(x+8,y+5,4,4,w)
  head+=g(z,a=j,b=1)
 head+=p('M-12 10 Q0 4 12 10 Q0 30 -12 10','#fa8593',4)
 if jump>.18 and not feliz or wet>.25:
  head+=el(0,53,19,13+11*jump,ink)+el(0,60,13,6,pink)
 else:head+=p('M-30 27 Q-16 46 0 25 Q16 46 30 27')
 return head
