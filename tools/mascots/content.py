from kit import *; from glyph import G
INK='#2A2D5C'; MUTE='#C9C2EA'; MUTE2='#E4DFF7'; PUR='#7C4DFF'
def bar(c,x,y,w,h,col=MUTE):
    rrect(c,x,y,w,h,h/2); c.set_source_rgba(*hexc(col)); c.fill()
def pill_grad(c,x,y,w,h,col=PURPLE,r=None):
    rrect(c,x,y,w,h,r if r is not None else h/2); lin(c,x,y,x,y+h,[(0,col[0]),(1,col[1])]); c.fill()
def dot(c,x,y,r,col):
    c.arc(x,y,r,0,2*math.pi); c.set_source_rgba(*(hexc(col) if isinstance(col,str) else col)); c.fill()
def tilei(c,x,y,s,glyph,col=PURPLE):
    pill_grad(c,x,y,s,s,col,r=s*0.26); G(c,glyph,x+s*.14,y+s*.14,s*.72)

# ---------- content painters: f(c,x,y,w,h) ----------
def workflow(c,x,y,w,h):
    nodes=[(0.5,0.12,'bolt',GOLD),(0.5,0.42,'clock',PURPLE),(0.22,0.76,'mail',BLUE),(0.78,0.76,'send',PINK)]
    c.set_line_width(w*0.012); c.set_source_rgba(*hexc('#B9AEE6'))
    def P(n): return x+n[0]*w, y+n[1]*h
    for a,b in ((0,1),(1,2),(1,3)):
        (x0,y0),(x1,y1)=P(nodes[a]),P(nodes[b]); c.move_to(x0,y0); c.curve_to(x0,(y0+y1)/2,x1,(y0+y1)/2,x1,y1); c.stroke()
    for n in nodes:
        cx,cy=P(n); nw,nh=w*0.40,h*0.17
        rrect(c,cx-nw/2,cy-nh/2,nw,nh,nh*0.3); lin(c,0,cy-nh/2,0,cy+nh/2,[(0,'#FFFFFF'),(1,'#F1EDFC')]); c.fill_preserve()
        c.set_source_rgba(*hexc('#D9D1F5')); c.set_line_width(2); c.stroke()
        s=nh*0.66; tilei(c,cx-nw/2+nh*0.17,cy-s/2,s,n[2],n[3])
        bar(c,cx-nw/2+nh*0.17+s+nh*0.2,cy-nh*0.16,nw*0.44,nh*0.12,'#8F86B8'); bar(c,cx-nw/2+nh*0.17+s+nh*0.2,cy+nh*0.1,nw*0.3,nh*0.1,MUTE)
def chatwin(c,x,y,w,h,bot=True):
    # header
    rrect(c,x,y,w,h*0.16,h*0.06); lin(c,x,y,x,y+h*0.16,[(0,PURPLE[0]),(1,PURPLE[1])]); c.fill()
    c.rectangle(x,y+h*0.1,w,h*0.06); c.fill()
    dot(c,x+w*0.1,y+h*0.08,h*0.045,(1,1,1,1)); G(c,'robot',x+w*0.1-h*0.035,y+h*0.045,h*0.07,col=hexc(PUR))
    bar(c,x+w*0.18,y+h*0.065,w*0.3,h*0.03,'#FFFFFF')
    yy=y+h*0.24
    for side,ln in (('l',0.6),('r',0.5),('l',0.66),('r',0.42)):
        bh=h*0.12; bw=w*ln
        if side=='l':
            dot(c,x+w*0.08,yy+bh/2,h*0.04,PUR); G(c,'robot',x+w*0.08-h*0.03,yy+bh/2-h*0.03,h*0.06)
            rrect(c,x+w*0.15,yy,bw,bh,bh*0.4); c.set_source_rgba(*hexc(MUTE2)); c.fill(); bar(c,x+w*0.19,yy+bh*0.4,bw*0.7,bh*0.18,'#A79DD6')
        else:
            pill_grad(c,x+w*0.94-bw,yy,bw,bh,PURPLE,r=bh*0.4); bar(c,x+w*0.94-bw+w*0.04,yy+bh*0.4,bw*0.7,bh*0.18,'#FFFFFF')
        yy+=bh+h*0.05
