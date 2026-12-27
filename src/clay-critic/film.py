import sys,os,json,math,random
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(HERE,'..','clay-hassan'))
import film as HF, claylib as CL
from film import *
FB=HF.FB; HERE=os.path.dirname(os.path.abspath(__file__))
TL={o[0]:o[1:] for o in json.load(open(HERE+'/timing.json'))['lines']}; HF.TL=TL
RC={"So Clive books. Clive eats.":23.528}   # the render was made before the retake start of this line moved .24s earlier
def L(x): return RC.get(x,TL[x][0])
def Z(x): return TL[x][1]
BL=[("A",None),("B","This is Nina."),("C","This is Clive."),("D","Hungry, he checks her website on his phone."),("E","The menu's sideways."),("F","He pinches. He scrolls."),("G","And then it got worse."),
 ("H","Next door's Frank's Grill."),("I","So Clive books. Clive eats."),("J","His first five stars ever."),("K","That night, Nina sorts it."),("Lx","Next week, Clive's back."),("M","He gives Nina six stars."),("O","Does your website work on a phone?")]
SH=[(n,0 if k is None else math.floor((L(k)-.12)*FPS)/FPS) for n,k in BL]; ST=dict(SH)
END=math.ceil((Z("and I'll DM you how to get started.")+1.0)*FPS)/FPS
def nxt(n): i=[a for a,_ in SH].index(n); return SH[i+1][1] if i+1<len(SH) else END
def frac(n,t): return (t-ST[n])/(nxt(n)-ST[n])
# ---------------------------------------------------------------- people
CSKIN='#f1c9a5'; NSKIN='#d49a72'; FSKIN='#6e4128'
def clive(loc,rotz=0,mood='smug',napkin=True,**k):
    P=person(loc,rotz=rotz,skin=CSKIN,top='#7a5a3a',hair='short',haircol='#c9c4bd',tache='#c9c4bd',glasses=True,mood=mood,legs='#3b3226',fat=.9,**k)
    R=P['root']; bt=clay('#c4322c',.45,.3,.03)
    for sx in (-1,1): ball(.11,(sx*.12,-.29,2.2),bt,R,(1,.45,.72),rot=(0,sx*.3,0))
    ball(.055,(0,-.33,2.2),bt,R)
    if napkin: box((.5,.03,.5),(0,-.5,1.8),clay('#ffffff',.6,.4,.1),R,.04,rot=(.12,pi/4,0),wob=.01)
    for i in range(3): box((.03,.02,.5),(-.3+.3*i,-.43,1.3),clay('#5f4630',.8,.8,0),R,.01,wob=0)   # tweed lines
    return P
def nina(loc,rotz=0,mood='happy',**k):
    P=person(loc,rotz=rotz,skin=NSKIN,top='#fbf6ee',apron='#2f9c74',hair='short',bun=True,haircol='#2a1712',mood=mood,legs='#3a3f4a',fat=.95,**k)
    bpy.ops.mesh.primitive_torus_add(major_radius=.69,minor_radius=.075); o=bpy.context.object; o.parent=P['head']; o.location=(0,.05,.9); o.rotation_euler=(-.24,0,0); o.data.materials.append(clay('#d93a3a',.6,.5,.03))
    for p in o.data.polygons: p.use_smooth=True
    for sx in (-1,1): ball(.05,(sx*.67,-.06,.38),gloss('#f0b43c',.2),P['head'],wob=0,seg=12)   # earrings
    return P
def frank(loc,rotz=0,mood='smug',**k):
    P=person(loc,rotz=rotz,skin=FSKIN,top='#23242e',apron='#e2602c',hair='bald',haircol='#1c1613',beard='#1c1613',mood=mood,legs='#2b2d38',fat=1.16,**k)
    g=clay('#f0b43c',.3,.3,.05,1,.6,.3); [ball(.06,(.44*math.cos(a),-.44*math.sin(a)*.82-.02,2.14-.12*math.sin(a)),g,P['root'],wob=0,seg=12) for a in [pi*(.15+.07*i) for i in range(11)]]
    return P
def sit(P,k=1):
    for g in ('legL','legR'): P[g].rotation_euler=(-1.15*k,0,0)
# ---------------------------------------------------------------- props
def T3(x,sz,loc,col,par,ext=.006,em=None,**k):
    o=text(x,sz,loc,emit(col,em if em is not None else (.25 if col!='#ffffff' else 1.0)),par,font=FB,ext=ext,bev=0,**k); o.data.space_character=1.07; return o
def phone(par,loc,rot=(0,0,0),s=1,scr='#eef3f6',se=.55):
    p=empty(loc,par,rot=rot,s=s); box((2.2,.22,4.3),(0,0,0),gloss('#15171d',.2),p,.2,wob=0); box((1.98,.04,4.0),(0,-.11,0),emit(scr,se),p,.12,wob=0); return p
def held(P,k,hd,off,f=1.0):
    p0=((-1 if k=='R' else 1)*.42*f,0,1.98); return P['arm'+k],tuple(h+o-q for h,o,q in zip(hd,off,p0))
def minip(par,loc,rot=(0,0,0),s=.32,scr='#dff3ff'):
    p=empty(loc,par,rot=rot,s=s); box((1.0,.16,1.9),(0,0,0),gloss('#15171d',.2),p,.12,wob=0); box((.88,.03,1.76),(0,-.08,0),emit(scr,1.2),p,.08,wob=0); return p
def pasta(par,loc,s=1,rot=(0,0,0),full=True):
    E=empty(loc,par,rot=rot,s=s); lathe([(0,0),(.5,0),(.62,.06),(.68,.12),(.62,.12),(.5,.05),(0,.05)],clay('#fbf8f1',.3,.2,.05),E,wob=0)
    if full:
        nd=clay('#f0c860',.45,.3,.15)
        for i in range(11):
            a0=i*.57; h=.07+.025*(i%3); tube([(.38*math.cos(a0+j*.7)*(1-j*.1),.38*math.sin(a0+j*.7)*(1-j*.1),h+.03*j) for j in range(6)],.032,nd,E,res=4)
        ball(.2,(0,0,.27),clay('#c4322c',.35,.5,.1),E,(1,1,.5),wob=.02); [ball(.075,(.1*math.cos(a),.1*math.sin(a),.33),clay('#7a351b',.6,.8,.05),E,wob=.02,seg=16) for a in (0,2.1,4.2)]
        ball(.06,(.02,-.05,.42),clay('#3f9b3a',.5,.4,.1),E,(1.4,.6,.3),wob=0,seg=12)
    else:
        for i in range(3): tube([(-.3+.2*i,-.15,.07),(-.2+.2*i,.05,.08),(-.25+.2*i,.2,.07)],.025,clay('#c4322c',.4,.5,.1),E)
    return E
