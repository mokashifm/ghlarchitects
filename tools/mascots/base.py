from PIL import Image
import numpy as np, colorsys
def navy_wave():
    im=Image.open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'bases','8b7d5846-image.png')).convert('RGBA')
    a=np.array(im).astype(np.float32)/255
    r,g,b,al=a[...,0],a[...,1],a[...,2],a[...,3]
    mx=np.max(a[...,:3],axis=2); mn=np.min(a[...,:3],axis=2); s=(mx-mn)/(mx+1e-6)
    # hue
    h=np.zeros_like(mx); d=mx-mn+1e-6
    h=np.where(mx==r,((g-b)/d)%6,np.where(mx==g,(b-r)/d+2,(r-g)/d+4))*60
    H,W=mx.shape; yy,xx=np.mgrid[0:H,0:W]
    mask=(h>225)&(h<315)&(s>0.18)&(yy>640)
    logo=(xx>715)&(xx<838)&(yy>930)&(yy<1024)
    mask&=~(logo&(mx>0.62))
    # map luminance to navy ramp
    lum=0.3*r+0.59*g+0.11*b
    t=np.clip(lum/0.55,0,1)
    navy_d=np.array([0.07,0.08,0.20]); navy_l=np.array([0.20,0.22,0.45])
    newc=navy_d[None,None,:]*(1-t[...,None])+navy_l[None,None,:]*t[...,None]
    out=a.copy(); out[...,:3]=np.where(mask[...,None],newc,a[...,:3])
    return Image.fromarray((out*255).astype(np.uint8),'RGBA')
if __name__=='__main__':
    navy_wave().save('/tmp/navy_wave.png')
