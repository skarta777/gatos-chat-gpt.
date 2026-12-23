"""Render en memoria de SVG generados por los módulos internos."""
import ctypes as ct
import subprocess, json, threading
from collections import deque
from concurrent.futures import ThreadPoolExecutor
from time import perf_counter

def bind(lib, name, result, *args):
    f=getattr(lib,name)
    f.argtypes=args
    f.restype=result
    return f

ptr=ct.c_void_p
num=ct.c_int
c=ct.CDLL('libcairo.so.2')
r=ct.CDLL('librsvg-2.so.2')
load=bind(r,'rsvg_handle_new_from_data',ptr,ct.c_char_p,ct.c_size_t,ptr)
paint=bind(r,'rsvg_handle_render_cairo',num,ptr,ptr)
surface=bind(c,'cairo_image_surface_create',ptr,num,num,num)
context=bind(c,'cairo_create',ptr,ptr)
pixels=bind(c,'cairo_image_surface_get_data',ptr,ptr)
flush=bind(c,'cairo_surface_flush',None,ptr)
release=bind(ct.CDLL('libgobject-2.0.so.0'),'g_object_unref',None,ptr)
destroy=bind(c,'cairo_destroy',None,ptr)
finish=bind(c,'cairo_surface_destroy',None,ptr)

def raster(data):
    h=load(data,len(data),None)
    if not h:
        raise ValueError('SVG inválido')
    s=surface(0,864,864)
    ctx=context(s)
    try:
        if not paint(h,ctx):
            raise ValueError('Render incompleto')
        flush(s)
        return ct.string_at(pixels(s),864*864*4)
    finally:
        release(h)
        destroy(ctx)
        finish(s)

def verify(path,n):
    raw=subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0',
        '-show_entries','stream=width,height,nb_frames,avg_frame_rate','-of','json',str(path)])
    info=json.loads(raw)['streams'][0]
    if (info['width'],info['height'],int(info['nb_frames']),info['avg_frame_rate'])!=(864,864,n,'24/1'):
        raise ValueError(info)
    seq=subprocess.check_output(['ffmpeg','-v','error','-xerror','-i',str(path),
        '-vf','scale=48:48','-pix_fmt','gray','-f','rawvideo','-'])
    size=48**2
    if len(seq)!=size*n:
        raise ValueError('Duración inválida')
    frames=[seq[i:i+size] for i in range(0,len(seq),size)]
    diffs=[sum(abs(x-y) for x,y in zip(a,b))/size for a,b in zip(frames,frames[1:])]
    if any(max(diffs[i:i+11])<0.12 for i in range(len(diffs)-10)):
        raise ValueError('Medio segundo sin movimiento visible')
    return round(max(diffs),2)

def export(frames,path,workers=8):
    start=perf_counter()
    cmd=['ffmpeg','-y','-v','error','-f','rawvideo','-pixel_format','bgra',
         '-video_size','864x864','-framerate','24','-i','-','-c:v','libx264',
         '-preset','veryfast','-threads','4','-pix_fmt','yuv420p','-crf','16',
         '-movflags','+faststart',str(path)]
    ids=set()
    def task(data):
        ids.add(threading.get_ident())
        return raster(data)
    with ThreadPoolExecutor(max_workers=workers) as pool, subprocess.Popen(cmd,stdin=subprocess.PIPE) as proc:
        queue=deque()
        try:
            for frame in frames:
                queue.append(pool.submit(task,frame))
                if len(queue)>=workers*2:
                    proc.stdin.write(queue.popleft().result())
            for item in queue:
                proc.stdin.write(item.result())
        finally:
            proc.stdin.close()
        if proc.wait():
            raise RuntimeError('Error del codificador')
    return {'hilos':len(ids),'video_s':round(perf_counter()-start,4)}
