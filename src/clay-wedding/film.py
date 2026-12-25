import sys,os,json,math,random
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(HERE,'..','clay-hassan'))
import film as HF, claylib as CL
from film import *
FB=HF.FB; HERE=os.path.dirname(os.path.abspath(__file__))
TL={o[0]:o[1:] for o in json.load(open(HERE+'/timing.json'))['lines']}; HF.TL=TL
def L(x): return TL[x][0]
def Z(x): return TL[x][1]
BL=[("A",None),("B","This is Mel."),("C","She's growing peonies for the wedding."),("D","Then the invite arrives."),("E","And then it got worse."),("F","She rings her sister."),("G","I looked you up."),
 ("H","So she checks her website."),("I","That was six Christmases ago."),("J","That night, she fixes it."),("K","Then, on the big day,"),("Lx","The bride wants peonies."),("M","So the owner walks over."),("N","And buys every last one."),("O","Does your website look closed?")]
SH=[(n,0 if k is None else math.floor((L(k)-.12)*FPS)/FPS) for n,k in BL]; ST=dict(SH)
END=math.ceil((Z("and I'll DM you how to get started.")+1.0)*FPS)/FPS
def nxt(n): i=[a for a,_ in SH].index(n); return SH[i+1][1] if i+1<len(SH) else END
def frac(n,t): return (t-ST[n])/(nxt(n)-ST[n])
# ---------------------------------------------------------------- people
SKIN='#e8b48f'
def mel(loc,rotz=0,mood='happy',**k):
    return person(loc,rotz=rotz,skin=SKIN,top='#f6c4d2',apron='#5f8f4e',hair='short',long=True,haircol='#b5452a',mood=mood,legs='#3d4a3a',fat=.96,**k)
def sis(loc,rotz=0,mood='happy',veil=True,**k):
    P=person(loc,rotz=rotz,skin=SKIN,top='#fbf6ee',hair='curly',haircol='#d9a441',mood=mood,legs='#f3ece0',fat=.92,**k)
    if veil:
        v=clay('#ffffff',.6,.3,.25); lathe([(.5,1.25),(.66,.9),(.8,.2),(.9,-.6),(.95,-1.2)],v,P['head'],(0,.32,.0),a0=math.radians(20),a1=math.radians(160),sy=.9,thick=.02,seg=24)
        for i in range(5): ball(.09,((i-2)*.15,-.3+.05*abs(i-2),1.38-.03*abs(i-2)),clay('#fbe9ef',.5,.3,.1),P['head'],wob=.01,seg=16)
    return P
def bloom(loc,rotz=0,mood='smug',**k):
    return person(loc,rotz=rotz,skin='#8a5636',top='#7d4fb0',apron='#2a2440',hair='short',haircol='#22170f',tache='#22170f',glasses=True,mood=mood,legs='#2a2440',fat=1.05,**k)
# ---------------------------------------------------------------- props
def T3(x,sz,loc,col,par,ext=.006,s=None,**k):
    o=text(x,sz,loc,emit(col,.25) if col!='#ffffff' else emit(col,1.0),par,font=FB,ext=ext,bev=0,**k); o.data.space_character=1.07; return o
def phone(par,loc,rot=(0,0,0),s=1,scr='#cfe2ec',se=.42):
    p=empty(loc,par,rot=rot,s=s); box((2.2,.22,4.3),(0,0,0),gloss('#15171d',.2),p,.2,wob=0); box((1.98,.04,4.0),(0,-.11,0),emit(scr,se),p,.12,wob=0); return p
def held(P,k,hd,off,f=1.0):
    p0=((-1 if k=='R' else 1)*.42*f,0,1.98); return P['arm'+k],tuple(h+o-q for h,o,q in zip(hd,off,p0))
_pr={}
def proto(kind):
    if kind in _pr: return _pr[kind]
    P=empty((0,0,-60)); g=clay('#4f8a3c',.6,.5,.03)
    if kind in ('peony','wpeony'):
        o=clay('#ee7aa3' if kind=='peony' else '#f6efe6',.6,.5,.14); i_=clay('#f8b8cf' if kind=='peony' else '#fff9f0',.6,.5,.14)
        ball(.15,(0,0,.06),i_,P,(1,1,.85),wob=.01,seg=20)
        for j in range(8): a=j*math.tau/8; ball(.15,(.17*math.cos(a),.17*math.sin(a),0),o,P,(1,.75,.8),rot=(0,0,a),wob=.015,seg=18)
        for j in range(5): a=j*math.tau/5+.3; ball(.11,(.08*math.cos(a),.08*math.sin(a),.12),i_,P,(1,.8,.8),rot=(0,0,a),wob=.01,seg=16)
        for sx in (-1,1): ball(.13,(sx*.27,0,-.1),g,P,(1,.35,.45),rot=(0,sx*.4,0),wob=.01,seg=14)
    elif kind=='bud':
        ball(.12,(0,0,0),clay('#e98aaa',.6,.4,.1),P,(1,1,1.2),wob=.01,seg=16); [ball(.08,(.07*math.cos(a),.07*math.sin(a),-.04),g,P,(1,.6,1.2),wob=0,seg=12) for a in (0,2.1,4.2)]
    elif kind=='sun':
        y=clay('#f6c22e',.6,.4,.05)
        for j in range(12): a=j*math.tau/12; ball(.1,(.2*math.cos(a),.2*math.sin(a),0),y,P,(1.5,.6,.25),rot=(0,0,a),wob=0,seg=12)
        ball(.15,(0,0,.03),clay('#6b3f1f',.8,1,.02,3),P,(1,1,.45),wob=.01,seg=16)
    elif kind=='rose':
        r=clay('#d33a4f',.5,.4,.1); ball(.13,(0,0,0),r,P,(1,1,1.05),wob=.02,seg=18); [ball(.1,(.08*math.cos(a),.08*math.sin(a),-.03),r,P,(1,.7,1),rot=(0,0,a),wob=.01,seg=14) for a in (0,1.6,3.2,4.8)]
    elif kind=='blue':
        b=clay('#7f9de8',.6,.4,.08); [ball(.07,(.09*math.cos(j*2.4)*(j/9),.09*math.sin(j*2.4)*(j/9),.25-.025*j),b,P,wob=0,seg=10) for j in range(10)]
    _pr[kind]=P; return P