def callscreen(c,x,y,w,h):
    lin(c,x,y,x,y+h,[(0,'#3B2A8F'),(1,'#5B2BD9')]); rrect(c,x,y,w,h,w*0.1); c.fill()
    dot(c,x+w/2,y+h*0.25,w*0.17,(1,1,1,0.95)); G(c,'robot',x+w/2-w*0.11,y+h*0.25-w*0.11,w*0.22,col=hexc(PUR))
    bar(c,x+w*0.3,y+h*0.40,w*0.4,h*0.03,'#FFFFFF'); bar(c,x+w*0.38,y+h*0.45,w*0.24,h*0.022,'#B9A8F5')
    import random; random.seed(3)
    n=13
    for i in range(n):
        bh=h*(0.03+0.10*abs(math.sin(i*1.3)))
        bx=x+w*0.14+i*(w*0.72/n); rrect(c,bx,y+h*0.58-bh/2,w*0.03,bh,w*0.015); c.set_source_rgba(1,1,1,0.9); c.fill()
    for (cx,col,gl) in ((0.3,RED2,'phone'),(0.7,GREEN,'phone')):
        dot(c,x+w*cx,y+h*0.83,w*0.1,hexc(col[1])); G(c,gl,x+w*cx-w*0.065,y+h*0.83-w*0.065,w*0.13)
def postcard(c,x,y,w,h,col=('#FFB36B','#FF6A8A')):
    dot(c,x+w*0.1,y+h*0.08,h*0.045,PUR); bar(c,x+w*0.18,y+h*0.06,w*0.3,h*0.03,'#8F86B8')
    rrect(c,x+w*0.05,y+h*0.16,w*0.9,h*0.58,h*0.05); lin(c,x,y+h*0.16,x+w,y+h*0.74,[(0,col[0]),(1,col[1])]); c.fill()
    dot(c,x+w*0.72,y+h*0.32,h*0.07,(1,1,1,0.8))
    c.move_to(x+w*0.05,y+h*0.74); c.line_to(x+w*0.35,y+h*0.44); c.line_to(x+w*0.55,y+h*0.62); c.line_to(x+w*0.7,y+h*0.5); c.line_to(x+w*0.95,y+h*0.74); c.close_path(); c.set_source_rgba(1,1,1,0.45); c.fill()
    G(c,'heart',x+w*0.06,y+h*0.79,h*0.13,col=hexc('#FF4F8B')); bar(c,x+w*0.2,y+h*0.83,w*0.12,h*0.04,MUTE)
    G(c,'mail',x+w*0.4,y+h*0.79,h*0.13,col=hexc('#8F86B8')); bar(c,x+w*0.54,y+h*0.83,w*0.1,h*0.04,MUTE)
def adcard(c,x,y,w,h):
    postcard(c,x,y,w,h*0.8,col=('#6EA8FF','#7C4DFF'))
    pill_grad(c,x+w*0.05,y+h*0.84,w*0.9,h*0.12,('#FF8A3D','#FF6100'),r=h*0.04); bar(c,x+w*0.35,y+h*0.885,w*0.3,h*0.03,'#FFFFFF')
