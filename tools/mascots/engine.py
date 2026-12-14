from kit import *; from objects import *; from base import navy_wave
import numpy as np
from PIL import ImageDraw
import os; U=os.path.join(os.path.dirname(os.path.abspath(__file__)),'bases')+'/'
def ld(n): return Image.open(U+n+'-image.png').convert('RGBA')
def furmask(img,box=None):
    a=np.array(img).astype(np.float32)/255; r,g,b,al=a[...,0],a[...,1],a[...,2],a[...,3]
    mx=a[...,:3].max(2); mn=a[...,:3].min(2); s=(mx-mn)/(mx+1e-6)
    m=(r>g)&(g>b)&(s>0.25)&(r>0.45)&(al>0.05)
    if box:
        bm=np.zeros_like(m); x0,y0,x1,y1=box; bm[y0:y1,x0:x1]=True; m&=bm
    M=Image.fromarray((m*255).astype(np.uint8)).filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(1.2))
    return M
BASES={}
def base(name):
    if name in BASES: return BASES[name]
    if name=='wave': im=navy_wave()
    elif name=='wavep': im=ld('8b7d5846')
    elif name=='painter': im=ld('409ecf98')
    elif name=='mail': im=ld('630a7889')
    elif name=='laptop': im=ld('66b25a74')
    elif name=='headset': im=headset_clean()
    BASES[name]=im; return im
def headset_clean():
    im=ld('c02357c1'); W,H=im.size
    keep=Image.new('L',(W,H),0); d=ImageDraw.Draw(keep)
    d.polygon([(400,30),(1262,30),(1262,520),(1112,520),(1112,760),(1000,790),(980,1254),(370,1254),(330,1060),(250,860),(178,850),(184,645),(330,645),(330,405),(402,405),(402,352)],fill=255)
    a=np.array(im); k=np.array(keep)>0; a[...,3]=np.where(k,a[...,3],0); return Image.fromarray(a,'RGBA')
def warp_screen(lap,scr,quad=((163,270),(717,322),(720,701),(171,713))):
    W,H=lap.size; sw,sh=scr.size
    # coefficients mapping output->input
    import numpy.linalg as LA
    src=[(0,0),(sw,0),(sw,sh),(0,sh)]; A=[];B=[]
    for (x,y),(u,v) in zip(quad,src):
        A.append([x,y,1,0,0,0,-u*x,-u*y]); B.append(u); A.append([0,0,0,x,y,1,-v*x,-v*y]); B.append(v)
    co=LA.solve(np.array(A),np.array(B))
    warped=scr.convert('RGBA').transform((W,H),Image.PERSPECTIVE,tuple(co),Image.BICUBIC)
    m=Image.new('L',(W,H),0); ImageDraw.Draw(m).polygon(quad,fill=255)
    fur=furmask(lap,(690,250,800,760)); m=ImageChops.subtract(m,fur)
    out=lap.copy(); out.paste(warped,(0,0),m); return out
def scene(basename,items=(),board=None,screenfn=None,sparks_=(),out=None,wide=False,furtop=()):
    b=base(basename)
    if basename=='laptop':
        W,H=1900,1300; ox,oy=150,150
        if screenfn: b=warp_screen(b,screen(screenfn))
    else:
        W,H=1640,(1800 if board else 1340); ox,oy=190,60
    cv=Image.new('RGBA',(W,H),(0,0,0,0)); s,c=surf(W,H)
    for it in items:
        if it[-1]=='back': place(cv,*it[:-1])
    cv.alpha_composite(b,(ox,oy))
    if board:
        fn,bw,bh=board; bimg=card(bw,bh,fn)
        place(cv,bimg,ox+640,oy+1150+bh/2-20)
        paw=Image.new('RGBA',b.size,(0,0,0,0)); pm=furmask(b,(600,1080,960,1254)); paw.paste(b,(0,0),pm)
        cv.alpha_composite(paw,(ox,oy))
    for it in items:
        if it[-1]!='back': place(cv,*it[:-1] if it[-1]=='front' else it)
    for bx in furtop:
        fl=Image.new('RGBA',b.size,(0,0,0,0)); fl.paste(b,(0,0),furmask(b,bx)); cv.alpha_composite(fl,(ox,oy))
    for sp in sparks_: sparks(c,*sp)
    cv.alpha_composite(topil(s))
    bb=cv.split()[3].getbbox(); cv=cv.crop(bb)
    w=900; cv=cv.resize((w,int(cv.height*w/cv.width)),Image.LANCZOS)
    if out: cv.save(out+'.png'); cv.save(out+'.webp',quality=88)
    return cv