def inst(kind,loc,par=None,s=1,rot=(0,0,0)):
    E=empty(loc,par,rot=rot,s=s)
    for o in proto(kind).children:
        c=o.copy(); bpy.context.collection.objects.link(c); c.parent=E; c.location=o.location.copy()
    return E
def bucket(loc,kind,n=7,s=1,par=None,h=1.3,label=None,col='#a9b2bc'):
    B=empty(loc,par,s=s); lathe([(0,0),(.42,0),(.52,.62),(.5,.66),(.4,.04),(0,.05)],gloss(col,.32),B,wob=.01); lathe([(.53,.6),(.56,.63),(.53,.66)],gloss(col,.3),B)
    st=clay('#4f8a3c',.6,.5,.03); rg=random.Random(len(kind)+n); H=[]
    for j in range(n):
        a=j*2.39+rg.random(); r=.22*math.sqrt((j+.5)/n); tx=r*math.cos(a)*1.6; ty=r*math.sin(a)*1.2; z=h+rg.uniform(-.15,.15)
        tube([(r*math.cos(a)*.6,r*math.sin(a)*.6,.3),(tx*.8,ty*.8,z*.6),(tx,ty,z)],.025,st,B); H.append(inst(kind,(tx,ty,z+.05),B,rg.uniform(.85,1.1),(-.5+ty*.6,tx*.6,rg.random()*6)))
    if label: box((.5,.03,.24),(0,-.5,.34),clay('#fbf3e0',.6,.3,0),B,.03,rot=(-.17,0,0)); text(label,.085,(0,-.53,.34),clay('#3d4a3a',.6,.3,0),B,rot=(pi/2-.17,0,0),font=FB,ext=.004,bev=0)
    return B,H
def tumble(y=2.4):
    tw=empty((-3,y,.45))
    for i in range(16):
        a=i*2.4; b=i*1.3; tube([(.42*math.cos(a+q)*math.cos(b),.42*math.sin(a+q),.42*math.cos(a+q)*math.sin(b)) for q in (0,.9,1.8,2.7,3.6)],.03,clay('#b98d4f',.8,.6,.02),tw)
    return tw
def invite(par,loc,rot=(0,0,0),s=1):
    c=empty(loc,par,rot=rot,s=s); box((1.5,.06,2.0),(0,0,0),clay('#fffaf0',.5,.25,.03),c,.05,wob=.003)
    gd=clay('#d6a640',.35,.3,.05); [box((1.32,.03,.03),(0,-.04,z),gd,c,.01,wob=0) for z in (.88,-.88)]; [box((.03,.03,1.76),(x,-.04,0),gd,c,.01,wob=0) for x in (-.64,.64)]
    text("You're invited",.15,(0,-.05,.62),clay('#3a3550',.6,.3,0),c,font=FB,ext=.006,bev=0); text('to our wedding',.11,(0,-.05,.4),clay('#3a3550',.6,.3,0),c,font=FB,ext=.006,bev=0)
    for j in range(3): inst('peony',((j-1)*.3,-.06,.08),c,.55,(pi/2,0,j))
    text('Flowers by',.11,(0,-.05,-.3),clay('#3a3550',.6,.3,0),c,font=FB,ext=.006,bev=0); text('BLOOM & CO',.2,(0,-.05,-.55),clay('#7d4fb0',.5,.3,0),c,font=FB,ext=.01,bev=.002)
    return c
# ---------------------------------------------------------------- sets
def flowershop(S,night=False,sign=True):
    S(world='#ffe9cf' if not night else '#2c3866',ws=.45 if not night else .18)
    box((14,.3,9),(0,2.6,4),clay('#f1e4cf' if not night else '#cdbfae',.8,.6,0),None,.02,wob=0)
    for i in range(19): box((.68,.12,2.0),(-6.5+i*.72,2.42,1.0),clay('#8fb38a' if i%2 else '#84a97f',.6,.5,0),None,.04,wob=.01)
    box((14,.2,.14),(0,2.36,2.05),clay('#f6efe2',.5,.4,0),None,.03)
    wd=clay('#b77c4c',.6,.5,.02)
    for x in (-2.75,2.75):
        box((2.4,.55,.12),(x,2.2,3.55),wd,None,.03)
        for j in range(3): xx=x-.75+.75*j; lathe([(0,0),(.17,0),(.21,.32),(0,.32)],clay(['#d9775a','#f2e6d4','#7fa6c9'][j],.6,.4,0),None,(xx,2.2,3.61)); inst(['peony','rose','blue'][j],(xx,2.1,4.05),None,.9,(-.4,0,j))
    if sign: box((4.0,.14,.86),(0,2.32,4.55),clay('#5f8f4e',.5,.5,0),None,.08); text("MEL'S FLOWERS",.48,(0,2.2,4.55),clay('#fbefe0',.5,.3,.05),font=FB,ext=.03,bev=.01)
    box((14,16,.2),(0,-5,-.1),clay('#c79668',.45,.6,0),None,.01,wob=0)
    box((6.5,1.0,1.35),(0,-1.15,.7),clay('#f4e8d6',.6,.5,.02),None,.08); box((6.7,1.25,.14),(0,-1.18,1.42),clay('#e8a0b6',.4,.4,.05),None,.06)
    for i in range(8): box((.06,.06,1.1),(-2.8+i*.8,-1.67,.68),clay('#e8a0b6',.4,.4,.03),None,.02)
    for x,y,k in ((-1.75,-2.35,'peony'),(1.8,-2.4,'sun'),(-2.75,-1.8,'wpeony'),(2.85,-1.8,'rose')): bucket((x,y,0),k,7,1.0,h=1.55)
    for x in (-1.9,1.9): tube([(x,-.2,8),(x,-.2,6.3),(x,-.2,5.9)],.015,gloss('#333333'),None); lathe([(0,0),(.32,.05),(.38,.3),(0,.3)],clay('#d9775a',.6,.4,0),None,(x,-.2,5.6)); [tube([(x+.25*math.cos(a),-.2+.25*math.sin(a),5.85),(x+.45*math.cos(a),-.2+.4*math.sin(a),5.6),(x+.5*math.cos(a),-.2+.45*math.sin(a),5.1)],.05,clay('#5d9a49',.7,.6,0)) for a in (0,1.3,2.6,3.9,5.2)]