def vvideo(c,x,y,w,h):
    rrect(c,x,y,w,h,w*0.1); lin(c,x,y,x+w,y+h,[(0,'#1B1F4A'),(1,'#4A1D7A')]); c.fill()
    dot(c,x+w/2,y+h*0.42,w*0.16,(1,1,1,0.9)); G(c,'play',x+w/2-w*0.09,y+h*0.42-w*0.09,w*0.18,col=hexc('#5B2BD9'))
    for i,(gl,colr) in enumerate((('heart','#FF4F8B'),('mail','#FFFFFF'),('send','#FFFFFF'))):
        G(c,gl,x+w*0.76,y+h*(0.5+i*0.11),w*0.16,col=hexc(colr))
    bar(c,x+w*0.08,y+h*0.82,w*0.5,h*0.025,'#FFFFFF'); bar(c,x+w*0.08,y+h*0.87,w*0.36,h*0.02,'#A79DD6')
    G(c,'note',x+w*0.08,y+h*0.9,w*0.1,col=hexc('#FFFFFF'))
def calendar_big(c,x,y,w,h,hl=(2,1)):
    rrect(c,x,y,w,h*0.2,h*0.06); lin(c,x,y,x,y+h*0.2,[(0,PURPLE[0]),(1,PURPLE[1])]); c.fill(); c.rectangle(x,y+h*0.12,w,h*0.08); c.fill()
    for i in (0.28,0.72): rrect(c,x+w*i-w*0.03,y-h*0.06,w*0.06,h*0.14,w*0.03); c.set_source_rgba(*hexc('#C9BDF5')); c.fill()
    cols,rows=5,3
    for i in range(cols):
        for j in range(rows):
            cw=w*0.15; ch=h*0.18; cx=x+w*0.06+i*(w*0.18); cy=y+h*0.28+j*(h*0.23)
            rrect(c,cx,cy,cw,ch,ch*0.2)
            if (i,j)==hl: lin(c,cx,cy,cx,cy+ch,[(0,PINK[0]),(1,PINK[1])])
            else: c.set_source_rgba(*hexc(MUTE2))
            c.fill()
    i,j=hl; cx=x+w*0.06+i*(w*0.18); cy=y+h*0.28+j*(h*0.23); G(c,'check',cx+w*0.02,cy+h*0.02,w*0.11)
def pricing(c,x,y,w,h):
    for i,(col,big) in enumerate(((MUTE2,False),(None,True),(MUTE2,False))):
        cw=w*0.3; cx=x+i*(w*0.35); ch=h*(1 if big else 0.86); cy=y+(0 if big else h*0.07)
        rrect(c,cx,cy,cw,ch,cw*0.1)
        if big: lin(c,cx,cy,cx,cy+ch,[(0,PURPLE[0]),(1,PURPLE[1])])
        else: c.set_source_rgba(*hexc('#F3F0FD'))
        c.fill()
        tc='#FFFFFF' if big else '#8F86B8'
        bar(c,cx+cw*0.2,cy+ch*0.12,cw*0.6,ch*0.05,tc)
        c.set_source_rgba(*hexc(tc)); c.select_font_face('DejaVu Sans',0,1); c.set_font_size(cw*0.3); c.move_to(cx+cw*0.3,cy+ch*0.42); c.show_text('$')
        for k in range(3):
            G(c,'check',cx+cw*0.12,cy+ch*(0.52+k*0.12),cw*0.14,col=hexc('#FFFFFF' if big else '#22B455')); bar(c,cx+cw*0.32,cy+ch*(0.56+k*0.12),cw*0.5,ch*0.035,'#E7DDFF' if big else MUTE)
        pill_grad(c,cx+cw*0.15,cy+ch*0.86,cw*0.7,ch*0.08,('#FFFFFF','#EFEAFF') if big else PURPLE)
def checklist(c,x,y,w,h,n=5,done=4):
    for i in range(n):
        yy=y+i*(h/n); s=h/n*0.62
        if i<done: tilei(c,x,yy,s,'check',GREEN)
        else: rrect(c,x,yy,s,s,s*0.26); c.set_source_rgba(*hexc(MUTE2)); c.fill()
        bar(c,x+s*1.4,yy+s*0.28,w*(0.55 if i%2 else 0.7),s*0.22,'#8F86B8' if i<done else MUTE); bar(c,x+s*1.4,yy+s*0.62,w*0.35,s*0.16,MUTE2)
