from ctypes import *
import sys,glob,os,time
def fun(lib,n,out,*args):
 f=getattr(CDLL(lib),n);f.argtypes=args;f.restype=out;return f
v=c_void_p
i=c_int
c='libcairo.so.2'
new=fun('librsvg-2.so.2','rsvg_handle_new_from_file',v,c_char_p,v)
render=fun('librsvg-2.so.2','rsvg_handle_render_cairo',i,v,v)
surf=fun(c,'cairo_image_surface_create',v,i,i,i)
context=fun(c,'cairo_create',v,v)
save=fun(c,'cairo_surface_write_to_png',i,v,c_char_p)
free=fun('libgobject-2.0.so.0','g_object_unref',None,v)
destroy=fun(c,'cairo_destroy',None,v)
finish=fun(c,'cairo_surface_destroy',None,v)
load=fun('librsvg-2.so.2','rsvg_handle_new_from_data',v,c_char_p,c_size_t,v)
data=fun(c,'cairo_image_surface_get_data',v,v)
def image(body):
 raw=('<svg xmlns="http://www.w3.org/2000/svg" width="720" height="1280" viewBox="0 0 540 960" stroke-linejoin="round" stroke-linecap="round">'+body+'</svg>').encode()
 s=surf(0,720,1280);ctx=context(s);h=load(raw,len(raw),None)
 assert h and render(h,ctx)
 b=string_at(data(s),720*1280*4);free(h);destroy(ctx);finish(s)
 return b