def steak(par,loc,s=1):
    E=empty(loc,par,s=s); lathe([(0,0),(.5,0),(.62,.06),(.68,.12),(.62,.12),(.5,.05),(0,.05)],clay('#fbf8f1',.3,.2,.05),E,wob=0)
    ball(.34,(.0,0,.14),clay('#6b3018',.5,.9,.05),E,(1.25,.8,.3),wob=.03)
    for i in range(3): box((.5,.05,.02),(-.05,-.12+.12*i,.24),clay('#2a1208',.6,.6,0),E,.01,rot=(0,0,.6),wob=0)
    for i in range(5): ball(.05,(.42,-.2+.1*i,.1),clay('#f2c14e',.5,.5,.1),E,(1,1,.6),wob=0,seg=10)
    return E
def fork(par,loc,rot=(0,0,0),s=1):
    E=empty(loc,par,rot=rot,s=s); m=gloss('#c9ccd2',.15); box((.07,.04,.6),(0,0,0),m,E,.02,wob=0); box((.18,.04,.08),(0,0,.32),m,E,.02,wob=0)
    for i in range(3): box((.03,.03,.22),(-.07+.07*i,0,.46),m,E,.01,wob=0)
    return E
def tongs(par,loc,rot=(0,0,0),s=1):
    E=empty(loc,par,rot=rot,s=s); m=gloss('#c9ccd2',.15)
    for sx in (-1,1): box((.06,.04,.9),(sx*.06,0,.4),m,E,.02,rot=(0,sx*.08,0),wob=0)
    return E
def candle(loc,par=None):
    E=empty(loc,par); lathe([(0,0),(.16,0),(.17,.3),(.08,.45),(.06,.55),(0,.55)],gloss('#2f7a4a',.2),E,wob=0); lathe([(0,.5),(.05,.5),(.05,.78),(0,.78)],clay('#fbf3e4',.5,.3,.2),E,wob=0)
    f=ball(.05,(0,0,.86),emit('#ffc46b',14),E,(1,1,1.7),wob=0,seg=12); return E,f
def table(loc,par=None,w=2.2,d=1.4,cloth=True):
    E=empty(loc,par); box((w,d,.12),(0,0,1.45),clay('#a8744a',.5,.5,0),E,.04)
    for sx in (-1,1):
        for sy in (-1,1): box((.1,.1,1.4),(sx*(w/2-.15),sy*(d/2-.15),.72),clay('#6b4a30',.5,.5,0),E,.03)
    if cloth:
        n=6; m=8
        for i in range(m):
            for j in range(n): box((w/m+.002,d/n+.002,.02),(-w/2+(i+.5)*w/m,-d/2+(j+.5)*d/n,1.52),clay('#d93a3a' if (i+j)%2 else '#fbf6ee',.6,.5,.03),E,.005,wob=0)
        for i in range(m): box((w/m,.02,.35),(-w/2+(i+.5)*w/m,-d/2-.01,1.36),clay('#d93a3a' if i%2 else '#fbf6ee',.6,.5,.03),E,.005,wob=0)
    return E
def spinner(par,loc,s=1):
    E=empty(loc,par,s=s); tube([(.3*math.cos(a/10*pi*1.5),0,.3*math.sin(a/10*pi*1.5)) for a in range(11)],.05,emit('#45D9D1',3),E,res=4); return E
def ring():
    bpy.ops.mesh.primitive_torus_add(major_radius=.3,minor_radius=.025); o=bpy.context.object; o.data.materials.append(emit('#45D9D1',3)); o.rotation_euler=(pi/2,0,0); o.location=(0,0,-9); return o
def stars(n,s=.14): return [star(s,(0,0,-9),clay('#f5b82e',.3,.2,.05)) for i in range(n)]
def burst(sts,t,c0,org,R=2.2,y=None):
    for i,s in enumerate(sts):
        c=t-c0; an=i*math.tau/len(sts); s.location=(org[0]+R*c*math.cos(an),org[1],org[2]+R*1.1*c*math.sin(an)-1.2*c*c); s.scale=(max(.001,1-c/.9),)*3 if c>0 else (.001,)*3; s.rotation_euler=(c*5,c*4+i,0)
def placard(par,loc,txt,rot=(0,0,0),s=1,col='#fbf6ee',tc='#c4322c'):
    E=empty(loc,par,rot=rot,s=s); box((1.7,.06,.8),(0,0,0),clay(col,.6,.4,.03),E,.05); T3(txt,.3,(0,-.05,0),tc,E,em=.6); box((.08,.06,1.2),(0,.05,-.9),clay('#a8744a',.6,.5,0),E,.02); return E
# ---------------------------------------------------------------- phone screens
def oldsite(ph):
    O=empty((0,0,0),ph); box((1.98,.03,.5),(0,-.135,1.72),emit('#7a2a22',.7),O,.05,wob=0); T3("NINA'S",.2,(-.45,-.16,1.72),'#ffffff',O)
    M=empty((-.25,-.16,.45),O,rot=(0,pi/2,0)); T3('MENU',.3,(0,0,.35),'#7a2a22',M,em=.5)
    for i,w in enumerate(('Spaghetti','Lasagne','Ravioli','Tiramisu')): T3(w,.17,(0,0,.05-.25*i),'#20242a',M)
    box((1.6,.03,.9),(.85,-.14,.0),emit('#d9c7a0',.7),O,.03,wob=0); ball(.16,(.55,-.16,.05),clay('#8f8a80',.6,.5,0),O,(1,.3,1),wob=0)   # photo spilling off the edge
    for i in range(9): box((1.4-.25*(i%3),.02,.03),(-.15-.1*(i%3),-.15,-.65-.11*i),emit('#9aa0a8',.6),O,.01,wob=0)
    T3('Open Tue to Sun, call us or pop in, booking by phone only, please ask about allergies',.045,(0,-.155,-1.72),'#5a6068',O)
    return O
def franksite(ph):
    F=empty((0,0,0),ph); box((1.98,.03,.6),(0,-.135,1.67),emit('#23242e',.8),F,.05,wob=0); T3("FRANK'S GRILL",.2,(0,-.16,1.67),'#ff9d1c',F,em=1.2)
    box((1.8,.03,1.25),(0,-.14,.68),emit('#3a2a22',.6),F,.04,wob=0); ball(.42,(0,-.18,.68),clay('#6b3018',.5,.9,.05),F,(1.4,.3,.75),wob=.02)
    for i in range(3): box((.7,.02,.05),(0,-.31,.58+.14*i),clay('#2a1208',.6,.6,0),F,.01,rot=(0,.5,0),wob=0)
    T3('Steaks and burgers',.15,(0,-.16,-.18),'#20242a',F)
    bt=empty((0,-.15,-.85),F); box((1.65,.06,.5),(0,0,0),clay('#e2602c',.45,.2,0),bt,.14,wob=0); T3('BOOK A TABLE',.17,(0,-.05,0),'#ffffff',bt)
    return F,bt