def code(c,x,y,w,h,json=False):
    rrect(c,x,y,w,h,w*0.03); c.set_source_rgba(*hexc('#1E2147')); c.fill()
    for i,colr in enumerate(('#FF5F57','#FEBC2E','#28C840')): dot(c,x+w*(0.05+i*0.04),y+h*0.06,h*0.018,colr)
    rows=[(0,[('#C792EA',.18),('#82AAFF',.3)]),(1,[('#89DDFF',.12),('#C3E88D',.4)]),(1,[('#89DDFF',.16),('#F78C6C',.2)]),(2,[('#82AAFF',.3),('#C3E88D',.2)]),(1,[('#89DDFF',.1),('#FFCB6B',.36)]),(0,[('#C792EA',.12)]),(0,[('#82AAFF',.22),('#89DDFF',.16)]),(1,[('#C3E88D',.44)])]
    for i,(ind,toks) in enumerate(rows):
        xx=x+w*(0.07+ind*0.06); yy=y+h*(0.16+i*0.1)
        for colr,ln in toks: bar(c,xx,yy,w*ln,h*0.035,colr); xx+=w*ln+w*0.025
def code_app(c,x,y,w,h):
    code(c,x,y,w*0.55,h)
    px=x+w*0.6; rrect(c,px,y,w*0.4,h,w*0.03); c.set_source_rgba(*hexc('#F6F3FF')); c.fill()
    pill_grad(c,px+w*0.03,y+h*0.06,w*0.34,h*0.2,('#A47BFF','#FF7AB6'),r=h*0.03)
    for i in range(3): bar(c,px+w*0.04,y+h*(0.34+i*0.08),w*(0.3-i*0.06),h*0.035,MUTE)
    pill_grad(c,px+w*0.04,y+h*0.62,w*0.16,h*0.07,('#FF8A3D','#FF6100'))
    for i in range(2): rrect(c,px+w*(0.03+i*0.18),y+h*0.76,w*0.16,h*0.18,h*0.02); c.set_source_rgba(*hexc(MUTE2)); c.fill()
def serp(c,x,y,w,h):
    rrect(c,x+w*0.05,y,w*0.9,h*0.12,h*0.06); c.set_source_rgba(*hexc('#F3F0FD')); c.fill(); G(c,'search',x+w*0.08,y+h*0.015,h*0.09,col=hexc('#8F86B8')); bar(c,x+w*0.2,y+h*0.05,w*0.4,h*0.025,MUTE)
    for i in range(3):
        yy=y+h*(0.2+i*0.27); hi=(i==0)
        if hi:
            rrect(c,x+w*0.03,yy-h*0.03,w*0.94,h*0.24,h*0.04); lin(c,0,yy,0,yy+h*.24,[(0,'#F0EAFF'),(1,'#E5DCFF')]); c.fill_preserve(); c.set_source_rgba(*hexc('#A47BFF')); c.set_line_width(3); c.stroke()
            tilei(c,x+w*0.8,yy+h*0.015,h*0.14,'hash',GOLD)
        bar(c,x+w*0.07,yy+h*0.01,w*0.5,h*0.04,'#2B63E8' if hi else '#8EA9E8'); bar(c,x+w*0.07,yy+h*0.08,w*0.65,h*0.025,MUTE); bar(c,x+w*0.07,yy+h*0.13,w*0.45,h*0.025,MUTE)
