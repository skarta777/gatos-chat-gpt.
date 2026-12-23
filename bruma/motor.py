from pathlib import Path
import multiprocessing as mp
import ctypes as ct, tempfile, subprocess as sp, json, time, wave, random, math, array
from concurrent.futures import ProcessPoolExecutor
from . import arte
FPS=48
def init(path,zoom=1.0):
 arte.zoom=zoom
 global shader
 shader=ct.CDLL(str(path)).compose
 shader.argtypes=[ct.c_void_p]*3+[ct.c_int]*2
 shader.restype=None
def frame(i):
 t=i/FPS
 x,h,r=arte.camera(t)
 bg=ct.create_string_buffer(arte.forest(t,x,h))
 fg=ct.create_string_buffer(arte.actors(t))
 shader(bg,fg,ct.create_string_buffer(len(bg)),r,i)
 return fg.raw[:-1]
def sound(path):
 sr=44100
 mix=[0.]*int(6*sr)
 rng=random.Random(44)
 def hit(t,d,f,f2,vol,noise=0):
  low=0
  for j in range(min(int(sr*d),len(mix)-int(t*sr))):
   x=j/sr;u=x/d
   if noise:
    low+=noise*(rng.uniform(-1,1)-low);s=low
   else:s=math.sin(2*math.pi*x*(f+.5*(f2-f)*u))
   mix[int(t*sr)+j]+=vol*s*min(1,x*128)*math.exp(-4*u)
 for t in [0,1.55,2.2,3.15,4.31]:
  hit(t,1.7,108,46,.25);hit(t,2,146,145,.095)
 for j in range(5):
  hit(.14+.286*j,.18,137,43,.2);hit(.14+.286*j,.22,0,0,.41,.23)
 for f in [798,1195,1597]:hit(1.94,1.83,f,f-12,.085)
 hit(2.31,1.1,95,37,.24);hit(3.96,.52,0,0,.34,.16)
 hit(4.29,.46,1530,71,.13);hit(4.30,1.6,0,0,1.12,.21)
 hit(4.31,1.5,123,29,.53);hit(4.35,1.5,1318,1318,.12)
 with wave.open(str(path),'wb') as w:
  w.setparams((1,2,sr,0,'NONE',''))
  w.writeframes(array.array('h',(int(31000*math.tanh(s)*min(1,(len(mix)-j)/9000)) for j,s in enumerate(mix))).tobytes())
def run(plan,workers=8):
 zoom=plan.get('acercamiento',1.0)
 if type(zoom) not in (float,int) or not .9<=zoom<=1.18:raise ValueError('Acercamiento fuera de rango')
 start=time.perf_counter()
 out=Path(tempfile.mkdtemp(prefix='lote-',dir='.'))
 video=out/'video.mp4'
 with tempfile.TemporaryDirectory() as tmp:
  so=Path(tmp)/'luz.so';wav=Path(tmp)/'audio.wav'
  sp.run(['g++','-std=c++17','-O3','-fPIC','-shared',str(Path(__file__).with_name('luz.cpp')),'-o',str(so)],check=True)
  sound(wav)
  with ProcessPoolExecutor(mp_context=mp.get_context("spawn"),max_workers=min(workers,8),initializer=init,initargs=(so,zoom)) as pool, sp.Popen(['ffmpeg','-v','error','-f','rawvideo','-pix_fmt','bgra','-s','720x1280','-r',str(FPS),'-i','-','-i',str(wav),'-c:v','libx264','-threads','3','-crf','16','-preset','veryfast','-pix_fmt','yuv420p','-movflags','faststart','-c:a','aac',str(video)],stdin=sp.PIPE) as proc:
   for j in range(0,FPS*6,16):
    for raw in pool.map(frame,range(j,j+16)):proc.stdin.write(raw)
   proc.stdin.close()
   if proc.wait():raise RuntimeError('FFmpeg')
 info=json.loads(sp.check_output(['ffprobe','-v','error','-count_frames','-show_entries','stream=codec_type,width,height,r_frame_rate,nb_read_frames','-of','json',video]))
 v,a=info['streams']
 if (v['width'],v['height'],v['r_frame_rate'],int(v['nb_read_frames']),a['codec_type'])!=(720,1280,f'{FPS}/1',6*FPS,'audio'):raise ValueError(info)
 preview=sp.check_output(['ffmpeg','-v','error','-i',str(video),'-vf','fps=8,scale=54:96','-pix_fmt','gray','-f','rawvideo','-'])
 samples=[preview[i:i+5184] for i in range(0,len(preview),5184)]
 changes=[sum(abs(x-y) for x,y in zip(u,v))/5184 for u,v in zip(samples,samples[1:])]
 if len(samples)!=48 or sum(c>1 for c in changes)<34:raise ValueError('Revisar movimiento')
 info['intervalos_activos']=sum(c>1 for c in changes)
 info['plan']=plan
 sp.run(['ffmpeg','-v','error','-i',str(video),'-vf','fps=2,scale=180:320,tile=4x3','-frames:v','1',str(out/'planos.jpg')],check=True)
 info['total_s']=round(time.perf_counter()-start,2)
 (out/'informe.json').write_text(json.dumps(info,indent=2))
 print(out,info)
 return out
if __name__=='__main__':run({'escena':'bruma'})