def tick(par,loc,s=1):
    E=empty(loc,par,s=s); ball(.42,(0,0,0),clay('#2f9c74',.4,.2,.05),E,(1,.3,1),wob=0); tube([(-.18,-.14,.0),(-.05,-.14,-.13),(.2,-.14,.17)],.055,clay('#ffffff',.4,.2,.1),E); return E
def newsite(ph):
    N=empty((0,0,0),ph); box((1.98,.03,.55),(0,-.135,1.7),emit('#2f9c74',.8),N,.05,wob=0); T3("NINA'S",.26,(0,-.16,1.7),'#ffffff',N)
    box((1.8,.03,1.25),(0,-.14,.72),emit('#fff3e0',.7),N,.04,wob=0); pasta(N,(0,-.35,.6),.95,rot=(1.15,0,0))
    T3('Fresh pasta, made today',.13,(0,-.16,-.1),'#20242a',N)
    for i,w in enumerate(('Spaghetti','Lasagne')): T3(w,.15,(0,-.16,-.42-.24*i),'#7a2a22',N,em=.4)
    bt=empty((0,-.15,-1.38),N); box((1.65,.06,.52),(0,0,0),clay('#1aa6a0',.45,.2,0),bt,.14,wob=0); T3('BOOK A TABLE',.17,(0,-.05,0),'#ffffff',bt)
    return N,bt
def paper(par,loc,rot=(0,0,0),s=1):
    E=empty(loc,par,rot=rot,s=s); box((2.4,.04,3.1),(0,0,0),clay('#f4f0e6',.7,.3,.03),E,.02,wob=.004)
    T3('THE DAILY FORK',.19,(0,-.03,1.33),'#20242a',E,em=.05); box((2.2,.02,.03),(0,-.025,1.16),clay('#20242a',.5,.3,0),E,.01,wob=0)
    T3('FIVE STARS!',.42,(0,-.04,.83),'#c4322c',E,em=.35)
    for i in range(5): star(.13,(-.6+.3*i,-.05,.38),clay('#f5b82e',.3,.2,.05),E,d=.12)
    ph_=empty((-.55,-.03,-.55),E); box((1.0,.02,1.2),(0,0,0),clay('#bfc4c9',.6,.4,0),ph_,.02,wob=0); ball(.3,(0,-.03,.12),clay(FSKIN,.5,.3,.1),ph_,(1,.25,1),wob=.01)
    ball(.24,(0,-.05,-.08),clay('#1c1613',.8,.8,0),ph_,(1.1,.25,.8),wob=.01); [ball(.045,(sx*.1,-.09,.2),clay('#ffffff',.3,.1,0),ph_,(1,.4,1),wob=0,seg=10) for sx in (-1,1)]; ball(.32,(0,-.04,-.5),clay('#e2602c',.6,.5,0),ph_,(1.3,.25,.5),wob=0)
    for i in range(8): box((.85,.02,.04),(.62,-.03,-.1-.13*i),clay('#7d8088',.6,.4,0),E,.01,wob=0)
    for i in range(3): box((2.1,.02,.04),(0,-.03,-1.3-.1*i),clay('#7d8088',.6,.4,0),E,.01,wob=0)
    return E
# ---------------------------------------------------------------- sets
def ninafront(glow=1):
    K,B=store((-2.7,11.2,0),0,"NINA'S",'#2f6b4f','#f2c14e',None,['#e8d6bf','#dcc7ad','#f0e0c8'],False,sg=1.1,glow=glow); K.scale=(.72,.72,.72)
    table((1.9,1.6,0),K,1.8,1.1); candle((1.9,1.6,1.53),K)
    aw=empty((0,-.9,3.9),K)
    for i in range(10): box((.75,1.2,.08),(-3.4+i*.76,0,0),clay('#d93a3a' if i%2 else '#fbf6ee',.6,.5,.03),aw,.03,rot=(.45,0,0))
    return K,B
def frankfront(glow=1): return store((4.05,11.2,0),0,"FRANK'S GRILL",'#1d1f26','#e2602c','#ff9d1c',['#5a2a1c','#4a2218','#62301e'],False,sg=.82,glow=glow)
def street_night():
    ground(); nightsky(); blocks(False)
def ninas(S,night=False,sign=True):
    S(world='#ffe6c4' if not night else '#26305e',ws=.55 if not night else .16)
    box((14,.3,9),(0,2.6,4),clay('#f3e4c8' if not night else '#b9ab92',.8,.6,0),None,.02,wob=0)
    for i in range(19): box((.68,.12,1.9),(-6.5+i*.72,2.42,.95),clay('#2f6b4f' if i%2 else '#367a5a',.4,.4,0),None,.04,wob=.01)
    box((14,.2,.14),(0,2.36,1.95),clay('#f2c14e',.5,.4,0),None,.03)
    box((14,16,.2),(0,-5,-.1),clay('#b8603f',.45,.6,0),None,.01,wob=0)
    for i in range(-7,8):
        for j in range(-6,3): box((.96,.96,.06),(i,j+.0,.02),clay('#c46a4a' if (i+j)%2 else '#d98a5a',.4,.5,0),None,.03,wob=.005)
    if sign: box((3.2,.14,.8),(0,2.32,5.6),clay('#2f6b4f',.5,.5,0),None,.08); text("NINA'S",.55,(0,2.2,5.6),clay('#f2c14e',.5,.3,.05),font=FB,ext=.03,bev=.01)
    for sx in (-1,1):
        fr=empty((sx*3.4,2.36,3.6)); box((1.3,.1,1.0),(0,0,0),clay('#b77c4c',.4,.3,.05),fr,.05); box((1.08,.04,.8),(0,-.05,0),clay('#fff3e0',.6,.4,0),fr,.03,wob=0); pasta(fr,(0,-.12,0),.6,rot=(1.3,0,0))
    sh=box((3.0,.5,.1),(-3.4,2.2,2.55),clay('#b77c4c',.6,.5,.02),None,.03)
    for i in range(6): c=['#c4322c','#f2c14e','#2f9c74','#fbf6ee','#7d4fb0','#e2602c'][i]; lathe([(0,0),(.14,0),(.15,.35),(.07,.46),(0,.46)],gloss(c,.3),None,(-4.5+i*.42,2.2,2.6),wob=0)
    for i in range(16):
        x=-6+i*.8; z=6.4-.35*math.sin((i%8)/7*pi); ball(.08,(x,1.9,z),emit(['#ffd08a','#ff9d6b','#fff2c4'][i%3],10 if night else 4),wob=0,seg=10)
    tube([(-6.2,1.92,6.45),(-3,1.92,6.05),(0,1.92,6.4),(3,1.92,6.05),(6.2,1.92,6.45)],.012,gloss('#222222'),None)