def bloomshop(S):
    S(world='#3a2a5a',ws=.35); box((14,.3,9),(0,2.6,4),clay('#5b3f86',.8,.6,0),None,.02,wob=0)
    for i in range(19): box((.68,.12,2.0),(-6.5+i*.72,2.42,1.0),clay('#43306a' if i%2 else '#3d2c62',.6,.5,0),None,.04,wob=.01)
    text('BLOOM & CO',.62,(0,2.3,4.55),emit('#ff86d6',4),font=FB); tube([(-2.2,2.35,4.05),(0,2.35,4.05),(2.2,2.35,4.05)],.035,emit('#ff86d6',4))
    box((14,16,.2),(0,-5,-.1),clay('#2f2638',.45,.6,0),None,.01,wob=0)
    box((6.5,1.0,1.35),(0,-1.15,.7),clay('#2a2440',.6,.5,.02),None,.08); box((6.7,1.25,.14),(0,-1.18,1.42),clay('#c9a2f0',.4,.4,.05),None,.06)
    lamps(3,.8,'#ffb3e6')
def street(day=True):
    ground(); clouds(); blocks(True); daylight(0,-1)
def bloomfront(day=True,glow=1): return store((0,11.2,0),0,'BLOOM & CO','#2a2440','#c9a2f0','#ff86d6',['#5b3f86','#4f3878','#674a94'],day,glow=glow)
def melfront():
    K,B=store((0,11.2,0),0,"MEL'S FLOWERS",'#3d5a35','#e8a0b6',None,['#e8d6bf','#dcc7ad','#f0e0c8'],True,sg=.88,glow=0)
    o=empty((-1.9,10.95,1.7)); box((1.5,.08,.62),(0,0,0),emit('#45D9D1',1.6),o,.06,wob=0); text('OPEN',.42,(0,-.06,0),emit('#ffffff',2),o,font=FB,ext=.01,bev=0)
    for x in (-2.6,2.6): bucket((x,9.6,0),'peony' if x<0 else 'sun',6,1.0,h=1.4)
    return K,B
# ---------------------------------------------------------------- shots
def A(S):
    flowershop(S); lamps(3,.9); light('AREA',(-3.5,-6,5),360,'#fff0d8',3,(-.3,0,2.5)); light('AREA',(3.5,1.8,5.6),170,'#ffd9a0',1.5,(.4,.1,3))
    m=mel((0,.15,.12),0,'shock',arms={'R':[(-.95,-.3,1.4),(-.64,-.9,1.75)],'L':[(.95,-.3,1.4),(.64,-.9,1.75)]})
    iv=invite(m['root'],(0,-1.0,2.0),(.12,0,0),.62); pf=inst('peony',(.85,-1.2,2.2),None,1.0,(-1,0,0)); pp=[ball(.07,(0,0,-9),clay('#ee7aa3',.6,.5,.1),None,(1,.4,.8),wob=0,seg=12) for i in range(8)]
    C=cam((0,-7.6,3.0),(0,0,3.0),40,(0,-.9,2.9),2.4)
    def p(t):
        x=frac('A',t); z=max(1.48,2.2-1.8*t*t); pf.location=(.85+.25*t,-1.25,z); pf.rotation_euler=(-1+2.5*t,.8*t,t)
        for i,o in enumerate(pp): c=(t*.55+i/8)%1; o.location=(-1.6+(i%4)*1.05+.2*math.sin(t*2+i),-1.6-.3*(i%2),5.2-4.2*c); o.rotation_euler=(t*3+i,t*2,i)
        m['head'].rotation_euler=(.04+jit(t,1),.05*math.sin(t*9)*e(t,0,.3),0); look(m,0,-.7+.7*e(t,1.6,1.9)); brows(m,.1); talk(m,.35+.3*abs(math.sin(t*7))*(t>1.9)); blink(m,bl(t,1.5,3.4)); iv.rotation_euler=(.12+.04*math.sin(t*14),0,.03*math.sin(t*11))
        m['root'].location.z=.12+.02*abs(math.sin(t*12)); cset(C,(0,-7.8+1.4*x,3.0),(0,0,3.0+.05*x),focus=(0,-.9,2.9))
    return p
def B_(S):
    flowershop(S); lamps(3,.9); light('AREA',(-3.5,-6,5),340,'#fff0d8',3,(-.3,0,2.5)); light('AREA',(3.5,1.8,5.6),170,'#ffd9a0',1.5,(.4,.1,3))
    m=mel((-.3,.15,.12),.15,'happy',arms={'R':[(-.9,-.25,1.5),(-.7,-.85,1.65)],'L':[(.9,-.35,1.7),(.85,-.85,2.25)]})
    bq=empty((0,0,0),m['handL']); [inst(['peony','wpeony','rose','peony','blue','wpeony','peony'][j],(.35*math.cos(j*.9)*(j>0),-.25,-.7+.3*math.sin(j*1.7)*(j>0)+.2*(j>3)),bq,.9,(pi/2-.3,0,j)) for j in range(7)]
    tube([(0,-.1,-.2),(0,-.15,.3)],.12,clay('#5d9a49',.7,.5,0),bq); sc=empty((0,0,0),m['handR']); [box((.05,.03,.45),(sx*.04,-.15,-.35),gloss('#c9ccd2',.2),sc,.02,rot=(0,sx*.25,0)) for sx in (-1,1)]
    C=cam((.2,-8.4,3.0),(.1,0,3.0),40,(-.3,-.5,3),2)
    def p(t):
        x=frac('B',t); u=t-ST['B']; sn=abs(math.sin(u*9)); m['armR'].rotation_euler=(.12*sn,0,.1*sn); sc.rotation_euler=(0,.25*sn,0)
        a=L("She does wedding flowers."); g=e(t,a,a+.3); m['head'].rotation_euler=(-.04+jit(t,1),.06*math.sin(u*3),.25-.25*g+.15*math.sin(u*2)*(1-g)); look(m,.7*(1-g),-.3*(1-g)); brows(m,.04+.04*g); blink(m,bl(t,ST['B']+.6,a+1)); m['root'].location.z=.12+.03*abs(math.sin(u*3.5)); m['armL'].rotation_euler=(-.25*g,0,.08*math.sin(u*4))
        cset(C,(.35-.4*x,-8.6+1.2*x,3.0),(.1,0,3.05),focus=(-.3,-.5,3))
    return p
