from kit import *
def phone(w=300,h=560,msgs=('in','out','in','out')):
    s,c=surf(w,h)
    glossy_rect(c,0,0,w,h,w*0.16,*NAVY,edge='#4B5196',hl=0.25)
    sx,sy,sw,sh=w*0.06,h*0.05,w*0.88,h*0.90
    rrect(c,sx,sy,sw,sh,w*0.12); lin(c,0,sy,0,sy+sh,[(0,'#FBFAFF'),(1,'#ECE8FB')]); c.fill()
    rrect(c,w*0.36,h*0.07,w*0.28,h*0.03,h*0.015); c.set_source_rgba(*hexc('#1D2150')); c.fill()
    y=h*0.16
    for m in msgs:
        bw=sw*0.62; bh=h*0.11
        if m=='in':
            x=sx+sw*0.07; rrect(c,x,y,bw,bh,bh*0.4); c.set_source_rgba(*hexc('#DCD6F2')); c.fill()
            col=(0.55,0.52,0.70,1)
        else:
            x=sx+sw*0.93-bw; rrect(c,x,y,bw,bh,bh*0.4); lin(c,x,y,x,y+bh,[(0,PURPLE[0]),(1,PURPLE[1])]); c.fill()
            col=(1,1,1,0.9)
        c.set_source_rgba(*col); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(bh*0.14)
        c.move_to(x+bw*0.14,y+bh*0.38); c.line_to(x+bw*0.86,y+bh*0.38); c.stroke()
        c.move_to(x+bw*0.14,y+bh*0.66); c.line_to(x+bw*0.6,y+bh*0.66); c.stroke()
        y+=bh+h*0.045
    # double tick under last
    c.set_source_rgba(*hexc('#22B455')); c.set_line_width(w*0.022)
    for dx in (0,w*0.045):
        bx=sx+sw*0.72+dx; by=y-h*0.005
        c.move_to(bx,by); c.line_to(bx+w*0.025,by+w*0.025); c.line_to(bx+w*0.07,by-w*0.025); c.stroke()
    return topil(s)
def badge(n='3',r=52,col=PINK):
    s,c=surf(int(r*2+8),int(r*2+8)); circle(c,r+4,r+4,r,*col)
    c.set_source_rgba(1,1,1,1); c.select_font_face('DejaVu Sans',0,1); c.set_font_size(r*1.05)
    e=c.text_extents(n); c.move_to(r+4-e[4]/2-e[0],r+4+e[3]/2-2); c.show_text(n); return topil(s)
def chat_bubble(w=300,h=210,kind='dots',col=PURPLE):
    s,c=surf(w,h+40)
    rrect(c,0,0,w,h,h*0.32); lin(c,0,0,0,h,[(0,col[0]),(1,col[1])]); c.fill()
    c.move_to(w*0.70,h-2); c.line_to(w*0.86,h+36); c.line_to(w*0.84,h-2); c.close_path(); c.set_source_rgba(*hexc(col[1])); c.fill()
    rrect(c,w*0.06,h*0.05,w*0.88,h*0.32,h*0.2); lin(c,0,0,0,h*0.4,[(0,(1,1,1,0.45)),(1,(1,1,1,0))]); c.fill()
    dark = col==LAV
    if kind=='dots':
        for i in range(3):
            c.arc(w*(0.3+0.2*i),h*0.52,h*0.09,0,2*math.pi); c.set_source_rgba(*(hexc('#7C4DFF') if dark else (1,1,1,1))); c.fill()
    else:
        c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(h*0.11); c.set_source_rgba(*(hexc('#B7A8E8') if dark else (1,1,1,0.9)))
        c.move_to(w*0.2,h*0.4); c.line_to(w*0.8,h*0.4); c.stroke(); c.move_to(w*0.2,h*0.66); c.line_to(w*0.6,h*0.66); c.stroke()
    return topil(s)
def icon_tile(kind,size=200,col=PURPLE):
    s,c=surf(size,size)
    glossy_rect(c,0,0,size,size,size*0.24,col[0],col[1],edge=None,hl=0.45)
    c.set_source_rgba(1,1,1,1); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND)
    k=size
    if kind=='send':
        c.move_to(k*0.22,k*0.50); c.line_to(k*0.80,k*0.24); c.line_to(k*0.60,k*0.80); c.line_to(k*0.48,k*0.58); c.close_path(); c.fill()
        c.set_source_rgba(*hexc(col[1])); c.set_line_width(k*0.035); c.move_to(k*0.48,k*0.58); c.line_to(k*0.78,k*0.27); c.stroke()
    if kind=='check':
        c.set_line_width(k*0.11); c.move_to(k*0.28,k*0.52); c.line_to(k*0.44,k*0.68); c.line_to(k*0.74,k*0.34); c.stroke()
    return topil(s)