def franks(S):
    S(world='#2a1408',ws=.3); box((14,.3,9),(0,2.6,4),clay('#4a2218',.8,.6,0),None,.02,wob=0)
    for r in range(12):
        for c in range(19): box((.68,.12,.3),(-6.5+c*.72+(r%2)*.2,2.42,.2+r*.34),clay(random.choice(['#5a2a1c','#62301e','#4f2418']),.8,.8,0),None,.04,wob=.02)
    box((14,16,.2),(0,-5,-.1),clay('#2a1c18',.45,.6,0),None,.01,wob=0)
    text("FRANK'S",.75,(0,2.3,5.6),emit('#ff9d1c',4),font=FB); tube([(-2.0,2.35,5.0),(0,2.35,5.0),(2.0,2.35,5.0)],.035,emit('#ff4326',4))
    gr=empty((3.4,1.6,0)); box((2.6,1.2,1.6),(0,0,.8),clay('#1d1f26',.4,.4,0),gr,.08); fl=[]
    for i in range(7): fl.append(ball(.18,(-1.0+.33*i,0,1.75),emit(['#ff9d1c','#ff4326','#ffd08a'][i%3],8),gr,(1,1,2),wob=.02,seg=16))
    lamps(3,.8,'#ffb347'); return fl
# ---------------------------------------------------------------- shots
NIGHT=dict(world='#16224f',ws=.5)
def nightlights(tgt=(0,9,2.4)):
    light('AREA',(-4.2,2.2,6.2),620,'#7fa4ff',2.2,tgt); light('AREA',(3.6,-3,4.6),380,'#ffc58a',2.6,tgt); light('AREA',(2,6,8.5),420,'#ffb870',4,(-2.7,9.6,1.2))
def A(S):
    S(**NIGHT); street_night(); K,B=ninafront(); FK,FB_=frankfront(.05); light('AREA',(-2.7,11,3.2),300,'#ffb45e',4,(-2.7,6,0),2)
    n=nina((-2.95,12.3,.1),.2,'happy',s=.72,arms={'R':[(-.8,-.35,1.7),(-.5,-.9,2.1)],'L':[(.85,-.35,1.7),(.5,-.85,2.05)]}); pn=pasta(n['handL'],(0,-.2,-.3),.7,rot=(pi,0,0))
    c=clive((.45,4.2,.1),-.3,'sad',arms={'R':[(-.75,-.4,1.55),(-.3,-.66,1.45)],'L':[(.75,-.4,1.55),(.3,-.66,1.4)]})
    nightlights((-.4,4,2.6)); light('AREA',(-1,-3,3),220,'#9fbcff',4,(-.4,4,2.4))
    C=cam((.9,-5.2,2.9),(-.8,8,3.3),40,(.45,3.9,3.0),1.8); a2=L("Right outside her restaurant.")
    def p(t):
        rb=abs(math.sin(t*9))*(1-e(t,1.2,1.5)+e(t,2.4,2.7)*.8); c['root'].scale=(1+.03*rb,1+.02*rb,1-.025*rb); c['root'].location.z=.1+.02*rb
        g=e(t,a2-.1,a2+.3); h=c['head']; h.rotation_euler=(.05+jit(t,1),.0,-.1+.9*g); look(c,.3-1.0*g,.15-.2*g); blink(c,bl(t,.5,a2+.8)); brows(c,.06)
        n['root'].rotation_euler=(0,0,.2+.2*math.sin(t*3)); n['armL'].rotation_euler=(.25*math.sin(t*6),0,0); n['head'].rotation_euler=(0,0,.15*math.sin(t*2))
        x=t/max(.1,nxt('A')); cset(C,(.9-.15*x,-5.4+1.0*x,2.9),(-.8+.15*x,8,3.3),focus=(.45,3.9,3.0))
    return p
def B_(S):
    ninas(S); light('AREA',(-3.5,-6,5),380,'#fff0d8',3,(0,0,2.6)); light('AREA',(3.5,1.8,5.6),200,'#ffd9a0',1.5,(0,.1,3))
    box((4.0,1.3,1.5),(.6,-.4,.75),clay('#2f6b4f',.5,.5,0),None,.06); box((4.2,1.5,.12),(.6,-.4,1.55),clay('#e8e0d0',.35,.3,.03),None,.04)
    n=nina((.0,.85,.12),0,'happy',arms={'R':[(-.9,-.3,1.6),(-.7,-.95,1.75)],'L':[(.9,-.35,1.7),(.75,-.95,2.0)]})
    pan=empty((.75,-.95,2.0)); lathe([(0,0),(.45,0),(.52,.2),(.48,.2),(.4,.04),(0,.04)],clay('#2a2b33',.35,.3,0),pan,wob=0); tube([(.48,0,.15),(1.0,-.1,.25),(1.4,-.2,.3)],.05,clay('#2a2b33',.35,.3,0),pan)
    nd=[tube([(0,0,0),(.12,.05,.25),(.0,.1,.5),(-.1,.0,.7)],.035,clay('#f0c860',.45,.3,.15),None,res=4) for i in range(7)]
    st=[ball(.07,(0,0,-9),clay('#ffffff',.9,.5,.3),None,wob=.02,seg=10) for i in range(5)]
    C=cam((.1,-8.2,3.0),(.1,0,3.0),40,(.4,-.6,3),2.2); a=L("Tiny place. Amazing pasta.")
    def p(t):
        x=frac('B',t); u=t-ST['B']; tz=abs(math.sin(u*4.2)); pan.location=(.95,-1.1,2.0+.18*tz); pan.rotation_euler=(.25*tz,0,-.4)
        for i,o in enumerate(nd): c=((u*.85+i/7)%1); o.location=(1.0+.25*math.sin(i*2),-1.15,2.2+1.6*c-1.8*c*c); o.rotation_euler=(c*5+i,i*.7,c*3)
        for i,o in enumerate(st): c=(u*.5+i/5)%1; o.location=(1.0+.15*math.sin(c*9+i),-1.1,2.4+1.4*c); o.scale=(.6+c,)*3
        n['armL'].rotation_euler=(-.25*tz,0,0); g=e(t,a,a+.3); n['head'].rotation_euler=(-.05+jit(t,1),.05*math.sin(u*3),-.25+.25*g); look(n,-.4*(1-g),-.3*(1-g)); talk(n,.45*g*abs(math.sin(t*6))); blink(n,bl(t,ST['B']+.5,a+1.0))
        n['root'].location.z=.12+.03*abs(math.sin(u*4.2))
        cset(C,(.3-.4*x,-8.4+1.1*x,3.0),(.1,0,3.05),focus=(.4,-.6,3))
    return p