def gauge(c,x,y,w,h):
    cx,cy,r=x+w*0.3,y+h*0.5,min(w,h)*0.3
    c.set_line_width(r*0.28); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.arc(cx,cy,r,math.pi*0.8,math.pi*2.2); c.set_source_rgba(*hexc(MUTE2)); c.stroke()
    g=cairo.LinearGradient(cx-r,cy,cx+r,cy); g.add_color_stop_rgba(0,*hexc('#FF7AB6')); g.add_color_stop_rgba(1,*hexc('#7C4DFF')); c.set_source(g)
    c.arc(cx,cy,r,math.pi*0.8,math.pi*1.85); c.stroke()
    G(c,'check',cx-r*0.4,cy-r*0.45,r*0.8,col=hexc('#22B455'))
    checklist(c,x+w*0.62,y+h*0.12,w*0.36,h*0.76,n=4,done=3)
def logs(c,x,y,w,h):
    for i,(ok) in enumerate((False,False,True,True,True)):
        yy=y+i*(h/5); s=h/5*0.58
        tilei(c,x,yy,s,'check' if ok else 'bug',GREEN if ok else RED2)
        bar(c,x+s*1.4,yy+s*0.3,w*0.6,s*0.22,'#8F86B8'); bar(c,x+s*1.4,yy+s*0.65,w*0.3,s*0.16,MUTE)
def landing(c,x,y,w,h):
    pill_grad(c,x,y,w,h*0.42,('#8E6BFF','#FF7AB6'),r=h*0.04)
    bar(c,x+w*0.07,y+h*0.1,w*0.45,h*0.05,'#FFFFFF'); bar(c,x+w*0.07,y+h*0.19,w*0.32,h*0.03,'#F1E6FF')
    pill_grad(c,x+w*0.07,y+h*0.28,w*0.2,h*0.07,('#FFB04D','#FF6100'))
    dot(c,x+w*0.78,y+h*0.2,h*0.1,(1,1,1,0.7))
    for i in range(3):
        cx=x+i*(w*0.34); rrect(c,cx,y+h*0.5,w*0.3,h*0.46,h*0.03); c.set_source_rgba(*hexc('#F3F0FD')); c.fill()
        tilei(c,cx+w*0.03,y+h*0.55,h*0.12,('dollar','check','star')[i],(GOLD,GREEN,PINK)[i]); bar(c,cx+w*0.03,y+h*0.73,w*0.22,h*0.03,'#8F86B8'); bar(c,cx+w*0.03,y+h*0.8,w*0.16,h*0.03,MUTE)
def dashboard(c,x,y,w,h):
    for i,(col,gl) in enumerate(((BLUE,'users'),(PURPLE,'calendar'),(GREEN,'dollar'))):
        cx=x+i*(w*0.34); rrect(c,cx,y,w*0.31,h*0.3,h*0.04); c.set_source_rgba(*hexc('#F6F3FF')); c.fill()
        tilei(c,cx+w*0.02,y+h*0.04,h*0.1,gl,col); bar(c,cx+w*0.02,y+h*0.18,w*0.16,h*0.05,INK); bar(c,cx+w*0.02,y+h*0.25,w*0.1,h*0.025,'#22B455')
    rrect(c,x,y+h*0.36,w,h*0.62,h*0.04); c.set_source_rgba(*hexc('#F6F3FF')); c.fill()
    for i in range(10):
        bh=h*(0.12+0.035*i+0.04*math.sin(i)); bx=x+w*(0.05+i*0.092)
        rrect(c,bx,y+h*0.93-bh,w*0.06,bh,w*0.012); lin(c,0,y+h*0.93-bh,0,y+h*0.93,[(0,'#7FB2FF'),(1,'#4B7BEF')]); c.fill()
def pipeline(c,x,y,w,h):
    for i,col in enumerate((BLUE,PURPLE,GOLD,GREEN)):
        cx=x+i*(w*0.255); rrect(c,cx,y,w*0.23,h,h*0.04); c.set_source_rgba(*hexc('#F6F3FF')); c.fill()
        pill_grad(c,cx+w*0.02,y+h*0.04,w*0.19,h*0.07,col)
        for k in range(3-(i%2)):
            rrect(c,cx+w*0.015,y+h*(0.16+k*0.24),w*0.2,h*0.2,h*0.03); c.set_source_rgba(1,1,1,1); c.fill()
            bar(c,cx+w*0.03,y+h*(0.21+k*0.24),w*0.13,h*0.03,'#8F86B8'); bar(c,cx+w*0.03,y+h*(0.27+k*0.24),w*0.09,h*0.025,MUTE)
