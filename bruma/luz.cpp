#include <algorithm>
#include <cmath>
#include <cstdint>
using namespace std;
// Premultiplied Cairo layers. Two separable box passes for optical softness.
extern "C" void compose(unsigned char *bg,unsigned char *fg,unsigned char *tmp,int R,int seed){
 constexpr int W=720,H=1280;
 for(int round=0;round<2;round++)for(int axis=0;axis<2;axis++){
  int n=axis?H:W, m=axis?W:H, stride=axis?4:W*4, step=axis?W*4:4;
  auto src=axis?tmp:bg;auto dst=axis?bg:tmp;
  for(int j=0;j<m;j++)for(int c=0;c<3;c++){
   int k=j*stride+c,sum=0;
   for(int a=-R;a<=R;a++)sum+=src[k+max(0,a)*step];
   for(int i=0;i<n;i++){
    dst[k+i*step]=sum/(2*R+1);
    sum+=src[k+min(n-1,i+R+1)*step]-src[k+max(0,i-R)*step];
   }
  }
 }
 uint32_t z=seed+145;
 for(int i=0;i<W*H;i++){
  float x=(i%W-360)/360.f,y=(i/W-640)/640.f;
  float v=1.045f-.097f*(x*x+y*y);
  z=z*1664525u+1013904223u;int noise=int(z>>28)-7;
  for(int c=0;c<3;c++){
   int k=i*4+c;
   fg[k]=clamp(int((fg[k]+bg[k]*(255-fg[4*i+3])/255.f)*v)+noise/2,0,255);
  }
  fg[i*4+3]=255;
 }
}