def C_(S):
    S(world='#2a1838',ws=.45); box((14,.3,9),(0,2.6,4),clay('#4a2f5c',.8,.6,0),None,.02,wob=0); box((14,16,.2),(0,-5,-.1),clay('#2c1c34',.45,.6,0),None,.01,wob=0)
    for k,(x,z,n) in enumerate(((-3.2,4.3,1),(3.2,4.6,2),(-3.0,2.0,1),(3.3,2.3,1),(0,6.0,2))):
        fr=empty((x,2.36,z)); box((1.5,.1,1.05),(0,0,0),clay('#d6a640',.4,.3,.05),fr,.05); box((1.28,.04,.85),(0,-.05,0),clay('#fbf6ee',.6,.4,0),fr,.03,wob=0)
        for i in range(5): star(.1,((i-2)*.22,-.09,.1),clay('#f5b82e' if i<n else '#9a9691',.35,.3,.03),fr,d=.12)
        T3(['MEH','NOPE','MEH','SOGGY','NO'][k],.16,(0,-.1,-.22),'#20242a',fr,em=.05)
    c=clive((0,.1,.1),0,'smug',arms={'R':[(-.8,-.4,1.65),(-.35,-.9,2.0)],'L':[(.8,-.4,1.65),(.35,-.95,1.85)]})
    nb=empty((.32,-1.05,1.95),rot=(-.5,0,.15)); box((.6,.06,.8),(0,0,0),clay('#fbf6ee',.6,.4,.03),nb,.03); [box((.42,.01,.03),(0,-.04,.25-.1*i),clay('#7d8088',.5,.4,0),nb,.005,wob=0) for i in range(5)]
    pen=empty((0,0,0)); box((.05,.05,.55),(0,0,0),clay('#c4322c',.4,.3,0),pen,.02,wob=0)
    sts=[star(.17,(0,0,-9),clay('#f5b82e',.3,.2,.05)) for i in range(5)]
    light('AREA',(-3.5,-6,5),520,'#ffe6c8',3,(0,0,2.8)); light('AREA',(3.5,1.5,5.6),300,'#b98aff',1.5,(0,0,3)); light('SPOT',(0,-3,7.5),700,'#fff0d8',.4,(0,0,3),spot=34)
    C=cam((0,-8.3,3.0),(0,0,3.05),40,(0,-.6,3),2.2); a=L("He's never given anyone five stars.")
    def p(t):
        x=frac('C',t); u=t-ST['C']; c['head'].rotation_euler=(.12*(1-e(t,ST['C']+.1,ST['C']+.4))+jit(t,1),.05*math.sin(u*2),0); look(c,0,-.2); brows(c,.02,.12); blink(c,bl(t,ST['C']+.8)); talk(c,flap(t,"This is Clive.")*0)
        w=math.sin(u*14)*(u<1.4 or u>2.8); pen.location=(.38+.08*w,-1.2,2.05+.03*math.cos(u*9)); pen.rotation_euler=(-.5,0,.5)
        for i,s in enumerate(sts):
            q=pop(t,a+.25+i*.13,.3) if t>a+.25+i*.13 else .001; d=e(t,a+1.25,a+1.6); s.location=((i-2)*.5,-1.2,4.3-2.2*d*d*(1+.3*i)); s.scale=(max(.001,q),)*3; s.rotation_euler=(0,d*2*(i-2),0)
        cset(C,(.2-.4*x,-8.5+1.1*x,3.0),(0,0,3.05),focus=(0,-.6,3))
    return p
def D(S):
    S(**NIGHT); street_night(); K,B=ninafront(); FK,FB_=frankfront(.05); light('AREA',(-2.7,11,3.2),300,'#ffb45e',4,(-2.7,6,0),2)
    c=clive((-.6,7.0,.1),.1,'sad',arms={'R':[(-.75,-.4,1.55),(-.3,-.66,1.45)],'L':[(.8,-.35,1.6),(.55,-.85,2.25)]})
    ph=minip(*held(c,'L',(.55,-.85,2.25),(0,-.12,.28),.9),(.5,0,pi+.4),.34,'#fff3e0')
    nightlights((-.6,7,2.6)); light('AREA',(-.5,1.5,3.2),260,'#9fbcff',3,(-.6,7,2.6))
    C=cam((.2,-.8,2.9),(-.4,9,3.25),40,(-.6,6.7,3.0),2.0); a=ST['D']
    def p(t):
        x=frac('D',t); u=t-a; up=e(t,a+.2,a+.7); c['armL'].rotation_euler=(.9*(1-up),0,0); rb=abs(math.sin(t*9))*(1-e(t,a+.4,a+.6)); c['root'].scale=(1+.03*rb,1,1-.025*rb)
        c['head'].rotation_euler=(.25*up+jit(t,1),.0,.15*(1-up)); look(c,.4*up,-.7*up); blink(c,bl(t,a+.1,a+1.6)); brows(c,.04)
        cset(C,(.2-.2*x,-.8+.8*x,2.9),(-.4,9,3.2),focus=(-.6,6.7,3.0))
    return p
def E_(S):
    S(world='#3a1a14',ws=.5); box((40,.3,30),(0,4,8),clay('#7a2a22',.8,.6,0),None,.01,wob=0); ph=phone(None,(0,0,2.55),(-.05,0,0),1.12,'#fbf6ee',.75); O=oldsite(ph)
    light('AREA',(-3.5,-6,6),560,'#fff0d8',3,(0,0,3)); light('AREA',(4,1,6),300,'#ffb45e',2,(0,0,3))
    C=cam((0,-8.6,3),(0,0,3.0),40,(0,-.3,3),3); a=L("The text is tiny.")
    def p(t):
        x=frac('E',t); u=t-ST['E']; ph.rotation_euler=(-.05,0,.03*math.sin(u*2)); O.location=(0,0,.02*math.sin(u*7))
        z=e(t,a,a+.7); cset(C,(0,-8.6+3.0*z,3.0-2.0*z),(0,0,3.0-2.0*z),focus=(0,-.3,3-2.0*z))
        C.data.lens=40
    return p
def F(S):
    S(**NIGHT); street_night(); K,B=ninafront(); FK,FB_=frankfront(.05); light('AREA',(-2.7,11,3.2),340,'#ffb45e',4,(-2.7,6,0),2)
    n=nina((-2.95,12.3,.1),-.1,'happy',s=.72,arms={'R':[(-.8,-.35,1.7),(-.5,-.9,2.1)],'L':[(.85,-.35,1.7),(.5,-.85,2.05)]}); pn=pasta(n['handL'],(0,-.2,-.3),.7,rot=(pi,0,0))
    c=clive((.7,7.5,.1),.35,'sad',arms={'R':[(-.8,-.35,1.6),(-.4,-.85,2.25)],'L':[(.8,-.35,1.6),(.45,-.85,2.2)]})
    ph=minip(*held(c,'L',(.45,-.85,2.2),(-.1,-.1,.28),.9),(.4,0,pi+.3),.34,'#fff3e0'); sp=spinner(None,(0,0,-9),1.1)
    nightlights((-1,8,2.6)); light('AREA',(-.5,1.5,3.2),240,'#9fbcff',3,(-.5,7.6,2.6))
    C=cam((1.6,-1.2,2.7),(-1.2,10,3.0),36,(-.5,7.4,3.0),2.6); b=L("Back to the start.")
    def p(t):
        x=frac('F',t); u=t-ST['F']; pin=abs(math.sin(u*7))*(t<b); c['armR'].rotation_euler=(-.15*pin,.2*pin,0); c['armL'].rotation_euler=(.1*math.sin(u*5)*(t<b),0,0)
        d=e(t,b,b+.3); c['head'].rotation_euler=(.3*(1-d)-.15*d+jit(t,1),0,.2*math.sin(u*2)*(1-d)); look(c,.3,-.7*(1-d)+.3*d); brows(c,.04+.1*d,.15*d); blink(c,bl(t,b+.5))
        c['root'].scale=(1,1,1-.04*d); c['root'].location.z=.1-.06*d
        sp.location=(-.45,6.5,3.75) if t>b-.05 else (0,0,-9); sp.rotation_euler=(0,t*8,0)
        n['root'].rotation_euler=(0,0,-.2+.25*math.sin(t*3)); n['armL'].rotation_euler=(.25*math.sin(t*6),0,0)
        cset(C,(1.6-.5*x,-1.2+.9*x,2.7),(-1.2,10,3.0),focus=(-.5,7.4,3.0))
    return p