def accounts(c,x,y,w,h):
    cx,cy=x+w*0.5,y+h*0.5
    pts=[(0.15,0.2),(0.85,0.2),(0.15,0.8),(0.85,0.8)]
    c.set_line_width(w*0.01); c.set_source_rgba(*hexc('#B9AEE6')); c.set_dash([w*0.02,w*0.015])
    for px,py in pts: c.move_to(cx,cy); c.line_to(x+px*w,y+py*h); c.stroke()
    c.set_dash([])
    tilei(c,cx-h*0.15,cy-h*0.15,h*0.3,'layers',PURPLE)
    for (px,py),col in zip(pts,(BLUE,PINK,GOLD,GREEN)):
        s=h*0.22; tilei(c,x+px*w-s/2,y+py*h-s/2,s,'store',col)
def profile(c,x,y,w,h):
    dot(c,x+w*0.2,y+h*0.3,h*0.18,hexc('#EDE6FF')); G(c,'user',x+w*0.2-h*0.13,y+h*0.3-h*0.14,h*0.26,col=hexc('#8F6BFF'))
    bar(c,x+w*0.4,y+h*0.2,w*0.4,h*0.07,INK); bar(c,x+w*0.4,y+h*0.33,w*0.28,h*0.05,MUTE)
    for i in range(5): G(c,'star',x+w*(0.07+i*0.13),y+h*0.56,w*0.12,col=hexc('#FFB629'))
    pill_grad(c,x+w*0.07,y+h*0.78,w*0.4,h*0.12,GREEN); G(c,'check',x+w*0.1,y+h*0.79,h*0.1)
    bar(c,x+w*0.2,y+h*0.825,w*0.22,h*0.035,'#FFFFFF')
def stars(c,x,y,w,h):
    for i in range(5): G(c,'star',x+i*(w/5),y+h*0.05,w/5*0.95,col=hexc('#FFB629'))
    bar(c,x+w*0.05,y+h*0.62,w*0.8,h*0.1,MUTE); bar(c,x+w*0.05,y+h*0.8,w*0.55,h*0.1,MUTE2)
def timeline(c,x,y,w,h):
    rrect(c,x,y,w,h*0.5,h*0.05); c.set_source_rgba(*hexc('#1E2147')); c.fill()
    dot(c,x+w*0.5,y+h*0.25,h*0.12,(1,1,1,0.9)); G(c,'play',x+w*0.5-h*0.07,y+h*0.25-h*0.07,h*0.14,col=hexc(PUR))
    for t,(col,x0,x1) in enumerate(((PURPLE,.0,.35),(PINK,.38,.62),(BLUE,.65,1.0))):
        pill_grad(c,x+w*x0,y+h*0.6,w*(x1-x0),h*0.14,col,r=h*0.03)
    for t,(col,x0,x1) in enumerate(((GOLD,.1,.5),(GREEN,.55,.85))):
        pill_grad(c,x+w*x0,y+h*0.8,w*(x1-x0),h*0.12,col,r=h*0.03)
    c.set_source_rgba(*hexc('#FF4F8B')); c.set_line_width(w*0.008); c.move_to(x+w*0.44,y+h*0.55); c.line_to(x+w*0.44,y+h*0.98); c.stroke()
