import cairocffi as cairo, math
from PIL import Image, ImageFilter, ImageChops
import numpy as np

def surf(w,h):
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,w,h); return s,cairo.Context(s)
def topil(s):
    w,h=s.get_width(),s.get_height()
    a=np.frombuffer(s.get_data(),np.uint8).reshape(h,w,4).copy()
    # BGRA premultiplied -> RGBA straight
    b,g,r,al=[a[...,i].astype(np.float32) for i in range(4)]
    m=np.maximum(al,1)/255.0
    out=np.dstack([np.clip(r/m,0,255),np.clip(g/m,0,255),np.clip(b/m,0,255),al]).astype(np.uint8)
    return Image.fromarray(out,'RGBA')
def hexc(h,a=1):
    h=h.lstrip('#'); return (int(h[0:2],16)/255,int(h[2:4],16)/255,int(h[4:6],16)/255,a)
def rrect(c,x,y,w,h,r):
    c.new_sub_path(); c.arc(x+w-r,y+r,r,-math.pi/2,0); c.arc(x+w-r,y+h-r,r,0,math.pi/2)
    c.arc(x+r,y+h-r,r,math.pi/2,math.pi); c.arc(x+r,y+r,r,math.pi,1.5*math.pi); c.close_path()
def lin(c,x0,y0,x1,y1,stops):
    g=cairo.LinearGradient(x0,y0,x1,y1)
    for o,col in stops: g.add_color_stop_rgba(o,*hexc(col) if isinstance(col,str) else col)
    c.set_source(g)
def glossy_rect(c,x,y,w,h,r,top,bot,edge=None,hl=0.55):
    rrect(c,x,y,w,h,r); lin(c,x,y,x,y+h,[(0,top),(1,bot)]); c.fill_preserve()
    c.set_line_width(max(2,w*0.012)); c.set_source_rgba(*(hexc(edge) if edge else (1,1,1,0.6))); c.stroke()
    # top highlight
    rrect(c,x+w*0.06,y+h*0.04,w*0.88,h*0.30,r*0.8)
    lin(c,0,y,0,y+h*0.34,[(0,(1,1,1,hl)),(1,(1,1,1,0))]); c.fill()
def circle(c,x,y,r,top,bot,hl=0.5):
    c.arc(x,y,r,0,2*math.pi); lin(c,x,y-r,x,y+r,[(0,top),(1,bot)]); c.fill()
    c.save(); c.translate(x,y-r*0.42); c.scale(1,0.55); c.arc(0,0,r*0.62,0,2*math.pi); c.restore()
    lin(c,0,y-r,0,y-r*0.1,[(0,(1,1,1,hl)),(1,(1,1,1,0))]); c.fill()

def shadowed(img,blur=18,off=(0,16),col=(70,40,140),alpha=0.28):
    w,h=img.size; pad=blur*3+abs(off[1])
    big=Image.new('RGBA',(w+2*pad,h+2*pad),(0,0,0,0))
    a=img.split()[3].point(lambda v:int(v*alpha))
    sh=Image.new('RGBA',big.size,col+(0,)); m=Image.new('L',big.size,0); m.paste(a,(pad+off[0],pad+off[1]))
    m=m.filter(ImageFilter.GaussianBlur(blur)); sh.putalpha(m)
    big.alpha_composite(sh); big.alpha_composite(img,(pad,pad)); return big,pad

def place(canvas,img,cx,cy,angle=0,shadow=True,scale=1.0):
    if scale!=1: img=img.resize((int(img.width*scale),int(img.height*scale)),Image.LANCZOS)
    if angle: img=img.rotate(angle,resample=Image.BICUBIC,expand=True)
    if shadow: img,_=shadowed(img)
    canvas.alpha_composite(img,(int(cx-img.width/2),int(cy-img.height/2)))

def sparks(c,cx,cy,r,ang0,n=3,col='#FFC21A',L=34,W=11):
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(W); c.set_source_rgba(*hexc(col))
    for i in range(n):
        a=math.radians(ang0+i*32)
        c.move_to(cx+math.cos(a)*r,cy+math.sin(a)*r); c.line_to(cx+math.cos(a)*(r+L),cy+math.sin(a)*(r+L)); c.stroke()

PURPLE=('#A47BFF','#6A2FE8'); LAV=('#F4F0FF','#D6CBF6'); NAVY=('#3A3F7A','#1D2150')
PINK=('#FF7AB6','#E8327E'); GOLD=('#FFD84D','#F5A300'); BLUE=('#5AA8FF','#2B63E8'); GREEN=('#5BE08A','#1DB45A')
