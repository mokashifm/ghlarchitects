from kit import *; from content import *
def card(w,h,fn,pad=0.07,bg=('#FFFFFF','#F3EFFD'),r=None,**kw):
    s,c=surf(int(w),int(h)); glossy_rect(c,0,0,w,h,r or min(w,h)*0.09,*bg,edge='#E2DAF8',hl=0.5)
    p=min(w,h)*pad; fn(c,p,p,w-2*p,h-2*p,**kw); return topil(s)
def tile(glyph,size=180,col=PURPLE):
    s,c=surf(size,size); glossy_rect(c,0,0,size,size,size*0.24,col[0],col[1],edge=None,hl=0.45)
    G(c,glyph,size*0.17,size*0.17,size*0.66); return topil(s)
def coin(size=170,glyph='dollar'):
    s,c=surf(size,size); circle(c,size/2,size/2,size*0.47,*GOLD); c.arc(size/2,size/2,size*0.36,0,2*math.pi); c.set_source_rgba(1,1,1,0.35); c.set_line_width(size*0.04); c.stroke()
    G(c,glyph,size*0.2,size*0.2,size*0.6); return topil(s)
def badge_circle(glyph,size=150,col=PINK):
    s,c=surf(size,size); circle(c,size/2,size/2,size*0.47,*col); G(c,glyph,size*0.2,size*0.2,size*0.6); return topil(s)
def medal(size=260):
    s,c=surf(size,int(size*1.25))
    for dx,col in ((-0.16,PURPLE),(0.16,PINK)):
        c.move_to(size*(0.5+dx-0.1),size*0.6); c.line_to(size*(0.5+dx+0.1),size*0.6); c.line_to(size*(0.5+dx+0.12),size*1.2); c.line_to(size*(0.5+dx),size*1.1); c.line_to(size*(0.5+dx-0.12),size*1.2); c.close_path()
        lin(c,0,size*0.6,0,size*1.2,[(0,col[0]),(1,col[1])]); c.fill()
    circle(c,size/2,size*0.45,size*0.4,*GOLD); c.arc(size/2,size*0.45,size*0.3,0,2*math.pi); c.set_source_rgba(1,1,1,0.4); c.set_line_width(size*0.03); c.stroke()
    G(c,'star',size*0.25,size*0.2,size*0.5); return topil(s)
def chatb(w=300,h=200,kind='dots',col=PURPLE):
    from props import chat_bubble; return chat_bubble(w,h,kind,col)
def phone_with(fn,w=300,h=560):
    s,c=surf(w,h); glossy_rect(c,0,0,w,h,w*0.16,*NAVY,edge='#4B5196',hl=0.25)
    sx,sy,sw,sh=w*0.06,h*0.05,w*0.88,h*0.90
    rrect(c,sx,sy,sw,sh,w*0.12); lin(c,0,sy,0,sy+sh,[(0,'#FBFAFF'),(1,'#ECE8FB')]); c.fill()
    c.save(); rrect(c,sx,sy,sw,sh,w*0.12); c.clip(); fn(c,sx,sy,sw,sh); c.restore()
    rrect(c,w*0.36,h*0.07,w*0.28,h*0.03,h*0.015); c.set_source_rgba(*hexc('#1D2150')); c.fill(); return topil(s)
def screen(fn,W=1120,H=880,**kw):
    s,c=surf(W,H); c.set_source_rgba(1,1,1,1); c.paint()
    c.rectangle(0,0,W*0.2,H); lin(c,0,0,0,H,[(0,'#1F2547'),(1,'#151A36')]); c.fill()
    # brand mark
    for i,(col,hh) in enumerate((('#FF8A3D',.05),('#FF4F8B',.08),('#8B5CF6',.11))):
        rrect(c,W*0.05+i*W*0.03,H*0.13-H*hh,W*0.022,H*hh,W*0.011) if i else c.arc(W*0.061,H*0.115,W*0.012,0,2*math.pi)
        c.set_source_rgba(*hexc(col)); c.fill()
    for i in range(8):
        yy=H*(0.22+i*0.085); 
        if i==1: rrect(c,W*0.02,yy-H*0.02,W*0.16,H*0.065,H*0.015); c.set_source_rgba(*hexc('#3D5BD9')); c.fill()
        rrect(c,W*0.04,yy,W*0.025,W*0.025,W*0.006); c.set_source_rgba(1,1,1,0.75); c.fill(); bar(c,W*0.08,yy+W*0.006,W*0.07,H*0.016,'#AEB6E3')
    for i in range(2): dot(c,W*(0.88+i*0.05),H*0.07,H*0.025,'#E4DFF7')
    bar(c,W*0.25,H*0.06,W*0.25,H*0.03,INK)
    fn(c,W*0.25,H*0.15,W*0.70,H*0.78,**kw); return topil(s)