def C_(S):
    S(world='#26305e',ws=.2); box((14,.3,9),(0,2.6,4),clay('#3d4a74',.8,.6,0),None,.02,wob=0); box((14,16,.2),(0,-5,-.1),clay('#5a4636',.45,.6,0),None,.01,wob=0)
    wd=clay('#9a6a42',.6,.5,.02); pots=[]
    box((6.4,1.1,.14),(0,-.9,.9),wd,None,.04); [box((.14,1.0,.9),(x,-.9,.45),wd,None,.03) for x in (-3.1,3.1)]
    box((6.4,1.1,.14),(0,1.1,3.3),wd,None,.04); [box((.14,1.0,3.3),(x,1.1,1.65),wd,None,.03) for x in (-3.1,3.1)]
    for row,(y,z) in enumerate(((-.9,.97),(1.1,3.37))):
        for j in range(9):
            x=-2.8+j*.7; lathe([(0,0),(.2,0),(.25,.38),(.27,.4),(0,.39)],clay('#c9724e',.7,.5,0),None,(x,y,z)); tube([(x,y,z+.35),(x+.02,y,z+.7),(x,y-.05,z+1.0)],.03,clay('#4f8a3c',.6,.5,.03));
            pots.append((inst('bud',(x,y-.05,z+1.05),None,1.0),inst('peony',(x,y-.05,z+1.07),None,1.0,(-.55,0,j)),.45*(j+row*9)/18+.2*row))
    m=mel((-.75,-2.9,0),.3,'happy',s=.95,arms={'R':[(-.7,-.35,1.7),(-.12,-.72,2.62)],'L':[(.9,-.3,1.6),(.95,-.7,1.9)]})
    wc=empty((0,-.05,-.3),m['handL']); lathe([(0,0),(.25,0),(.27,.4),(0,.4)],clay('#7fb8a4',.4,.4,0),wc); tube([(.2,0,.15),(.6,0,.45),(.8,0,.55)],.04,clay('#7fb8a4',.4,.4,0),wc)
    L1=light('SPOT',(0,-3,7),1600,'#ffd9a0',.6,(0,0,1.5),spot=70); light('AREA',(-.5,-7.5,3.6),170,'#ffd9b0',3,(-.75,-2.9,3.1)); light('AREA',(-4,-6,4),180,'#8fa8ff',3,(-1,-2,2)); light('AREA',(3,-4,3),120,'#ffc58a',2,(0,0,2))
    C=cam((.6,-10.5,3.0),(.2,-1,2.6),40,(-.75,-2.9,2.8),2.8); a=L("She's growing peonies for the wedding.")
    def p(t):
        x=frac('C',t)
        for bd,pe,d in pots: k=pop(t,a+.25+d*1.6*(nxt('C')-a)/2.6,.35) if t>a+.25+d*1.6*(nxt('C')-a)/2.6 else .001; pe.scale=(max(.001,k),)*3; bd.scale=(max(.001,1-min(1,k)),)*3
        s=L("In secret."); h=e(t,s-.15,s+.15); m['armR'].rotation_euler=(1.3*(1-h),0,0); m['head'].rotation_euler=(.0,.05*math.sin(t*3),-.25+.55*h); look(m,.8*h-.4*(1-h),.1); brows(m,.06*h); blink(m,bl(t,ST['C']+.7,s+.6)); wc.rotation_euler=(0,.35*(1-h)*abs(math.sin(t*2)),0)
        cset(C,(.5-.4*x,-10.5+1.3*x,3.0),(.0,-1,2.6),focus=(-.75,-2.9,2.8))
    return p
def D(S):
    flowershop(S); lamps(3,.9); light('AREA',(-3.5,-6,5),360,'#fff0d8',3,(-.3,0,2.5)); light('AREA',(3.5,1.8,5.6),170,'#ffd9a0',1.5,(.4,.1,3))
    m=mel((0,.4,.12),0,'happy',arms={'R':[(-.85,-.35,1.5),(-.5,-.95,1.6)],'L':[(.85,-.35,1.5),(.5,-.95,1.6)]})
    ev=empty((0,-1.6,1.55)); box((1.7,.06,1.15),(0,0,0),clay('#f7d6df',.5,.3,.03),ev,.05,wob=.003); fl=empty((0,.0,.55),ev); box((1.7,.05,.8),(0,0,-.4),clay('#efc3d0',.5,.3,.03),fl,.04,wob=.003); ball(.12,(0,-.05,-.75),clay('#c4322c',.4,.3,0),fl,(1,.4,1),wob=0)
    iv=invite(None,(0,-1.75,1.5),(0,0,0),.95)
    C=cam((0,-7.4,2.75),(0,0,2.75),40,(0,-1.6,2.5),2.6); a=L("Then the invite arrives."); b=L("Flowers by Bloom and Co.")
    def p(t):
        x=frac('D',t); sl=e(t,ST['D'],a+.55); ev.location=(-3.8+3.8*sl,-1.6,1.55+.6*math.sin(sl*pi)); ev.rotation_euler=(0,-.6*(1-sl),0)
        o=e(t,a+.65,a+.95); fl.rotation_euler=(-2.6*o,0,0); u=pop(t,a+.95,.45) if t>a+.95 else .001; iv.location=(0,-1.8,1.5+.5*min(1.05,u)); iv.scale=(.95*max(.001,u),)*3; ev.location.z-=.0
        g=e(t,b-.05,b+.2); m['head'].rotation_euler=(.18-.1*g+jit(t,1),0,0); look(m,0,-.85+.5*g); brows(m,.02+.1*g); talk(m,.6*g*(1-e(t,b+.9,b+1.1))); blink(m,bl(t,a+.3)); m['root'].location.z=.12-.1*g; m['root'].scale=(1,1,1+.04*g)
        cset(C,(0,-7.6+.9*x,2.75),(0,0,2.8),focus=(0,-1.6,2.5))
    return p