def G(S):
    S(**NIGHT); street_night(); K,B=ninafront(); FK,FB_=frankfront(); light('AREA',(4,11,3.6),420,'#ff9d4e',6,(4,6,0),2)
    f=frank((3.9,8.9,.1),-.1,'smug',arms={'R':[(-.85,-.1,2.3),(-1.0,-.15,2.95)],'L':[(.9,-.3,1.5),(.7,-.8,1.75)]}); tg=tongs(f['handL'],(0,-.12,-.3),(pi,0,0))
    nightlights((2,8,2.4)); light('AREA',(6,2,5),300,'#ff9d4e',3,(3.9,8.9,2.6))
    C=cam((1.6,-6.4,3.3),(2.4,8,3.6),40,(3.9,8.6,2.8),2.2); a=ST['G']
    def p(t):
        u=t-a; dr=pop(t,a+.15,.4); FB_.location.z=4.75+5*(1-min(1,dr)) if dr<1 else 4.75; FB_.rotation_euler[1]=.06*math.sin((u-.55)*16)*math.exp(-4*max(0,u-.55)) if u>.55 else 0
        neon(FB_,.05 if u<.35 else (1 if round(t*12)%7 else .5))
        en=e(t,a+.4,a+1.0); f['root'].location=(3.9,10.4-1.5*en,.1+.06*abs(math.sin(u*7))*(en<1)); f['armR'].rotation_euler=(0,.25*math.sin(u*12),0); talk(f,.5*en); f['head'].rotation_euler=(0,.06*math.sin(u*6),-.1)
        x=frac('G',t); cset(C,(1.6+.4*x,-6.6+1.8*x,3.35),(2.4+.2*x,8,3.5),focus=(3.9,8.6,2.8))
    return p
def H(S):
    S(world='#2a1408',ws=.6); box((40,.3,30),(0,4,8),clay('#e2602c',.8,.6,0),None,.01,wob=0); ph=phone(None,(0,0,2.55),(-.05,0,0),1.12,'#fbf6ee',.75); F_,bt=franksite(ph)
    f=frank((1.65,-.7,.9),-.35,'smug',s=.5,arms={'R':[(-.85,-.1,2.3),(-1.0,-.15,2.95)]}); tk=tick(ph,(0,-.3,-.85),1.0); rg=ring()
    light('AREA',(-3.5,-6,6),560,'#fff0d8',3,(0,0,3)); light('AREA',(4,1,6),400,'#ffb45e',2,(0,0,3)); C=cam((0,-8.6,3),(0,0,3.3),40,(0,-.3,3),3); b=L("Their site just works.")
    def p(t):
        x=frac('H',t); tp=b+.15; k=e(t,tp-.1,tp)-e(t,tp+.08,tp+.2); bt.scale=(1-.08*k,)*3
        q=pop(t,tp+.15,.35) if t>tp+.15 else .001; tk.scale=(max(.001,q),)*3; bt.location=(0,-.15,-.85) if t<tp+.15 else (0,-.15,-9)
        c=t-tp; rg.location=(0,-.55,-.85*1.12+2.55) if 0<c<.5 else (0,0,-9); s=.3+c*2.2; rg.scale=(s,s,s)
        w=pop(t,ST['H']+.2,.4); f['root'].scale=(.5*max(.001,w),)*3; f['root'].location=(2.1-.45*min(1,w),-.7,.75+.55*min(1,w)); f['armR'].rotation_euler=(0,.3*math.sin(t*10),0); talk(f,.6*min(1,w)); f['head'].rotation_euler=(0,.07*math.sin(t*7),.2)
        cset(C,(0,-9.4+.6*x,3.0),(0,0,3.0+.1*x),focus=(0,-.3,3))
    return p
def I(S):
    fl=franks(S); light('AREA',(-3.5,-6,5),360,'#ffe6c8',3,(0,0,2.6)); light('AREA',(3.5,1,4),300,'#ff9d4e',2,(0,0,2.8))
    table((-.3,-.9,0),None,2.6,1.4,cloth=False); c=clive((-.3,-.05,.42),0,'happy',arms={'R':[(-.85,-.4,1.65),(-.5,-.95,1.9)],'L':[(.85,-.4,1.65),(.45,-.95,2.05)]}); sit(c)
    fk=fork(*held(c,'L',(.45,-.95,2.05),(0,-.1,.2),.9),(0,0,0),1.0); stk=steak(None,(-.3,-1.0,1.53),.9)
    f=frank((1.65,.7,.12),-.35,'smug',arms={'R':[(-.9,-.3,1.6),(-.7,-.85,1.8)],'L':[(.9,-.3,2.2),(1.0,-.4,2.95)]}); tg=tongs(f['handL'],(0,-.12,-.3),(pi,0,0))
    mp=minip(*held(c,'R',(-.5,-.95,1.9),(0,-.12,.26),.9),(.5,0,pi),.32,'#fff3e0'); sts=[star(.22,(0,0,-9),clay('#f5b82e',.3,.2,.05)) for i in range(5)]
    C=cam((.1,-8.3,3.0),(.1,0,2.9),40,(-.3,-.8,3),2.4); b=L("So Clive books. Clive eats."); ea=b+.75; g5=L("Clive gives Frank five stars.")
    def p(t):
        x=frac('I',t); bk=t<ea-.1; mp.scale=(.32,)*3 if bk else (.001,)*3; ch=(t>ea)*abs(math.sin((t-ea)*8))*(t<g5+.2)
        c['armL'].rotation_euler=(-.6*ch,0,0) if not bk else (0,0,0); c['head'].rotation_euler=(.1*ch-.1*bk+jit(t,1),0,0); talk(c,.5*ch); look(c,0,-.5 if bk or ch>.1 else .2); blink(c,bl(t,ST['I']+.4,g5+.9))
        for i,s in enumerate(sts):
            t0=g5+.35+i*.14; q=pop(t,t0,.3) if t>t0 else .001; an=pi*(.92-.84*i/4); s.location=(-.3+1.75*math.cos(an),-1.3,3.6+.45*math.sin(an)+.06*math.sin(t*4+i)); s.scale=(max(.001,q),)*3; s.rotation_euler=(0,.2*math.sin(t*3+i),0)
        j=e(t,g5+.3,g5+.6); f['root'].location.z=.12+.2*abs(math.sin((t-g5)*9))*j; f['armL'].rotation_euler=(0,.3*math.sin(t*10)*j,0); talk(f,.6*j); f['head'].rotation_euler=(0,.06*math.sin(t*5),.35)
        for i,o in enumerate(fl): o.scale=(1,1,1.6+.6*math.sin(t*13+i*1.7))
        cset(C,(.1-.3*x,-8.5+1.0*x,3.0),(.0,0,2.95),focus=(-.3,-.8,3))
    return p