def brandboard(c,x,y,w,h):
    for i,col in enumerate(('#FF6100','#FF4F8B','#7C4DFF','#2B63E8','#22B455')):
        dot(c,x+w*(0.1+i*0.19),y+h*0.18,h*0.12,col)
    c.set_source_rgba(*hexc(INK)); c.select_font_face('DejaVu Sans',0,1); c.set_font_size(h*0.3); c.move_to(x+w*0.05,y+h*0.66); c.show_text('Aa')
    bar(c,x+w*0.42,y+h*0.45,w*0.5,h*0.07,'#8F86B8'); bar(c,x+w*0.42,y+h*0.58,w*0.36,h*0.05,MUTE)
    pill_grad(c,x+w*0.05,y+h*0.78,w*0.3,h*0.12,('#FF8A3D','#FF6100')); pill_grad(c,x+w*0.4,y+h*0.78,w*0.3,h*0.12,PURPLE)
def form(c,x,y,w,h):
    for i in range(3):
        bar(c,x,y+h*(0.04+i*0.24),w*0.3,h*0.05,'#8F86B8'); rrect(c,x,y+h*(0.11+i*0.24),w,h*0.11,h*0.03); c.set_source_rgba(*hexc('#F3F0FD')); c.fill()
    dot(c,x+w*0.82,y+h*0.86,h*0.13,hexc(GREEN[1])); G(c,'check',x+w*0.82-h*0.09,y+h*0.86-h*0.09,h*0.18)
def books(c,x,y,w,h):
    for i,col in enumerate((PURPLE,PINK,BLUE,GOLD)):
        bw=w*0.2; bx=x+i*w*0.24; bh=h*(0.8+0.05*(i%2)); by=y+h-bh
        pill_grad(c,bx,by,bw,bh,col,r=w*0.02); bar(c,bx+bw*0.2,by+bh*0.15,bw*0.6,bh*0.04,'#FFFFFF'); bar(c,bx+bw*0.2,by+bh*0.24,bw*0.4,bh*0.03,'#FFFFFF')
RED2=('#FF7A7A','#E8344A')
def connectors(c,x,y,w,h):
    cx,cy=x+w*0.5,y+h*0.5
    spokes=[(0.12,0.22,'mail',BLUE),(0.12,0.78,'calendar',PINK),(0.88,0.22,'card',GOLD),(0.88,0.78,'braces',GREEN),(0.32,0.5,None,None),(0.68,0.5,None,None)]
    c.set_line_width(w*0.008)
    for px,py,gl,col in spokes[:4]:
        g=cairo.LinearGradient(cx,cy,x+px*w,y+py*h); g.add_color_stop_rgba(0,*hexc('#A47BFF')); g.add_color_stop_rgba(1,*hexc(col[1])); c.set_source(g)
        c.move_to(cx,cy); c.curve_to(cx+(x+px*w-cx)*0.5,cy,cx+(x+px*w-cx)*0.5,y+py*h,x+px*w,y+py*h); c.stroke()
        dot(c,cx+(x+px*w-cx)*0.55,cy+(y+py*h-cy)*0.55,w*0.012,col[1])
    s=h*0.36; pill_grad(c,cx-s/2,cy-s/2,s,s,NAVY,r=s*0.26)
    for i,(col,hh) in enumerate((('#FF8A3D',.18),('#FF4F8B',.3),('#8B5CF6',.42))):
        if i==0: dot(c,cx-s*0.22,cy+s*0.16,s*0.07,col)
        else: rrect(c,cx-s*0.1+(i-1)*s*0.18,cy+s*0.23-s*hh,s*0.12,s*hh,s*0.06); c.set_source_rgba(*hexc(col)); c.fill()
    for px,py,gl,col in spokes[:4]:
        t=h*0.24; tilei(c,x+px*w-t/2,y+py*h-t/2,t,gl,col)