def E_(S):
    S(world='#7cc3ee',ws=.9); street(); K,B=bloomfront(True); light('AREA',(1.5,11,3.6),260,'#ffb3e6',6,(0,6,0),2)
    o=bloom((1.0,9.0,.1),.0,'smug',arms={'R':[(-.85,-.1,2.3),(-1.05,-.15,2.95)]}); m=mel((-.7,3.0,.1),pi-.3,'sad',s=.95)
    for x in (-2.4,2.4): bucket((x,9.6,0),'wpeony',6,1.0,h=1.4,col='#9a86c4')
    C=cam((.4,-7.6,3.3),(.4,6,3.4),40,(0,8.7,2.5),2.2); a=L("And then it got worse.")
    def p(t):
        u=t-ST['E']; dr=pop(t,ST['E']+.15,.4); B.location.z=4.75+5*(1-min(1,dr)) if dr<1 else 4.75; B.rotation_euler[1]=.06*math.sin((t-ST['E']-.55)*16)*math.exp(-4*max(0,t-ST['E']-.55)) if t>ST['E']+.55 else 0
        o['armR'].rotation_euler=(0,.25*math.sin(u*12),0); o['head'].rotation_euler=(0,.06*math.sin(u*6),0); talk(o,.5); o['root'].location.z=.1+.05*abs(math.sin(u*6))
        m['head'].rotation_euler=(jit(t,1)-.05,0,.12-.3*e(t,ST['E']+.2,ST['E']+.5)); m['head'].location.z=2.42-.07*e(t,ST['E']+1,ST['E']+1.3)
        x=frac('E',t); cset(C,(.4,-7.9+2.2*x,3.35),(.4+.1*x,6,3.4),focus=(0,8.7,2.5))
    return p
def F(S):
    flowershop(S); lamps(3,.9); light('AREA',(-3.5,-6,5),360,'#fff0d8',3,(-.3,0,2.5)); light('AREA',(3.5,1.8,5.6),170,'#ffd9a0',1.5,(.4,.1,3))
    m=mel((0,.15,.12),.05,'sad',arms={'R':[(-.95,-.15,1.85),(-.78,-.42,2.78)],'L':[(.95,-.3,1.5),(.7,-.75,1.25)]}); ph=box((.16,.3,.55),(.12,-.1,-.15),gloss('#111318',.2),m['handR'],.04)
    iv=invite(None,(1.25,-1.45,1.53),(-1.35,0,.35),.6)
    C=cam((-.2,-7.6,3.15),(0,0,3.1),40,(0,-.5,3),2.2); a=L("Why didn't you ask me?")
    def p(t):
        x=frac('F',t); g=e(t,a-.05,a+.15); talk(m,flap(t,"Why didn't you ask me?")*.95); m['head'].rotation_euler=(-.05*g+jit(t,1),.08*math.sin(t*7)*g,-.08); brows(m,-.02+.11*g,.0); look(m,.25,-.1); blink(m,bl(t,ST['F']+.5,a+1.2))
        m['armL'].rotation_euler=(0,-.45*g*abs(math.sin(t*6)),-.3*g*abs(math.sin(t*6))); m['root'].location.z=.12+.04*g*abs(math.sin(t*7))
        cset(C,(-.2+.2*x,-7.8+1.0*x,3.15),(0,0,3.12),focus=(0,-.5,3))
    return p
def G(S):
    S(world='#e3d6f2',ws=.55); box((14,.3,9),(0,2.6,4),clay('#c9b6e6',.8,.6,0),None,.02,wob=0); box((14,16,.2),(0,-5,-.1),clay('#e9dccd',.45,.6,0),None,.01,wob=0)
    for i in range(10): box((.08,.06,9),(-5.4+i*1.2,2.42,4),clay('#bba6dc',.8,.6,0),None,.02,wob=0)
    mr=lathe([(0,0),(1.0,0),(1.0,.08),(0,.08)],gloss('#cfe0ec',.04),None,(1.6,2.4,3.0),sy=1.0,wob=0); mr.rotation_euler=(pi/2,0,0); mr.scale=(.85,1.25,1)
    fr=lathe([(.98,0),(1.1,0),(1.1,.14),(.98,.14)],clay('#d6a640',.35,.3,.05),None,(1.6,2.45,3.0),wob=.01); fr.rotation_euler=(pi/2,0,0); fr.scale=(.85,1.25,1)
    s=sis((-.35,0,.0),.1,'sad',arms={'R':[(-.88,-.15,1.85),(-.7,-.42,2.78)],'L':[(.85,-.2,1.5),(.5,-.65,1.35)]}); ph=box((.16,.3,.55),(.12,-.1,-.15),gloss('#111318',.2),s['handR'],.04)
    for x in (-2.3,): bucket((x,-1.4,0),'wpeony',6,1.0,h=1.6)
    lt=[light('AREA',(-3.5,-6,5),420,'#fff0f0',3,(0,0,2.6)),light('AREA',(3.5,2,5.6),200,'#ffd9e8',1.5,(0,0,3))]
    C=cam((.4,-8.0,3.1),(.2,0,3.15),40,(-.35,-.5,3),2.2); a=L("I thought you'd closed down.")
    def p(t):
        x=frac('G',t); talk(s,flap(t,"I looked you up.","I thought you'd closed down.")*.7); g=e(t,a,a+.3); s['head'].rotation_euler=(.08+.06*g+jit(t,1),.04*math.sin(t*4),.15*math.sin(t*1.5)-.1*g); look(s,-.4,-.3-.3*g); brows(s,.02+.05*g,.15); blink(s,bl(t,ST['G']+.6,a+.8))
        s['armL'].rotation_euler=(0,0,.06*math.sin(t*5)); s['root'].location.z=.03*abs(math.sin(t*3)); cset(C,(.4-.3*x,-8.2+1.0*x,3.1),(.1,0,3.15),focus=(-.35,-.5,3))
    return p