def J(S):
    ninas(S); light('AREA',(-3.5,-6,5),380,'#fff0d8',3,(0,0,2.6)); light('AREA',(3.5,1.8,5.6),200,'#ffd9a0',1.5,(0,.1,3))
    table((2.6,.4,0),None,1.8,1.2); candle((2.6,.4,1.53))
    n=nina((-.75,.3,.12),.3,'sad',arms={'R':[(-.85,-.4,1.6),(-.6,-.8,1.55)],'L':[(.85,-.4,1.7),(1.0,-.9,2.1)]})
    pp=paper(None,(0,-9,0)); C=cam((.3,-8.2,3.0),(.3,0,3.0),40,(.3,-1,3),2.4); a=ST['J']; fp=L("Front page.")
    def p(t):
        x=frac('J',t); d=e(t,a+.05,a+.8); pp.location=(1.15+2.5*(1-d),-1.3-.4*(1-d),2.4+2.5*(1-d)); pp.rotation_euler=(0,0,-.25+7*(1-d)); pp.scale=(.72*max(.05,d),)*3
        g=e(t,fp-.1,fp+.2); n['head'].rotation_euler=(-.1+.08*g+jit(t,1),0,.1*math.sin(t*7)*g); look(n,.7,-.3); brows(n,.02+.1*g,.18*g); blink(n,bl(t,a+.9)); talk(n,.3*g)
        n['root'].location.z=.12+.08*e(t,fp,fp+.15)-.08*e(t,fp+.4,fp+.7)
        cset(C,(.4-.2*x,-8.4+.8*x,3.0),(.3,0,3.0),focus=(.3,-1,3))
    return p
def K(S):
    ninas(S,night=True,sign=False); lamps(1,.5,y=-.7); light('AREA',(-4,-6,5),240,'#9fbcff',3,(0,0,2.6)); light('AREA',(3,-4,3),160,'#ffc58a',2,(0,0,2.6))
    n=nina((1.3,-.6,.12),-.35,'happy',s=.9,arms={'R':[(-.85,-.2,2.2),(-1.0,-.35,2.95)],'L':[(.85,-.2,2.2),(1.0,-.35,2.95)]})
    ph=phone(None,(-.55,-2.2,2.9),(-.06,0,.12),.62,'#fbf6ee',.8); O=empty((0,0,0),ph); oldsite(O); N,bt=newsite(ph); sts=stars(12,.12); light('AREA',(-.5,-4,3),120,'#fff4ee',1,(-.5,-2,3)); rg=ring()
    C=cam((0,-8.6,3.0),(0,0,3.1),40,(-.3,-1.5,3),3); a=L("That night, Nina sorts it."); o_=L("Proper site, one tap to book.")
    def p(t):
        x=frac('K',t); w=e(t,a+.6,o_+.1); sw=w<.5; O.scale=(1,1,1) if sw else (.001,)*3; N.scale=(.001,)*3 if sw else (1,1,1); ph.rotation_euler=(-.06,0,.12+pi*w-(0 if sw else pi))
        r=pop(t,o_-.05,.4) if t>o_-.05 else .001; bt.scale=(max(.001,r),)*3
        tp=Z("Proper site, one tap to book.")-.55; k=e(t,tp-.1,tp)-e(t,tp+.08,tp+.2); bt.scale=(max(.001,r)*(1-.1*k),)*3
        c=t-tp; rg.location=(-.6,-2.5,2.0) if 0<c<.5 else (0,0,-9); s=.25+c*1.6; rg.scale=(s,s,s)
        burst(sts,t,o_,(-.55,-2.8,3.0))
        j=e(t,o_,o_+.2); n['root'].location.z=.12+.25*abs(math.sin((t-o_)*9))*j*(1-e(t,o_+1,o_+1.4)); n['armL'].rotation_euler=(0,.25*math.sin(t*10)*j,0); n['armR'].rotation_euler=(0,-.25*math.sin(t*10)*j,0); talk(n,.7*j); look(n,-.7*(1-j),-.3*(1-j)); n['head'].rotation_euler=(0,0,.2*(1-j)); blink(n,bl(t,ST['K']+.6))
        ty=(t<o_)*abs(math.sin(t*20))
        if t<o_: n['armR'].rotation_euler=(.06*ty,0,0); n['armL'].rotation_euler=(.06*abs(math.sin(t*20+1)),0,0)
        cset(C,(.1-.2*x,-8.8+1.0*x,3.0),(0,0,3.1),focus=(-.3,-1.5,3))
    return p
def Lx(S):
    S(world='#3a3070',ws=.45); street_night(); K,B=ninafront(); FK,FB_=frankfront(.6); light('AREA',(-2.7,11,3.2),340,'#ffb45e',4,(-2.7,6,0),2)
    c=clive((-1.0,7.3,.1),.15,'happy',arms={'R':[(-.75,-.4,1.55),(-.4,-.7,1.5)],'L':[(.8,-.35,1.6),(.55,-.85,2.25)]})
    ph=minip(*held(c,'L',(.55,-.85,2.25),(0,-.12,.28),.9),(.5,0,pi+.4),.34,'#e6fbf8'); rg=ring()
    nightlights((-1,7.3,2.6)); light('AREA',(-.5,1.5,3.2),260,'#9fbcff',3,(-1,7.3,2.6))
    C=cam((.4,-.6,2.9),(-1.2,9,3.2),40,(-1.0,7.0,3.0),2.2); tp=L("One tap, and he's in.")+.15; go=Z("One tap, and he's in.")-.35
    def p(t):
        x=frac('Lx',t); u=t-ST['Lx']; k=e(t,tp-.12,tp)-e(t,tp+.08,tp+.2); c['armL'].rotation_euler=(-.15*k,0,0)
        cc=t-tp; rg.location=(-.6,6.4,3.2) if 0<cc<.5 else (0,0,-9); s=.3+cc*2.4; rg.scale=(s,s,s)
        z=e(t,go,go+.45); c['root'].location=(-1.0-1.2*z,7.3+3.4*z,.1+.12*abs(math.sin(u*10))*(z>0)*(z<1)); c['root'].rotation_euler=(.25*z,0,.15+(pi-.15)*e(t,go-.15,go+.1)); c['root'].scale=(1-.25*z,)*3
        c['head'].rotation_euler=(.25*(1-e(t,tp,tp+.2))+jit(t,1),0,0); look(c,.3,-.6*(1-e(t,tp,tp+.2))); talk(c,.4*e(t,tp,tp+.2)); blink(c,bl(t,ST['Lx']+.4))
        cset(C,(.4-.3*x,-.6+.6*x,2.9),(-1.2,9,3.2),focus=(-1.0,7.0,3.0))
    return p