def results(c,x,y,w,h):
    for i,(col,gl) in enumerate(((GREEN,'up'),(PURPLE,'users'),(GOLD,'star'))):
        cx=x+i*(w*0.34); rrect(c,cx,y,w*0.31,h*0.26,h*0.04); c.set_source_rgba(*hexc('#F6F3FF')); c.fill()
        tilei(c,cx+w*0.02,y+h*0.05,h*0.16,gl,col); bar(c,cx+w*0.13,y+h*0.08,w*0.13,h*0.04,INK); bar(c,cx+w*0.13,y+h*0.15,w*0.09,h*0.03,MUTE)
    rrect(c,x,y+h*0.32,w,h*0.66,h*0.04); c.set_source_rgba(*hexc('#F6F3FF')); c.fill()
    pts=[(0.04,0.9),(0.18,0.82),(0.32,0.85),(0.46,0.66),(0.6,0.7),(0.74,0.5),(0.88,0.42),(0.97,0.36)]
    P=[(x+px*w,y+h*0.32+py*h*0.66*0.95) for px,py in pts]
    c.move_to(*P[0]); [c.line_to(*p) for p in P[1:]]; c.line_to(P[-1][0],y+h*0.96); c.line_to(P[0][0],y+h*0.96); c.close_path()
    lin(c,0,y+h*0.4,0,y+h,[(0,(0.48,0.3,1,0.35)),(1,(0.48,0.3,1,0.02))]); c.fill()
    c.move_to(*P[0]); [c.line_to(*p) for p in P[1:]]; c.set_source_rgba(*hexc('#7C4DFF')); c.set_line_width(w*0.012); c.stroke()
    dot(c,*P[-1],w*0.016,'#FF4F8B')
def agents3(c,x,y,w,h):
    for i,(col,gl,kind) in enumerate(((PURPLE,'robot','chat'),(BLUE,'phone','call'),(GOLD,'bolt','flow'))):
        cx=x+i*(w*0.345); cw=w*0.31
        rrect(c,cx,y,cw,h,h*0.06); c.set_source_rgba(*hexc('#F6F3FF')); c.fill()
        tilei(c,cx+cw*0.08,y+h*0.08,h*0.22,gl,col); bar(c,cx+cw*0.08+h*0.28,y+h*0.13,cw*0.4,h*0.05,INK); bar(c,cx+cw*0.08+h*0.28,y+h*0.22,cw*0.25,h*0.04,MUTE)
        if kind=='chat':
            for k,(side,ln) in enumerate((('l',.6),('r',.5),('l',.7))):
                bw=cw*ln; yy=y+h*(0.42+k*0.18); bh=h*0.12
                if side=='l': rrect(c,cx+cw*0.08,yy,bw,bh,bh*0.4); c.set_source_rgba(*hexc(MUTE2)); c.fill()
                else: pill_grad(c,cx+cw*0.92-bw,yy,bw,bh,PURPLE,r=bh*0.4)
        elif kind=='call':
            for k in range(9):
                bh=h*(0.06+0.2*abs(math.sin(k*1.2))); bx=cx+cw*(0.1+k*0.09)
                rrect(c,bx,y+h*0.62-bh/2,cw*0.05,bh,cw*0.025); lin(c,0,y,0,y+h,[(0,BLUE[0]),(1,PURPLE[1])]); c.fill()
            dot(c,cx+cw*0.5,y+h*0.88,h*0.06,hexc(GREEN[1])); G(c,'phone',cx+cw*0.5-h*0.04,y+h*0.88-h*0.04,h*0.08)
        else:
            for k,(col2,gl2) in enumerate(((GOLD,'bolt'),(PURPLE,'robot'),(GREEN,'check'))):
                yy=y+h*(0.4+k*0.19); s=h*0.12; tilei(c,cx+cw*0.1,yy,s,gl2,col2); bar(c,cx+cw*0.1+s*1.3,yy+s*0.35,cw*0.45,s*0.3,'#8F86B8')
                if k<2: c.set_source_rgba(*hexc('#B9AEE6')); c.set_line_width(3); c.move_to(cx+cw*0.1+s/2,yy+s); c.line_to(cx+cw*0.1+s/2,yy+h*0.19); c.stroke()