def oldsite(ph):
    T3("MEL'S FLOWERS",.2,(0,-.15,1.62),'#8a8f96',ph); box((1.85,.03,.42),(0,-.135,1.62),emit('#d9d4c6',.45),ph,.02,wob=0)
    for j,(x,z) in enumerate(((-.48,.95),(.48,.95))):
        box((.82,.03,.62),(x,-.14,z),emit('#c8c3b5',.45),ph,.03,wob=0); xm=clay('#b0443a',.5,.3,0); [box((.42,.02,.05),(x,-.165,z),xm,ph,.01,rot=(0,a,0),wob=0) for a in (.75,-.75)]
    bn=empty((0,-.16,.05),ph); box((1.8,.04,.78),(0,0,0),emit('#f7e7c7',.5),bn,.04,wob=0); T3('Closed for',.2,(0,-.04,.17),'#b0443a',bn); T3('Christmas!',.24,(0,-.04,-.1),'#b0443a',bn); T3('Back soon :)',.14,(0,-.04,-.31),'#6a6f76',bn)
    [box((1.6,.03,.11),(0,-.14,-.65-.24*i),emit('#cfcabb',.4),ph,.03,wob=0) for i in range(3)]
    wb=clay('#f4f4f4',.7,.2,.1)
    for sx in (-1,1): [tube([(sx*1.0,-.2,1.95-.0*i),(sx*(1.0-.25*(i+1)),-.21,1.95-.25*(i+1)*.3),(sx*(1.0-.0),-.2,1.95-.25*(i+1))],.008,wb,ph) for i in range(4)]; [tube([(sx*1.0,-.2,1.95),(sx*(1.0-.32*r*math.cos(a)),-.2,1.95-.32*r*math.sin(a))],.007,wb,ph) for r in (1,) for a in (.2,.7,1.2)]
    return bn
def H(S):
    flowershop(S,night=True); lamps(1,.5,y=-.7); light('AREA',(-4,-6,5),200,'#9fbcff',3,(0,0,2.6)); light('AREA',(3,-4,3),140,'#ffc58a',2,(0,0,2.6))
    m=mel((0,.15,.12),0,'happy',arms={'R':[(-.85,-.35,1.5),(-.35,-.95,1.85)],'L':[(.85,-.35,1.5),(.3,-.95,1.85)]})
    ph=phone(None,(0,-1.75,1.95),(-.55,0,0),.3,'#e6e1d3',.7); bn=oldsite(ph); lt=light('AREA',(0,-2.3,2.6),60,'#e6e1d3',.6,(0,0,3))
    C=cam((0,-7.2,2.9),(0,0,2.95),40,(0,-1.2,2.8),2.4); a=L("Closed for Christmas.")
    def p(t):
        x=frac('H',t); g=e(t,a-.1,a+.2); m['head'].rotation_euler=(.22-.05*g+jit(t,1),0,0); look(m,0,-.9); brows(m,.0+.1*g); blink(m,bl(t,ST['H']+.5)); talk(m,.5*e(t,a+.1,a+.3)*(1-e(t,a+1.5,a+1.7))); m['root'].location.z=.12-.06*g
        ph.location=(0,-1.75,1.95+.04*math.sin(t*3)); s=1+.08*math.sin(max(0,min(1,(t-a)/.3))*pi); bn.scale=(s,s,s)
        cset(C,(0,-7.4+1.6*x,2.9-.2*x),(0,-.4*x,2.95-.1*x),focus=(0,-1.4,2.8))
    return p
def I(S):
    S(world='#2a3a6a',ws=.4); box((40,.3,30),(0,4,8),clay('#3d4f86',.8,.6,0),None,.01,wob=0); ph=phone(None,(0,0,3.0),(-.05,0,0),1.12,'#e6e1d3',.7); bn=oldsite(ph)
    st=empty((0,-.2,-1.3),ph); T3('Posted',.16,(0,-.04,.1),'#6a6f76',st); T3('Dec 2020',.34,(0,-.04,-.22),'#b0443a',st)
    sp=empty((0,0,0)); ball(.13,(0,0,0),clay('#15151a',.5,.3,0),sp,(1,.9,1.1)); ball(.08,(0,0,.15),clay('#15151a',.5,.3,0),sp); [tube([(0,0,0),(sx*.18,0,.08*j-.06),(sx*.3,0,-.12+.08*j)],.018,clay('#15151a',.5,.3,0),sp) for sx in (-1,1) for j in range(4)]
    [ball(.03,(sx*.04,-.07,.18),emit('#ffffff',1),sp,wob=0,seg=8) for sx in (-1,1)]; th=tube([(0,0,0),(0,0,1)],.006,clay('#f4f4f4',.5,.2,.1),None)
    light('AREA',(-3.5,-6,6),420,'#fff0d8',3,(0,0,3)); light('AREA',(4,1,6),300,'#8fa8ff',2,(0,0,3))
    C=cam((0,-8.0,3.0),(0,0,3.0),40,(0,-.3,3),3); a=L("That was six Christmases ago.")
    def p(t):
        x=frac('I',t); u=pop(t,a+.45,.4) if t>a+.45 else .001; st.scale=(1.12*max(.001,u),)*3; st.rotation_euler=(0,-.12,0)
        d=e(t,ST['I'],ST['I']+.9); z=7.2-3.5*d+.08*math.sin(t*5); sp.location=(1.0,-.55,z); sp.rotation_euler=(0,0,.3*math.sin(t*3)); th.location=(1.0,-.55,z+.15); th.scale=(1,1,max(.01,7-z))
        cset(C,(0,-8.3+1.4*x,3.0),(0,0,3.0),focus=(0,-.3,3))
    return p
def newsite(ph):
    N=empty((0,0,0),ph); T3("MEL'S FLOWERS",.21,(0,-.15,1.62),'#5f8f4e',N); box((1.85,.03,.42),(0,-.135,1.62),emit('#fbe3ea',.8),N,.02,wob=0)
    fr=box((1.8,.03,1.05),(0,-.14,.9),emit('#fff7ef',.8),N,.04,wob=0)
    for j in range(7): inst(['peony','wpeony','peony','rose','peony','wpeony','peony'][j],(-.72+.24*j,-.25,.9+.18*math.sin(j*2.1)),N,.85,(pi/2-.2,0,j))
    pl=empty((0,-.17,.05),N); box((1.5,.05,.42),(0,0,0),clay('#1aa6a0',.4,.2,0),pl,.2,wob=0); T3('OPEN TODAY',.19,(0,-.04,0),'#ffffff',pl)
    b2=empty((0,-.17,-.55),N); box((1.5,.05,.36),(0,0,0),clay('#e8a0b6',.4,.2,0),b2,.18,wob=0); T3('Order flowers',.15,(0,-.04,0),'#ffffff',b2)
    [box((1.6,.03,.1),(0,-.14,-1.0-.22*i),emit('#f0e6dc',.5),N,.03,wob=0) for i in range(3)]
    return N,pl
