# White (or colored) line/solid glyphs drawn inside a square box (x,y,s)
from kit import *
def G(c,kind,x,y,s,col=(1,1,1,1),lw=None):
    c.save(); c.push_group(); c.translate(x,y); k=s; c.set_source_rgba(*col)
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_width(lw or k*0.09)
    def L(*pts):
        c.move_to(pts[0][0]*k,pts[0][1]*k)
        for p in pts[1:]: c.line_to(p[0]*k,p[1]*k)
    def C(cx,cy,r,fill=False):
        c.new_sub_path(); c.arc(cx*k,cy*k,r*k,0,2*math.pi); (c.fill() if fill else c.stroke())
    def R(x0,y0,w,h,r,fill=False):
        rrect(c,x0*k,y0*k,w*k,h*k,r*k); (c.fill() if fill else c.stroke())
    if kind=='check': L((.22,.52),(.42,.72),(.78,.30)); c.stroke()
    elif kind=='send': L((.18,.5),(.82,.22),(.6,.82),(.47,.58)); c.close_path(); c.fill()
    elif kind=='bolt': L((.56,.12),(.26,.56),(.48,.56),(.42,.88),(.74,.42),(.52,.42),(.56,.12)); c.close_path(); c.fill()
    elif kind=='clock': C(.5,.5,.34); L((.5,.3),(.5,.5),(.66,.6)); c.stroke()
    elif kind=='gear':
        for i in range(8):
            a=i*math.pi/4; c.save(); c.translate(.5*k,.5*k); c.rotate(a); rrect(c,-.07*k,-.40*k,.14*k,.18*k,.03*k); c.fill(); c.restore()
        C(.5,.5,.27,True); c.set_source_rgba(0,0,0,0); c.set_operator(cairo.OPERATOR_CLEAR); C(.5,.5,.11,True); c.set_operator(cairo.OPERATOR_OVER)
    elif kind=='wrench':
        c.set_line_width(k*.14); L((.3,.72),(.62,.4)); c.stroke(); c.set_line_width(k*.09); c.arc(.68*k,.32*k,.15*k,math.radians(200),math.radians(160)+2*math.pi*0.9); c.stroke()
    elif kind=='bug':
        R(.33,.32,.34,.44,.17,True); C(.5,.26,.1,True); c.set_line_width(k*.06)
        for yy in (.42,.55,.68): L((.2,yy),(.33,yy)); c.stroke(); L((.67,yy),(.8,yy)); c.stroke()
    elif kind=='camera':
        R(.14,.32,.72,.48,.1,True); R(.34,.24,.24,.12,.04,True); c.set_operator(cairo.OPERATOR_CLEAR); C(.5,.56,.16,True); c.set_operator(cairo.OPERATOR_OVER); C(.5,.56,.09,True)
    elif kind=='shield':
        c.move_to(.5*k,.14*k); c.line_to(.82*k,.26*k); c.curve_to(.82*k,.6*k,.66*k,.78*k,.5*k,.88*k); c.curve_to(.34*k,.78*k,.18*k,.6*k,.18*k,.26*k); c.close_path(); c.fill()
    elif kind=='plug':
        R(.3,.38,.4,.3,.08,True); c.set_line_width(k*.08); L((.4,.38),(.4,.2)); c.stroke(); L((.6,.38),(.6,.2)); c.stroke(); L((.5,.68),(.5,.86)); c.stroke()
    elif kind=='code':
        L((.36,.3),(.16,.5),(.36,.7)); c.stroke(); L((.64,.3),(.84,.5),(.64,.7)); c.stroke(); L((.56,.24),(.44,.76)); c.stroke()
    elif kind=='braces':
        c.select_font_face('DejaVu Sans Mono',0,1); c.set_font_size(k*.5); c.move_to(.1*k,.68*k); c.show_text('{ }')
    elif kind=='play': L((.38,.26),(.76,.5),(.38,.74)); c.close_path(); c.fill()
    elif kind=='note':
        C(.34,.72,.12,True); C(.7,.64,.12,True); c.set_line_width(k*.07); L((.45,.72),(.45,.24),(.81,.16),(.81,.64)); c.stroke()
    elif kind=='heart':
        c.move_to(.5*k,.82*k); c.curve_to(.1*k,.52*k,.14*k,.18*k,.36*k,.2*k); c.curve_to(.44*k,.2*k,.5*k,.28*k,.5*k,.32*k)
        c.curve_to(.5*k,.28*k,.56*k,.2*k,.64*k,.2*k); c.curve_to(.86*k,.18*k,.9*k,.52*k,.5*k,.82*k); c.fill()
    elif kind=='star':
        pts=[]
        for i in range(10):
            r=.38 if i%2==0 else .16; a=-math.pi/2+i*math.pi/5; pts.append((.5+r*math.cos(a),.53+r*math.sin(a)))
        L(*pts); c.close_path(); c.fill()
    elif kind=='target':
        C(.5,.5,.36); C(.5,.5,.2); C(.5,.5,.06,True)
    elif kind=='mega':
        c.move_to(.18*k,.42*k); c.line_to(.66*k,.2*k); c.line_to(.66*k,.8*k); c.line_to(.18*k,.58*k); c.close_path(); c.fill(); R(.26,.56,.12,.22,.04,True)
    elif kind=='mic':
        R(.38,.14,.24,.44,.12,True); c.arc(.5*k,.46*k,.22*k,0,math.pi); c.stroke(); L((.5,.68),(.5,.84)); c.stroke()
    elif kind=='phone':
        c.move_to(.3*k,.18*k); c.curve_to(.18*k,.3*k,.3*k,.62*k,.62*k,.8*k); c.line_to(.78*k,.68*k); c.line_to(.64*k,.54*k); c.line_to(.54*k,.62*k)
        c.curve_to(.46*k,.56*k,.42*k,.5*k,.38*k,.44*k); c.line_to(.46*k,.34*k); c.line_to(.34*k,.18*k); c.close_path(); c.fill()
    elif kind=='search': C(.44,.44,.22); c.set_line_width(k*.12); L((.6,.6),(.8,.8)); c.stroke()
    elif kind=='up':
        L((.18,.74),(.42,.5),(.56,.62),(.8,.34)); c.stroke(); L((.62,.32),(.82,.32),(.82,.52)); c.stroke()
    elif kind=='calendar':
        R(.16,.24,.68,.6,.1); L((.16,.42),(.84,.42)); c.stroke(); L((.34,.16),(.34,.3)); c.stroke(); L((.66,.16),(.66,.3)); c.stroke()
        for i in range(3):
            for j in range(2): R(.26+i*.18,.5+j*.15,.1,.08,.02,True)
    elif kind=='user': C(.5,.36,.15,True); c.arc(.5*k,.84*k,.3*k,math.pi,2*math.pi); c.fill()
    elif kind=='users':
        C(.36,.4,.12,True); c.arc(.36*k,.8*k,.22*k,math.pi,2*math.pi); c.fill(); C(.66,.36,.13,True); c.arc(.66*k,.8*k,.24*k,math.pi,2*math.pi); c.fill()
    elif kind=='key':
        C(.34,.5,.16); c.set_line_width(k*.1); L((.5,.5),(.84,.5)); c.stroke(); L((.72,.5),(.72,.64)); c.stroke(); L((.82,.5),(.82,.62)); c.stroke()
    elif kind=='mail':
        R(.14,.26,.72,.5,.08); L((.16,.3),(.5,.56),(.84,.3)); c.stroke()
    elif kind=='inbox':
        L((.16,.5),(.3,.22),(.7,.22),(.84,.5),(.84,.78),(.16,.78),(.16,.5),(.36,.5),(.42,.6),(.58,.6),(.64,.5),(.84,.5)); c.stroke()
    elif kind=='loop':
        c.arc(.5*k,.5*k,.28*k,math.radians(200),math.radians(520)); c.stroke(); L((.18,.3),(.22,.48),(.4,.44)); c.stroke()
    elif kind=='bulb':
        C(.5,.42,.24,True); R(.4,.62,.2,.16,.04,True); c.set_line_width(k*.05); L((.42,.84),(.58,.84)); c.stroke()
    elif kind=='trophy':
        R(.32,.18,.36,.34,.12,True); c.arc(.5*k,.34*k,.18*k,0,math.pi); c.fill(); R(.45,.5,.1,.18,.02,True); R(.32,.68,.36,.12,.04,True)
        c.set_line_width(k*.06); c.arc(.28*k,.32*k,.1*k,math.pi/2,1.5*math.pi); c.stroke(); c.arc(.72*k,.32*k,.1*k,-math.pi/2,math.pi/2); c.stroke()
    elif kind=='book':
        R(.18,.2,.3,.6,.04,True); R(.52,.2,.3,.6,.04,True)
    elif kind=='question':
        c.select_font_face('DejaVu Sans',0,1); c.set_font_size(k*.8); c.move_to(.25*k,.78*k); c.show_text('?')
    elif kind=='hash':
        c.select_font_face('DejaVu Sans',0,1); c.set_font_size(k*.62); c.move_to(.2*k,.74*k); c.show_text('#1')
    elif kind=='dollar':
        c.select_font_face('DejaVu Sans',0,1); c.set_font_size(k*.7); c.move_to(.27*k,.76*k); c.show_text('$')
    elif kind=='card':
        R(.12,.26,.76,.5,.08,True); c.set_source_rgba(0,0,0,0.25); rrect(c,.12*k,.36*k,.76*k,.1*k,0); c.fill()
    elif kind=='tag':
        c.move_to(.16*k,.2*k); c.line_to(.52*k,.2*k); c.line_to(.84*k,.52*k); c.line_to(.52*k,.84*k); c.line_to(.16*k,.52*k); c.close_path(); c.fill()
        c.set_operator(cairo.OPERATOR_CLEAR); C(.32,.36,.07,True); c.set_operator(cairo.OPERATOR_OVER)
    elif kind=='film':
        R(.14,.22,.72,.56,.06,True); c.set_operator(cairo.OPERATOR_CLEAR)
        for i in range(5): R(.19+i*.135,.26,.07,.07,.01,True); R(.19+i*.135,.67,.07,.07,.01,True)
        c.set_operator(cairo.OPERATOR_OVER)
    elif kind=='clapper':
        R(.16,.4,.68,.42,.06,True); c.save(); c.translate(.16*k,.36*k); c.rotate(-0.25); rrect(c,0,-.14*k,.68*k,.14*k,.03*k); c.fill(); c.restore()
    elif kind=='pen':
        c.move_to(.5*k,.14*k); c.line_to(.72*k,.52*k); c.line_to(.5*k,.86*k); c.line_to(.28*k,.52*k); c.close_path(); c.fill()
        c.set_operator(cairo.OPERATOR_CLEAR); C(.5,.5,.07,True); c.set_operator(cairo.OPERATOR_OVER)
    elif kind=='Aa':
        c.select_font_face('DejaVu Sans',0,1); c.set_font_size(k*.5); c.move_to(.12*k,.68*k); c.show_text('Aa')
    elif kind=='robot':
        R(.22,.3,.56,.46,.14,True); L((.5,.3),(.5,.16)); c.stroke(); C(.5,.14,.05,True)
        c.set_operator(cairo.OPERATOR_CLEAR); C(.38,.52,.07,True); C(.62,.52,.07,True); c.set_operator(cairo.OPERATOR_OVER)
    elif kind=='spark':
        for (cx,cy,r) in ((.42,.5,.3),(.76,.24,.13)):
            c.move_to(cx*k,(cy-r)*k)
            for a in range(4):
                ang=-math.pi/2+a*math.pi/2; ang2=ang+math.pi/4
                c.line_to((cx+r*0.22*math.cos(ang2))*k,(cy+r*0.22*math.sin(ang2))*k); c.line_to((cx+r*math.cos(ang+math.pi/2))*k,(cy+r*math.sin(ang+math.pi/2))*k)
            c.close_path(); c.fill()
    elif kind=='doc':
        R(.24,.14,.52,.72,.06); 
        for yy in (.34,.48,.62): L((.34,yy),(.66,yy)); c.stroke()
    elif kind=='list':
        for i,yy in enumerate((.3,.5,.7)): C(.24,yy,.05,True); L((.38,yy),(.8,yy)); c.stroke()
    elif kind=='layers':
        for i,yy in enumerate((.62,.48,.34)):
            c.move_to(.5*k,(yy-.14)*k); c.line_to(.86*k,yy*k); c.line_to(.5*k,(yy+.14)*k); c.line_to(.14*k,yy*k); c.close_path()
            c.fill() if i==2 else c.stroke()
    elif kind=='copy':
        R(.3,.3,.46,.5,.06); R(.2,.18,.46,.5,.06,True)
    elif kind=='chart':
        for i,hh in enumerate((.25,.4,.32,.55)): R(.18+i*.17,.8-hh,.12,hh,.03,True)
    elif kind=='palette':
        c.arc(.5*k,.5*k,.36*k,0,2*math.pi); c.fill(); c.set_operator(cairo.OPERATOR_CLEAR)
        for (px,py) in ((.36,.34),(.56,.28),(.7,.44),(.34,.56)): C(px,py,.06,True)
        C(.6,.66,.08,True); c.set_operator(cairo.OPERATOR_OVER)
    elif kind=='door':
        R(.28,.16,.44,.7,.04,True); c.set_operator(cairo.OPERATOR_CLEAR); C(.62,.52,.04,True); c.set_operator(cairo.OPERATOR_OVER)
    elif kind=='box':
        c.move_to(.5*k,.16*k); c.line_to(.84*k,.32*k); c.line_to(.84*k,.7*k); c.line_to(.5*k,.86*k); c.line_to(.16*k,.7*k); c.line_to(.16*k,.32*k); c.close_path(); c.stroke()
        L((.16,.32),(.5,.48),(.84,.32)); c.stroke(); L((.5,.48),(.5,.86)); c.stroke()
    elif kind=='store':
        R(.2,.42,.6,.42,.04); c.stroke(); c.move_to(.14*k,.42*k); c.line_to(.24*k,.18*k); c.line_to(.76*k,.18*k); c.line_to(.86*k,.42*k); c.close_path(); c.fill(); R(.42,.6,.16,.24,.02,True)
    c.pop_group_to_source(); c.paint(); c.restore()