def M(S):
    ninas(S,night=True); light('AREA',(-3.5,-6,5),420,'#fff0d8',3,(0,0,2.6)); light('AREA',(3.5,1.8,5.6),220,'#ffd9a0',1.5,(0,.1,3)); lamps(2,.6)
    table((-.6,-.9,0),None,2.4,1.4); candle((.2,-.8,1.53)); c=clive((-.6,-.05,.42),0,'happy',arms={'R':[(-.85,-.4,1.65),(-.5,-.95,1.9)],'L':[(.85,-.4,1.65),(.45,-.95,1.9)]}); sit(c)
    pasta(None,(-.6,-1.05,1.53),.9,full=False); n=nina((.75,.75,.12),-.3,'happy',arms={'R':[(-.9,-.3,1.6),(-.6,-.8,1.7)],'L':[(.9,-.3,1.6),(.6,-.8,1.7)]})
    f=frank((2.0,-.5,.12),-.45,'sad',arms={'R':[(-.9,-.3,2.2),(-.85,-.6,2.95)],'L':[(.9,-.3,1.6),(.7,-.8,1.7)]}); pl=placard(*held(f,'R',(-.85,-.6,2.95),(0,-.2,.85),1.16),'RECOUNT?',(0,0,.45),.85)
    sts=[star(.24,(0,0,-9),clay('#f5b82e',.3,.2,.05)) for i in range(6)]
    C=cam((.4,-8.6,3.05),(.4,0,3.05),40,(-.3,-.8,3),2.6); a=L("He gives Nina six stars."); rc=L("Frank wants a recount.")
    def p(t):
        x=frac('M',t)
        for i,s in enumerate(sts):
            t0=a+.25+i*.13; q=pop(t,t0,.3) if t>t0 else .001; an=pi*(.92-.84*i/5); s.location=(-.95+1.1*math.cos(an),-1.5,3.7+.5*math.sin(an)+.06*math.sin(t*4+i)); s.scale=(max(.001,q),)*3; s.rotation_euler=(0,.2*math.sin(t*3+i),0)
        c['armL'].rotation_euler=(0,.2*math.sin(t*8),0); c['armR'].rotation_euler=(0,-.2*math.sin(t*8),0); talk(c,.5*e(t,a,a+.2)); c['head'].rotation_euler=(-.15+jit(t,1),0,0); blink(c,bl(t,ST['M']+.4))
        n['root'].location.z=.12+.12*abs(math.sin((t-a)*8))*e(t,a+.3,a+.5); talk(n,.6*e(t,a+.3,a+.5)); n['head'].rotation_euler=(0,0,.25)
        en=e(t,rc-.45,rc+.05); f['root'].location=(2.0+2.6*(1-en),-.5,.12+.06*abs(math.sin(t*9))*(en<1)); f['armR'].rotation_euler=(0,.18*math.sin(t*7)*en,0); talk(f,flap(t,"Frank wants a recount.")*.8); brows(f,.0,.25); f['head'].rotation_euler=(0,.06*math.sin(t*6),-.3)
        cset(C,(.4-.2*x,-8.8+.8*x,3.05),(.4,0,3.05),focus=(-.3,-.8,3))
    return p
def O(S):
    S(world='#0e2f36',ws=.5); box((40,40,.2),(0,0,-.1),clay('#0f4a4a',.6,.6,0),None,.01,wob=0); box((40,.3,30),(0,7,10),clay('#0c3a3d',.8,.6,0),None,.01,wob=0)
    n=nina((-1.05,0,0),.12,'happy',arms={'L':[(.85,-.4,1.45),(.72,-1.0,1.5)]}); c=clive((1.1,.3,0),-.15,'happy',s=.97,arms={'R':[(-.85,-.4,1.45),(-.6,-1.0,1.55)],'L':[(.85,-.3,2.1),(.8,-.5,2.75)]})
    mp=phone(*held(n,'L',(.72,-1.0,1.5),(.12,-.32,.35),.95),(-.05,.06,-.08),.32,'#fbf6ee',.8); newsite(mp)
    light('AREA',(-3.5,-7,6),900,'#ffe6c8',3,(0,0,2)); light('AREA',(4,3,6),750,'#45D9D1',2,(0,0,2.6)); light('AREA',(-4.5,3,5),260,'#ffb870',2,(0,0,2.6)); C=cam((.1,-9.6,2.3),(.1,0,1.72),38,(0,-.5,2.6),4)
    def p(t):
        u=t-ST['O']; dc=math.exp(-u*.5); n['root'].location.z=.14*abs(math.sin(u*5.2))*dc; c['root'].location.z=.10*abs(math.sin(u*5.2+.8))*dc; n['head'].rotation_euler=(0,.07*math.sin(u*4),.05); c['head'].rotation_euler=(0,-.06*math.sin(u*4),.3-.3*e(u,.9,1.2)); look(c,-.6*(1-e(u,.9,1.1)),0); blink(n,bl(u,1.2,3.4)); blink(c,bl(u,.95,2.7)); talk(n,.6)
        c['armL'].rotation_euler=(0,.15*math.sin(u*6)*dc,0)
    return p
HF.SH=SH; HF.END=END; HF.FN=dict(A=A,B=B_,C=C_,D=D,E=E_,F=F,G=G,H=H,I=I,J=J,K=K,Lx=Lx,M=M,O=O)
if __name__=='__main__':
    m=sys.argv[1]; W=int(sys.argv[2]); spp=int(sys.argv[3]); out=os.path.abspath(sys.argv[4]); os.makedirs(out,exist_ok=True); NF=int(round(END*FPS))
    if m=='stills': HF.run([(int(round(float(x)*FPS)),round(float(x)*FPS)/FPS) for x in sys.argv[5].split(',')],W,spp,out+'/%04d.jpg')
    else:
        a,b=[int(x) for x in m.split('/')]; q=[(i,i/FPS) for i in range(NF)]; HF.run(q[NF*a//b:NF*(a+1)//b],W,spp,out+'/%04d.jpg')