def J(S):
    flowershop(S,night=True); lamps(1,.5,y=-.7); light('AREA',(-4,-6,5),240,'#9fbcff',3,(0,0,2.6)); light('AREA',(3,-4,3),160,'#ffc58a',2,(0,0,2.6))
    m=mel((1.25,-.6,.12),-.35,'happy',s=.9,arms={'R':[(-.85,-.2,2.2),(-1.0,-.35,2.95)],'L':[(.85,-.2,2.2),(1.0,-.35,2.95)]})
    ph=phone(None,(-.55,-2.2,2.9),(-.06,0,.12),.62,'#fff4ee',.8); O=empty((0,0,0),ph); old=oldsite(O) and O; [o for o in ()]
    N,pl=newsite(ph); sts=[star(.12,(0,0,-9),clay('#f5b82e',.3,.2,.05)) for i in range(12)]; light('AREA',(-.5,-4,3),120,'#fff4ee',1,(-.5,-2,3))
    C=cam((0,-8.6,3.0),(0,0,3.1),40,(-.3,-1.5,3),3); a=L("That night, she fixes it."); f=L("Fresh photos."); o_=L("Open today.")
    def p(t):
        x=frac('J',t); w=e(t,a+.5,f+.1); sw=w<.5; O.scale=(1,1,1) if sw else (.001,)*3; N.scale=(.001,)*3 if sw else (1,1,1); ph.rotation_euler=(-.06,0,.12+pi*w)
        if not sw: ph.rotation_euler[2]=.12+pi*w-pi
        r=pop(t,o_-.05,.4) if t>o_-.05 else .001; pl.scale=(max(.001,r),)*3
        for i,s in enumerate(sts): c=t-o_; an=i*math.tau/12; s.location=(-.55+2.2*c*math.cos(an),-2.8,3.0+2.4*c*math.sin(an)-1.2*c*c); s.scale=(max(.001,1-c/.9),)*3 if c>0 else (.001,)*3; s.rotation_euler=(c*5,c*4+i,0)
        j=e(t,o_,o_+.2); m['root'].location.z=.12+.25*abs(math.sin((t-o_)*9))*j*(1-e(t,o_+1,o_+1.4)); m['armL'].rotation_euler=(0,.25*math.sin(t*10)*j,0); m['armR'].rotation_euler=(0,-.25*math.sin(t*10)*j,0); talk(m,.7*j); look(m,-.7*(1-j),-.3*(1-j)); m['head'].rotation_euler=(0,0,.2*(1-j)); blink(m,bl(t,ST['J']+.6))
        cset(C,(.1-.2*x,-8.8+1.0*x,3.0),(0,0,3.1),focus=(-.3,-1.5,3))
    return p
def K(S):
    bloomshop(S); light('AREA',(-3.5,-6,5),380,'#ffe6f4',3,(0,0,2.6)); light('AREA',(3.5,2,5.6),240,'#ff9ad8',1.5,(0,0,3))
    o=bloom((0,.15,.12),0,'shock',arms={'R':[(-1.05,-.1,2.1),(-.85,-.35,2.85)],'L':[(1.05,-.1,2.1),(.85,-.35,2.85)]})
    bk=[bucket((x,y,0),'bud',0,1.0,col='#9a86c4')[0] for x,y in ((-1.7,-2.3),(1.75,-2.35),(-2.8,-1.8),(2.85,-1.8))]
    C=cam((0,-8.4,3.1),(0,0,3.1),40,(0,-.5,3),2.4); a=L("Bloom and Co panics.")
    def p(t):
        x=frac('K',t); g=e(t,a-.1,a+.1); o['armR'].rotation_euler=(1.5*(1-g),.15*math.sin(t*20)*g,0); o['armL'].rotation_euler=(1.5*(1-g),-.15*math.sin(t*20)*g,0); o['head'].rotation_euler=(.05,0,.45*math.sin((t-ST['K'])*5)*(1-g)+.12*math.sin(t*13)*g); talk(o,.9*g); brows(o,.1*g); look(o,.7*math.sin(t*5)*(1-g),-.3); blink(o,bl(t,ST['K']+.4))
        o['root'].location.z=.12+.1*g*abs(math.sin(t*9)); cset(C,(0,-8.8+2.0*x,3.1),(0,0,3.2),focus=(0,-.5,3))
    return p
def Lx(S):
    bloomshop(S); light('AREA',(-3.5,-6,5),380,'#ffe6f4',3,(0,0,2.6)); light('AREA',(3.5,2,5.6),240,'#ff9ad8',1.5,(0,0,3))
    B,_=bucket((0,-1.25,1.49),'bud',0,1.3,label='PEONIES',col='#9a86c4'); lf=ball(.12,(0,0,0),clay('#6f8a3c',.6,.5,0),None,(1,.25,.5),wob=.01)
    o=bloom((0,.6,.12),0,'sad',arms={'R':[(-.9,-.3,1.5),(-.55,-.95,1.6)],'L':[(.9,-.3,1.5),(.55,-.95,1.6)]})
    C=cam((0,-7.6,3.0),(0,0,2.8),40,(0,-1.25,2.2),2.2); a=L("They've got none.")
    def p(t):
        x=frac('Lx',t); o['head'].rotation_euler=(.35+jit(t,1),0,0); look(o,0,-.9); brows(o,.0,.18); blink(o,bl(t,a+.4)); lf.location=(.12*math.sin(t*2),-1.25,1.62+.03*math.sin(t*3)); lf.rotation_euler=(0,t,.4)
        cset(C,(0,-7.8+.9*x,3.0+.2*x),(0,0,2.8),focus=(0,-1.25,2.2))
    return p
def M(S):
    S(world='#7cc3ee',ws=.9); street(); K_,B=melfront(); light('AREA',(1.5,11,3.6),220,'#ffd9a0',6,(0,6,0),2)
    o=bloom((0,0,-.18),pi-.2,'sad',arms={'R':[(-.88,-.05,1.45),(-.78,-.25,.98)],'L':[(.88,-.05,1.45),(.78,-.25,.98)]}); m=mel((1.4,9.6,.1),.0,'smug',arms={'L':[(.85,-.2,1.6),(.85,-.55,2.1)]})
    C=cam((2.2,-4.6,2.9),(0,7,3.4),40,(0,3,2.6),3)
    def p(t):
        u=t-ST['M']; y=1.0+u*1.75; w=u*8.2; o['root'].location=(.1+.08*u,y,-.18+.10*abs(math.cos(w))); sw=math.sin(w); o['legL'].rotation_euler=(.62*sw,0,0); o['legR'].rotation_euler=(-.62*sw,0,0); o['armL'].rotation_euler=(-.55*sw,0,0); o['armR'].rotation_euler=(.55*sw,0,0); o['root'].rotation_euler=(.05,.05*sw,pi-.2)
        m['head'].rotation_euler=(0,.05,-.1); m['armL'].rotation_euler=(0,.2*math.sin(t*9),0); blink(m,bl(t,ST['M']+1.4)); x=frac('M',t)
        cset(C,(2.2-.6*x,-4.6+2.5*x,2.9),(0,7+.5*x,3.4),focus=(0,y+.5,2.6))
    return p
def N(S):
    flowershop(S); lamps(3,.9); light('AREA',(-3.5,-6,5),360,'#fff0d8',3,(-.3,0,2.5)); light('AREA',(3.5,1.8,5.6),170,'#ffd9a0',1.5,(.4,.1,3))
    m=mel((1.2,.45,.12),-.2,'smug',s=.95,arms={'L':[(.85,-.2,2.2),(1.0,-.35,2.95)]}); o=bloom((-.85,-.55,0),.3,'shock',s=.95,arms={'R':[(-.95,-.45,1.6),(-.5,-1.0,1.85)],'L':[(.95,-.45,1.6),(.5,-1.0,1.85)]})
    pile=empty((-.85,-1.55,1.85)); rg=random.Random(5); pl=[]
    for j in range(34): a=j*2.4; r=.55*math.sqrt((j%12+.5)/12); pl.append((inst('peony',(r*math.cos(a)*1.2,.15*r*math.sin(a),.15*(j//6)+.1*math.sin(j)),pile,.95,(-.8+rg.uniform(-.4,.4),rg.uniform(-.4,.4),rg.random()*6)),j))
    C=cam((0,-8.2,3.0),(0,0,3.1),40,(-.4,-.8,3),2.6); a=L("And buys every last one.")
    def p(t):
        x=frac('N',t)
        for q,j in pl: k=pop(t,a+.05+.03*j,.25) if t>a+.05+.03*j else .001; q.scale=(.95*max(.001,k),)*3
        wb=.06*math.sin(t*5)*e(t,a+.6,a+1); pile.rotation_euler=(0,wb,0); o['root'].rotation_euler=(0,wb*.7,.3); o['root'].location.x=-.85+.08*math.sin(t*5)*e(t,a+.6,a+1); o['head'].rotation_euler=(.05,0,-.2); look(o,.5,.2); brows(o,.09)
        m['armL'].rotation_euler=(0,.25*math.sin(t*9),0); talk(m,.4*abs(math.sin(t*4))); m['head'].rotation_euler=(0,.05,.25); look(m,-.6,0); blink(m,bl(t,a+1.0)); blink(o,bl(t,ST['N']+.3))
        cset(C,(0,-8.4+1.0*x,3.0),(0,0,3.1),focus=(-.4,-.8,3))
    return p
def O(S):
    S(world='#0e2f36',ws=.5); box((40,40,.2),(0,0,-.1),clay('#0f4a4a',.6,.6,0),None,.01,wob=0); box((40,.3,30),(0,7,10),clay('#0c3a3d',.8,.6,0),None,.01,wob=0)
    m=mel((-1.05,0,0),.12,'happy',arms={'L':[(.85,-.4,1.45),(.72,-1.0,1.5)]}); s=sis((1.1,.3,0),-.15,'happy',arms={'R':[(-.85,-.4,1.45),(-.6,-1.0,1.55)]},s=.97)
    bq=empty((0,-.15,-.55),s['handR']); [inst(['peony','wpeony','peony','peony','wpeony','peony','peony'][j],(.3*math.cos(j*.9)*(j>0),-.15,.3*math.sin(j*1.7)*(j>0)+.15*(j>3)),bq,.85,(pi/2-.2,0,j)) for j in range(7)]
    mp=phone(*held(m,'L',(.72,-1.0,1.5),(.12,-.32,.35),.96),(-.05,.06,-.08),.32,'#fff4ee',.8); newsite(mp)
    light('AREA',(-3.5,-7,6),900,'#ffe6c8',3,(0,0,2)); light('AREA',(4,3,6),750,'#45D9D1',2,(0,0,2.6)); light('AREA',(-4.5,3,5),260,'#ffb870',2,(0,0,2.6)); C=cam((.1,-9.6,2.3),(.1,0,1.72),38,(0,-.5,2.6),4)
    def p(t):
        u=t-ST['O']; dc=math.exp(-u*.5); m['root'].location.z=.14*abs(math.sin(u*5.2))*dc; s['root'].location.z=.10*abs(math.sin(u*5.2+.8))*dc; m['head'].rotation_euler=(0,.07*math.sin(u*4),.05); s['head'].rotation_euler=(0,-.06*math.sin(u*4),.35-.35*e(u,.9,1.2)); look(s,-.6*(1-e(u,.9,1.1)),0); blink(m,bl(u,1.2,3.4)); blink(s,bl(u,.95,2.7)); talk(m,.6)
    return p
HF.SH=SH; HF.END=END; HF.FN=dict(A=A,B=B_,C=C_,D=D,E=E_,F=F,G=G,H=H,I=I,J=J,K=K,Lx=Lx,M=M,N=N,O=O)
_r0=HF.reset if hasattr(HF,'reset') else None
_oldreset=CL.reset
def _reset(): _oldreset(); _pr.clear()
HF.reset=_reset
if __name__=='__main__':
    m=sys.argv[1]; W=int(sys.argv[2]); spp=int(sys.argv[3]); out=os.path.abspath(sys.argv[4]); os.makedirs(out,exist_ok=True); NF=int(round(END*FPS))
    if m=='stills': HF.run([(int(round(float(x)*FPS)),round(float(x)*FPS)/FPS) for x in sys.argv[5].split(',')],W,spp,out+'/%04d.jpg')
    else:
        a,b=[int(x) for x in m.split('/')]; q=[(i,i/FPS) for i in range(NF)]; HF.run(q[NF*a//b:NF*(a+1)//b],W,spp,out+'/%04d.jpg')
