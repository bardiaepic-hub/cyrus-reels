import sys,os,json,math,random
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(HERE,'..','clay-hassan'))
import film as HF, claylib as CL
from film import *
FB=HF.FB; HERE=os.path.dirname(os.path.abspath(__file__))
TL={o[0]:o[1:] for o in json.load(open(HERE+'/timing.json'))['lines']}; HF.TL=TL
def L(x): return TL[x][0]
def Z(x): return TL[x][1]
BL=[("A",None),("B","Gavin the Brave sought one thing."),("C","First, the pop-up dragon."),("D","He slew it. Three more appeared."),("E","Then, the Maze of Menus."),("E2","About. About us. More about us."),("F","At last, the gate. And a riddle."),("G","To book, please call."),
 ("H","It was Wednesday."),("I","Meanwhile, the groomer wondered why Saturday was empty."),("J","So she got a new website."),("K","The next quest took two seconds."),("Lb","Tap. Booked."),("M","Now even the dog books himself."),("O","Is your website a quest?")]
SH=[(n,0 if k is None else math.floor((L(k)-.12)*FPS)/FPS) for n,k in BL]; ST=dict(SH)
END=math.ceil((Z("and I'll DM you how to get started.")+1.0)*FPS)/FPS
def nxt(n): i=[a for a,_ in SH].index(n); return SH[i+1][1] if i+1<len(SH) else END
def frac(n,t): return (t-ST[n])/(nxt(n)-ST[n])
def hide(o): o.scale=(.001,.001,.001)
# ---------------------------------------------------------------- text and screens
def T3(x,sz,loc,col,par,ext=.006,em=None,**k):
    o=text(x,sz,loc,emit(col,em if em is not None else (.25 if col!='#ffffff' else 1.0)),par,font=FB,ext=ext,bev=0,**k); o.data.space_character=1.07; return o
def phone(par,loc,rot=(0,0,0),s=1,scr='#eef3f6',se=.55):
    p=empty(loc,par,rot=rot,s=s); box((2.2,.22,4.3),(0,0,0),gloss('#15171d',.2),p,.2,wob=0); p['scr']=box((1.98,.04,4.0),(0,-.11,0),emit(scr,se),p,.12,wob=0); return p
def held(P,k,hd,off,f=1.0):
    p0=((-1 if k=='R' else 1)*.42*f,0,1.98); return P['arm'+k],tuple(h+o-q for h,o,q in zip(hd,off,p0))
def note(par=None):
    E=empty((0,0,-9),par); m=clay('#2a1d17',.5,.4,0); ball(.16,(0,0,0),m,E,(1.3,.6,1),rot=(0,-.4,0),wob=0); tube([(.17,0,.05),(.17,0,.4),(.17,0,.75)],.035,m,E); tube([(.17,0,.75),(.3,0,.6),(.35,0,.45)],.035,m,E); return E
def tick(par,loc,s=1,col='#ffffff'):
    E=empty(loc,par,s=s); tube([(-.35,0,0),(-.1,0,-.25),(.4,0,.35)],.09,emit(col,1.2),E); return E
def site_new(ph):
    """the new one page site: name, a clean dog, one big button"""
    G=empty((0,-.16,0),ph); box((1.98,.05,.55),(0,.02,1.72),emit('#7b3fa0',.5),G,.1,wob=0); T3('Bubble Paws',.24,(0,-.05,1.72),'#ffffff',G)
    ball(.42,(0,-.02,.75),emit('#f6efe4',.5),G,(1,.2,.95),wob=0); [ball(.15,(sx*.36,-.03,.85),emit('#d9c3a5',.45),G,(.6,.2,1.1),wob=0) for sx in (-1,1)]
    [ball(.05,(sx*.14,-.08,.85),emit('#111111',.2),G,(1,.3,1),wob=0) for sx in (-1,1)]; ball(.07,(0,-.08,.62),emit('#111111',.2),G,(1.2,.3,.9),wob=0)
    T3('Dog grooming',.15,(0,-.05,.05),'#20242a',G)
    B=empty((0,-.05,-.95),G); box((1.6,.1,.9),(0,0,0),emit('#1AA6A0',.9),B,.2,wob=0); T3('BOOK NOW',.26,(0,-.07,0),'#ffffff',B,em=1.2)
    T3('Saturday 10am',.13,(0,-.05,-1.65),'#5a6068',G); return G,B
def site_bad(ph):
    """the old site: clutter, pop-ups, no button"""
    G=empty((0,-.16,0),ph); cols=['#ff3b8d','#ffe14a','#3bff6a','#7a5cff','#ff8a1c','#2ad3ff']
    for i in range(9):
        r=random.Random(i); box((r.uniform(.6,1.7),.04,r.uniform(.3,.7)),(r.uniform(-.45,.45),-.01-.01*i,r.uniform(-1.6,1.6)),emit(cols[i%6],.8),G,.04,wob=0)
    T3('WELCOME!!!',.26,(0,-.13,1.55),'#ff2020',G,em=.8); box((1.1,.05,.8),(.25,-.12,-.2),emit('#ffffff',.9),G,.05,wob=0); T3('SIGN UP',.14,(.25,-.16,-.12),'#ff2020',G,em=.6); T3('X',.16,(.7,-.16,.08),'#111111',G,em=.2)
    return G
# ---------------------------------------------------------------- people
def gavin(loc,rotz=0,mood='happy',helmet=True,cape=True,**k):
    P=person(loc,rotz=rotz,skin='#e2a47c',top='#5d6f96',legs='#2f3442',hair='short' if not helmet else None,haircol='#2a1d17',beard='#3a2a22',mood=mood,fat=1.02,**k)
    H=P['head']
    if helmet:
        st=gloss('#c7ccd4',.22); d=lathe([(0,1.44),(.34,1.4),(.58,1.22),(.7,.98),(.74,.86),(.76,.8)],st,H,(0,.04,0),wob=.008)
        for i in range(22):
            a=i*2.4; z=.9+.42*((i*7)%11)/11; r=.74*math.sqrt(max(0,1-((z-.8)/.66)**2))+.01
            if math.sin(a)<.2: ball(.045,(r*math.cos(a),.04+r*math.sin(a),z),gloss('#2a2d33',.3),H,(1,1,1),wob=0,seg=10)
        for sx in (-1,1): tube([(sx*.74,.04,.86),(sx*.92,.04,.9),(sx*.88,.04,1.02)],.04,st,H)
    if cape:
        cp=clay('#c4322c',.65,.6,.04); c=lathe([(.3,2.25),(.5,2.1),(.66,1.6),(.78,1.0),(.86,.45)],cp,P['root'],a0=.25,a1=pi-.25,sy=.95,thick=.05,seg=30,wob=.02); P['cape']=c
        tube([(-.25,-.12,2.22),(0,-.2,2.2),(.25,-.12,2.22)],.05,cp,P['root'])
    return P
def sword(par,loc,rot=(0,0,0),s=1):
    E=empty(loc,par,rot=rot,s=s); box((.3,.08,1.6),(0,0,1.0),gloss('#b8c6d8',.12),E,.04,wob=0); lathe([(.15,0),(0,.3)],gloss('#b8c6d8',.12),E,(0,0,1.8),seg=4,wob=0); box((.55,.12,.1),(0,0,.18),clay('#d9a441',.4,.4,.05),E,.04)
    box((.1,.1,.35),(0,0,-.02),clay('#5a3b24',.6,.6,0),E,.03); ball(.08,(0,0,-.22),clay('#d9a441',.4,.4,.05),E); return E
def groomer(loc,rotz=0,mood='happy',**k):
    return person(loc,rotz=rotz,skin='#f1c9a5',top='#e05a8a',apron='#8fd6cf',hair='curly',haircol='#7b3fa0',glasses=True,mood=mood,legs='#3a3f4a',fat=.94,**k)
def bard(loc,rotz=0,top='#2f9c74',hat='#7d4fb0',skin='#c98b5e',hairc='#1d1512',mood='happy',**k):
    P=person(loc,rotz=rotz,skin=skin,top=top,hair='short',haircol=hairc,tache=hairc,mood=mood,legs='#6a4a2a',fat=.95,
             arms={'R':[(-.8,-.35,1.5),(-.35,-.85,1.5)],'L':[(.8,-.3,1.6),(.75,-.75,2.1)]},**k)
    H=P['head']; hm=clay(hat,.7,.6,.03); lathe([(0,1.18),(.95,1.18),(.98,1.22),(.9,1.25),(.6,1.28),(.55,1.55),(.3,1.68),(0,1.66)],hm,H,(0,.05,0),sy=.9)
    tube([(.35,.4,1.45),(.7,.7,2.0),(.6,1.0,2.6)],.08,clay('#f2c14e',.7,.8,.03),H,[1,1.3,.3])
    lu=empty((0,-.85,1.55),P['root'],rot=(0,-.75,0)); wd=clay('#c98a3e',.45,.5,.05); ball(.42,(0,0,0),wd,lu,(1,.45,1.2)); ball(.09,(0,-.2,.08),clay('#3a2412',.5,.4,0),lu,(1,.3,1))
    box((.14,.06,1.1),(0,-.05,.95),clay('#7a4a2c',.5,.5,0),lu,.03); box((.22,.08,.28),(0,-.05,1.55),clay('#7a4a2c',.5,.5,0),lu,.04,rot=(.3,0,0))
    st=[tube([(x,-.2,-.2),(x,-.13,.6),(x,-.1,1.45)],.008,gloss('#f2f2f2',.2),lu) for x in (-.04,0,.04)]
    P['lute']=lu; P['str']=st; return P
def dog(loc,rotz=0,s=1,muddy=True,clean=False,par=None):
    E=empty(loc,par,rot=(0,0,rotz),s=s); R={'root':E}
    fur=clay('#f3ead9' if clean else '#c49a64',.8,.9,.08,1.6); lt=clay('#fbf6ea' if clean else '#e0c08e',.8,.8,.08,1.6); dk=clay('#e2d6c2' if clean else '#8a5f34',.8,.9,.05,1.6)
    mud=clay('#4a2f1c',.3,.6,.02,1.0,.6,.2)
    ball(.55,(0,.2,.85),fur,E,(.86,1.4,.78),wob=.02); ball(.44,(0,-.38,1.0),lt,E,(1,.9,1.05),wob=.02)
    R['legs']=[]
    for x,y in ((-.27,-.42),(.27,-.42),(-.27,.72),(.27,.72)):
        L_=empty((x,y,.82),E); tube([(0,0,0),(0,0,-.4),(0,-.02,-.72)],.13,fur,L_); ball(.15,(0,-.07,-.74),lt,L_,(1,1.35,.6)); R['legs'].append(L_)
    H=empty((0,-.62,1.55),E); R['head']=H; ball(.44,(0,0,0),fur,H,(1,.98,.95),wob=.02); ball(.26,(0,-.38,-.12),lt,H,(1,1.15,.78),wob=.02)
    ball(.1,(0,-.66,-.03),gloss('#141010',.15),H,(1.2,.8,.85),wob=0,seg=16)
    R['ears']=[]
    for sx in (-1,1):
        er=empty((sx*.34,.02,.22),H); ball(.22,(sx*.06,0,-.2),dk,er,(.45,.75,1.35),rot=(0,sx*.25,0),wob=.02); R['ears'].append(er)
        ball(.1,(sx*.17,-.33,.13),clay('#fbf8f1',.3,.05,.05),H,(1,.6,1.05),wob=0,seg=16); ball(.06,(sx*.17,-.41,.13),gloss('#0c0a0a',.08),H,(1,.5,1.05),wob=0,seg=14)
        ball(.016,(sx*.17-.02,-.46,.16),emit('#ffffff',1.2),H,wob=0,seg=8)
    tg=ball(.12,(0,-.5,-.3),clay('#e0607e',.4,.2,.2),H,(.8,.9,.35),rot=(.5,0,0),wob=0); R['tongue']=tg
    T=empty((0,.88,1.05),E); tube([(0,0,0),(0,.18,.28),(0,.2,.55)],.075,fur,T,[1,.9,.6]); R['tail']=T
    if muddy:
        rr=random.Random(3)
        for i in range(16):
            a=rr.uniform(0,2*pi); b=rr.uniform(-.6,.9); x=.47*math.cos(a)*math.cos(b*.5); z=.85+.42*math.sin(a)*.95; y=.2+.75*b
            if z<.55: continue
            ball(.11+.05*rr.random(),(x*1.02,y,z),mud,E,(1,1,.75),wob=.03,seg=14)
        for L_ in R['legs']: ball(.15,(0,-.01,-.55),mud,L_,(1.05,1.05,.9),wob=.03,seg=14); ball(.11,(.0,-.08,-.25),mud,L_,(1.1,.9,.8),wob=.03,seg=12)
        ball(.12,(.25,-.25,.2),mud,H,(1,.7,.8),wob=.03,seg=14); ball(.09,(-.3,-.15,-.1),mud,H,(1,.7,.8),wob=.03,seg=14)
    if clean:
        rr=random.Random(5)
        for i in range(26):
            a=rr.uniform(0,2*pi); y=.2+rr.uniform(-.8,.9); x=.46*math.cos(a); z=.85+.4*math.sin(a)
            if z<.6: continue
            ball(.12,(x,y,z),fur,E,wob=.04,seg=14)
        for i in range(7): ball(.07+.05*rr.random(),(rr.uniform(-.6,.6),rr.uniform(-.8,.8),1.3+rr.uniform(0,.8)),gloss('#e8f6ff',.05),E,wob=0,seg=16)
    return R
def wag(R,t,k=1): R['tail'].rotation_euler=(0,.6*math.sin(t*14)*k,0)
def pant(R,t,k=1): R['tongue'].scale=(1,1,1) if k>.1 else (.001,)*3; R['head'].rotation_euler[0]=.04*math.sin(t*9)*k
# ---------------------------------------------------------------- fantasy land
def mountains(y=40,col='#7f86c9',snow='#f4f1ff'):
    for x,h,r in ((-22,14,9),(-9,19,10),(5,16,9),(18,21,11),(30,15,9)):
        lathe([(0,0),(r,0),(r*.55,h*.45),(r*.18,h*.85),(0,h)],clay(col,.85,.6,0,.5),None,(x,y,0),seg=7,wob=.4)
        lathe([(r*.24,h*.78),(r*.13,h*.88),(0,h+.05)],clay(snow,.7,.5,.05),None,(x,y,.02),seg=7,wob=.15)
def hills(col='#6fb35a',y0=14):
    for x,y,r,h in ((-12,y0,9,2.4),(4,y0+4,11,3.2),(17,y0,9,2.6),(-2,y0+12,14,4)):
        ball(r,(x,y,-.2),clay(col,.85,.8,0,.6),None,(1,1,h/r),wob=.2,seg=32)
def castle(loc,s=1,col='#b9b3c9'):
    E=empty(loc,s=s); m=clay(col,.8,.8,0); rf=clay('#5b5f9a',.6,.5,0)
    box((4,1.5,3.2),(0,0,1.6),m,E,.1)
    for x,h in ((-2.2,5),(2.2,5),(0,6.5)):
        lathe([(.85,0),(.85,h),(0,h)],m,E,(x,0,0),seg=18); lathe([(.0,h+2.2),(1.05,h),(0,h)],rf,E,(x,0,0),seg=18)
        box((.3,.1,.6),(x,-.85,h-1.4),emit('#ffd58a',2.0),E,.05)
    for i in range(7): box((.4,1.5,.45),(-1.8+i*.6,0,3.4),m,E,.05)
    return E
def tree(loc,s=1,col='#4f8f3e'):
    E=empty(loc,s=s); tube([(0,0,0),(0,0,1),(0,0,1.9)],.2,clay('#7a4a2c',.7,.8,0),E)
    for k,(x,z,r) in enumerate(((0,2.4,.9),(-.5,2.0,.65),(.5,2.1,.7),(0,2.9,.6))): ball(r,(x,0,z),clay([col,'#5da04c','#3f7a34'][k%3],.85,1,.03),E,wob=.06,seg=22)
    return E
def pine(loc,s=1,col='#2f6b45'):
    E=empty(loc,s=s); tube([(0,0,0),(0,0,.6)],.15,clay('#6b4226',.7,.8,0),E)
    for i in range(3): lathe([(0,2.3-i*.55),(1.0-i*.22,.7+i*.55-i*.25),(0,.7+i*.55-i*.25)],clay(col,.85,1,.03),E,seg=14,wob=.05)
    return E
def rock(loc,s=1,col='#8a8d9a'): return ball(1*s,loc,clay(col,.8,1,0,.8),None,(1.2,1,.7),wob=.12*s,seg=24)
def path(pts,w=1.4,col='#d9b98a'):
    for (x0,y0),(x1,y1) in zip(pts,pts[1:]):
        n=max(1,int(math.hypot(x1-x0,y1-y0)/.8))
        for i in range(n): f=i/n; ball(w*.55,(x0+(x1-x0)*f,y0+(y1-y0)*f,-.12),clay(col,.9,.9,0,.8),None,(1,1,.18),wob=.05,seg=18)
def land(kind='day'):
    sky={'day':('#9fd3f5',.9),'storm':('#3b3266',.55),'dusk':('#f0a77a',.65)}[kind]
    box((90,90,.4),(0,20,-.2),clay({'day':'#7cc067','storm':'#4f7a4a','dusk':'#6fa25a'}[kind],.85,.9,0,.5),None,.02,wob=0)
    hills({'day':'#6fb35a','storm':'#3f6a45','dusk':'#5f9a50'}[kind]); mountains(48,{'day':'#8a93d6','storm':'#4a4a86','dusk':'#a17cb8'}[kind])
    castle((-14,34,3.0),1.4,{'day':'#c9c3db','storm':'#6a6490','dusk':'#d0b0c0'}[kind])
    if kind!='storm': HF.clouds(42)
    return sky
def sun(kind):
    sd=bpy.data.lights.new('S','SUN'); sd.energy={'day':3.2,'storm':.6,'dusk':2.2}[kind]; sd.angle=.1; sd.color=hexc({'day':'#ffe9c8','storm':'#9fb0ff','dusk':'#ffb37a'}[kind])[:3]
    o=bpy.data.objects.new('S',sd); bpy.context.collection.objects.link(o); o.rotation_euler=(math.radians(50),0,math.radians(-35)); return o
# ---------------------------------------------------------------- pop-up dragon
def popup(loc,s=1,rotz=0,title='SPECIAL OFFER!'):
    E=empty(loc,rot=(0,0,rotz),s=s); R={'root':E}
    box((5.2,.25,4.2),(0,.4,2.6),clay('#fbf7ee',.5,.3,.03),E,.15,wob=.004); box((5.2,.3,.7),(0,.38,4.95),clay('#3b6fd8',.5,.4,.02),E,.12)
    T3(title,.34,(-.6,.2,4.95),'#ffffff',E,ext=.03)
    X=empty((2.15,.15,4.95),E); box((.6,.2,.55),(0,0,0),clay('#e23b3b',.45,.3,.03),X,.1); T3('X',.42,(0,-.12,0),'#ffffff',X,ext=.03,em=1.0); R['X']=X
    # the dragon
    D=empty((0,-.2,.0),E); R['dragon']=D; g=clay('#4fae4a',.5,.7,.06,1.3); bl_=clay('#e8d97a',.55,.6,.05)
    ball(1.05,(0,.2,1.3),g,D,(1,.85,1.05),wob=.03); ball(.75,(0,-.35,1.25),bl_,D,(.95,.5,1.0),wob=.02)
    tube([(0,.0,2.0),(0,-.1,2.6),(0,-.25,3.1)],.42,g,D,[1.1,.9,.8])
    Hd=empty((0,-.35,3.35),D); R['head']=Hd; ball(.62,(0,0,0),g,Hd,(1,1,.9),wob=.02); ball(.45,(0,-.55,-.15),g,Hd,(1,1.1,.7),wob=.02)
    for sx in (-1,1):
        ball(.07,(sx*.16,-.98,-.05),gloss('#1c2a1a',.2),Hd,(1,.6,1),wob=0,seg=12)
        ball(.19,(sx*.27,-.42,.3),clay('#fbf8f1',.3,.05,.05),Hd,(1,.6,1.1),wob=0,seg=18); ball(.1,(sx*.27,-.53,.3),gloss('#0c0a0a',.08),Hd,(1,.5,1.1),wob=0,seg=14)
        ball(.03,(sx*.27-.03,-.59,.34),emit('#ffffff',1.2),Hd,wob=0,seg=8)
        tube([(sx*.25,-.4,.48),(sx*.35,-.42,.55),(sx*.45,-.35,.52)],.05,clay('#2c5a2a',.6,.5,0),Hd)
        lathe([(.14,0),(0,.55)],clay('#f6efdc',.5,.4,.05),Hd,(sx*.34,.15,.45),seg=12).rotation_euler=(-.4,sx*.35,0)
        W=empty((sx*.9,.5,2.0),D); ball(1.0,(sx*.6,0,.3),clay('#3d8c3a',.6,.6,.04),W,(1,.12,.75),rot=(0,sx*.5,0),wob=.03); R.setdefault('wings',[]).append(W)
    Mo=ball(.3,(0,-.98,-.35),clay('#5a1d1a',.5,.1,.1),Hd,(1.1,.4,.5),wob=0); R['mouth']=Mo
    for i in range(4): lathe([(.07,0),(0,.16)],clay('#fbf8f1',.4,.2,.05),Hd,((i-1.5)*.13,-.98,-.2),seg=8).rotation_euler=(pi,0,0)
    for i in range(5): lathe([(.16,0),(0,.38)],clay('#e0a030',.5,.5,.05),D,(0,.95-.0*i,1.0+i*.45),seg=10).rotation_euler=(-.3,0,0)
    # the sign it holds
    Sg=empty((0,-1.3,1.35),D); R['sign']=Sg; box((2.4,.1,1.1),(0,0,0),clay('#fbf7ee',.5,.3,.03),Sg,.06); T3('SIGN UP!',.32,(0,-.08,.22),'#e23b3b',Sg,ext=.02,em=.6)
    box((1.9,.06,.32),(0,-.06,-.25),clay('#ffffff',.5,.3,0),Sg,.05); T3('your email...',.15,(-.2,-.11,-.25),'#8a9098',Sg,ext=.01)
    for sx in (-1,1): tube([(sx*.75,-.2,1.9),(sx*.9,-.8,1.6),(sx*.85,-1.15,1.45)],.17,g,D)
    return R
def flame(loc,s=1):
    E=empty(loc,s=s); f=[ball(.18,(0,0,.18*i),emit(['#ffb02e','#ff7a1c','#ffd86a'][i%3],6),E,(1-.18*i,1-.18*i,1.4),wob=.04,seg=12) for i in range(4)]; return E,f
# ---------------------------------------------------------------- the maze, the gate, the shop
def hedge(a,b,h=2.4,w=.9):
    (x0,y0),(x1,y1)=a,b; L_=math.hypot(x1-x0,y1-y0); o=box((L_+w,w,h),((x0+x1)/2,(y0+y1)/2,h/2),clay('#3f7a34',.9,1.4,.03,2.2),None,.25,rot=(0,0,math.atan2(y1-y0,x1-x0)),wob=.03); return o
def signpost(loc,txt,rotz=0,s=1,col='#fbf3e0'):
    E=empty(loc,rot=(0,0,rotz),s=s); tube([(0,0,0),(0,0,1.5),(0,0,2.6)],.09,clay('#7a4a2c',.7,.8,0),E)
    w=max(1.4,.36*len(txt)+.3); box((w,.14,.62),(0,-.1,2.55),clay(col,.6,.5,.03),E,.07); T3(txt,.34,(0,-.2,2.55),'#2a1d17',E,ext=.02,em=.08); return E
def gate(loc):
    E=empty(loc); st=clay('#9b98a8',.85,1,0,1.1); dk=clay('#7d7a8c',.85,1,0,1.1)
    for x in (-5.5,5.5): box((4.4,2.2,9),(x,0,4.5),st,E,.12)
    box((6.6,2.2,3.2),(0,0,7.4),st,E,.12)
    for r in range(13):
        for c in range(9):
            x=-7.6+c*1.9+(r%2)*.9
            if abs(x)<3.1 and r*0.7<5.6: continue
            box((1.7,.12,.55),(x,-1.12,.35+r*.7),dk if (r+c)%3 else st,E,.08,wob=.02)
    for i in range(12): box((.8,2.2,.8),(-7.4+i*1.35,0,9.4),st,E,.1)
    box((6.4,1.8,5.8),(0,.3,2.9),clay('#1c1a26',.9,.5,0),E,.05)
    P=empty((0,-.75,0),E)
    for i in range(7): box((.16,.16,5.8),(-2.7+i*.9,0,2.9),gloss('#3a3640',.4),P,.04,wob=0)
    for j in range(6): box((6.2,.16,.16),(0,0,.5+j*1.0),gloss('#3a3640',.4),P,.04,wob=0)
    for i in range(7): lathe([(.12,0),(0,.35)],gloss('#3a3640',.4),P,(-2.7+i*.9,0,0),seg=8).rotation_euler=(pi,0,0)
    fl=[]
    for x in (-3.8,3.8):
        tube([(x,-1.2,4.1),(x,-1.45,4.3)],.07,clay('#5a3b24',.7,.7,0),E); lathe([(0,0),(.2,.15),(.22,.4),(0,.4)],clay('#5a3b24',.7,.7,0),E,(x,-1.45,4.3),seg=12)
        f,_=flame((x,-1.45,4.65),1.0); fl.append(f); light('POINT',(x,-1.9,4.9),220,'#ffa040',.4)
    return E,P,fl
def scroll(loc,par=None,s=1,rot=(0,0,0)):
    E=empty(loc,par,rot=rot,s=s); pa=clay('#f3e3bf',.7,.6,.05,1.4); box((2.6,.06,3.0),(0,0,0),pa,E,.04,wob=.01)
    for z in (1.55,-1.55): tube([(-1.45,0,z),(0,-.02,z),(1.45,0,z)],.13,pa,E)
    ink='#4a2412'
    T3('TO BOOK,',.3,(0,-.08,1.0),ink,E,em=.05); T3('PLEASE CALL',.3,(0,-.08,.55),ink,E,em=.05)
    T3('Tuesdays only',.24,(0,-.08,-.1),'#a8281e',E,em=.12); T3('10:00 to 10:10',.3,(0,-.08,-.6),ink,E,em=.05)
    return E
def shop(e_=1):
    box((14,.3,9),(0,2.8,4.5),clay('#cfe8f0',.8,.6,0),None,.02,wob=0)
    for r in range(6):
        for c in range(17): box((.72,.1,.5),(-6.1+c*.76,2.62,.3+r*.55),clay('#ffffff' if (r+c)%2 else '#e9a6c6',.3,.3,.03),None,.05,wob=.01)
    box((14,16,.2),(0,-5,-.1),clay('#c9b49a',.45,.6,0),None,.01,wob=0)
    box((3.6,.14,.9),(-2.4,2.6,4.7),clay('#7b3fa0',.5,.5,0),None,.08); T3('BUBBLE PAWS',.42,(-2.4,2.48,4.7),'#ffffff',None,ext=.04,em=.9)
    # the dog bath
    lathe([(0,0),(1.3,0),(1.45,.15),(1.5,1.2),(1.62,1.32),(1.45,1.3),(1.35,.2),(0,.2)],clay('#f3f6f8',.25,.3,.03),None,(2.9,1.2,.0),sy=.6)
    for i in range(14): ball(.22+.08*(i%3),(2.9+1.2*math.cos(i*1.3)*.8,1.2+.55*math.sin(i*1.7)*.6,1.35+.12*(i%2)),gloss('#ffffff',.05) if i%2 else clay('#fbfdff',.3,.2,.2),None,wob=.02,seg=18)
    tube([(4.2,1.9,1.4),(4.2,1.9,2.6),(3.7,1.6,2.9)],.07,gloss('#c7ccd4',.2),None)
    box((6.5,1.0,1.4),(-2.0,-.9,.7),clay('#7b3fa0',.5,.5,.02),None,.08); box((6.7,1.25,.14),(-2.0,-.92,1.45),clay('#f6efe4',.35,.4,.05),None,.06)
def diary(loc,par=None,s=1,rot=(0,0,0)):
    E=empty(loc,par,rot=rot,s=s); box((2.3,1.4,.12),(0,0,0),clay('#c4322c',.5,.5,0),E,.05)
    for sx in (-1,1): box((1.05,1.3,.06),(sx*.55,-.0,.09),clay('#fbf8f1',.6,.4,.02),E,.03,rot=(0,sx*-.05,0))
    T3('SATURDAY',.15,(.55,.42,.14),'#20242a',E,rot=(0,0,0),em=.08)
    for j in range(5): box((.85,.06,.01),(.55,.2-.15*j,.13),clay('#c9ced4',.6,.4,0),E,.005,wob=0)
    T3('FRIDAY',.15,(-.55,.42,.14),'#20242a',E,rot=(0,0,0),em=.08)
    for j in range(5): box((.85,.06,.01),(-.55,.2-.15*j,.13),clay('#c9ced4',.6,.4,0),E,.005,wob=0)
    return E
def room():
    box((14,.3,9),(0,2.8,4.5),clay('#e8c9a0',.8,.6,0),None,.02,wob=0); box((14,16,.2),(0,-5,-.1),clay('#8a5a3a',.45,.6,0),None,.01,wob=0)
    for i in range(9): box((1.5,.12,9),(-6+i*1.5,2.6,4.5),clay('#e0bd92' if i%2 else '#ebcfa8',.8,.6,0),None,.02,wob=.01)
    so=clay('#2f7fd0',.7,.9,.03,1.4)
    box((5.2,1.6,1.0),(0,1.4,.9),so,None,.3); box((5.2,.6,1.8),(0,2.1,1.7),so,None,.3)
    for x in (-2.7,2.7): box((.7,1.7,1.6),(x,1.4,1.3),so,None,.3)
    box((1.4,.12,1.0),(-4.2,2.5,4.6),clay('#d9a441',.5,.5,.05),None,.05); box((1.2,.1,.8),(-4.2,2.44,4.6),clay('#7cc067',.8,.8,0),None,.04)
    lathe([(0,0),(.5,0),(.45,1.6),(0,1.6)],clay('#c4322c',.6,.5,0),None,(4.6,1.6,0)); ball(.9,(4.6,1.6,2.3),clay('#4f8f3e',.85,1,.03),None,wob=.08)
# ---------------------------------------------------------------- shots
def A(S):
    sky=land('storm'); S(world=sky[0],ws=sky[1]); sun('storm')
    rock((0,.6,.2),1.5,'#6a6d7a'); rock((-1.6,1.4,.0),.8,'#5a5d6a'); [pine((x,y,0),s) for x,y,s in ((-5,7,1.6),(6,9,1.8),(-8,12,1.5),(4.5,4,1.2))]
    G=gavin((0,.4,1.2),0,'shock',arms={'L':[(.85,-.15,2.4),(.92,-.3,3.05)],'R':[(-.85,-.25,1.6),(-.55,-.6,1.2)]})
    ph=phone(*held(G,'L',(.92,-.3,3.05),(0,-.18,.42),1.02),(0,0,-.1),.26,'#ffffff',.8); site_bad(ph)
    dg=dog((-1.05,-.05,.72),.3,.8)
    li=light('AREA',(2,-3,9),0,'#cfe0ff',3,(0,0,3)); light('AREA',(-4,-6,6),900,'#9fb0ff',3,(0,0,2.6)); light('AREA',(4,-2,4),420,'#ffb870',2,(0,0,2.6)); light('AREA',(0,6,5),700,'#8f7fff',4,(0,0,3))
    bolt=empty((3.2,14,9)); [box((.25,.25,2.2),(.4*((i%2)*2-1),0,-2*i),emit('#f4f6ff',8),bolt,.05,rot=(0,.35*((i%2)*2-1),0)) for i in range(4)]
    C=cam((.3,-8.6,2.6),(0,.6,3.0),40,(0,0,3),2.2); w=L("The worst website in the land.")
    def p(t):
        fl=(w-.05<=t<w+.12) or (w+.25<=t<w+.32) or (t<.12); li.data.energy=3500 if fl else 0; bolt.scale=(1,1,1) if fl and t>1 else (.001,)*3
        G['armL'].rotation_euler=(.05*math.sin(t*3),0,0); G['root'].location.z=1.2; G['cape'].rotation_euler=(.12+.08*math.sin(t*6),0,.05*math.sin(t*4))
        G['head'].rotation_euler=(-.1+jit(t,1),0,.25-.25*e(t,.8,1.2)); look(G,.5*(1-e(t,.8,1.1)),.6*(1-e(t,.8,1.1))); blink(G,bl(t,1.6,w+.6)); brows(G,.08*e(t,w,w+.2))
        dg['head'].rotation_euler=(-.15+.05*math.sin(t*7),0,-.3+.4*math.sin(t*1.5)); wag(dg,t,.6); pant(dg,t)
        if w+.6<t<w+1.4: dg['root'].rotation_euler=(0,.25*math.sin((t-w-.6)*40)*(1-e(t,w+.6,w+1.4)),.35)
        x=t/max(.1,nxt('A')); cset(C,(.1-.3*x,-8.6+1.4*x,2.8+.2*x),(-.1,.6,3.75+.1*x),focus=(0,0,3))
    return p
def B_(S):
    sky=land('day'); S(world=sky[0],ws=sky[1]); sun('day')
    path([(-14,4),(-6,3),(0,2.4),(6,3),(14,5)],1.8); [tree((x,y,0),s) for x,y,s in ((-7,8,1.4),(8,9,1.6),(-11,12,1.5),(12,13,1.5))]
    sp=signpost((3.6,3.6,0),'DOG BATH',-.15,1.1)
    G=gavin((-1.0,2.4,.1),pi/2-.35,'happy',arms={'R':[(-.85,-.25,1.6),(-.62,-.55,1.15)],'L':[(.85,-.2,1.6),(.62,-.55,1.15)]})
    dg=dog((1.2,2.0,.0),pi/2-.4,.95)
    drops=[ball(.12,(0,0,-9),clay('#4a2f1c',.3,.6,.02),None,(1,1,1),wob=.03,seg=12) for i in range(18)]
    light('AREA',(-4,-6,7),700,'#fff0d8',3,(0,2,2.4)); light('AREA',(5,-2,4),300,'#ffd9a0',2,(0,2,2.4))
    C=cam((.2,-7.2,2.7),(.2,2.4,2.6),40,(0,2.2,2.5),2.6); a=ST['B']; sh=L("A bath for his dog.")+.25
    def p(t):
        u=t-a; G['root'].location.x=-1.6+.9*u; HF_walk(G,t,0); G['root'].rotation_euler[2]=pi/2-.35; G['cape'].rotation_euler=(.25+.08*math.sin(t*14),0,0)
        G['head'].rotation_euler=(-.12,0,.35); look(G,.4,.2); brows(G,.06)
        sk=e(t,sh,sh+.1)*(1-e(t,sh+.9,sh+1.0)); dg['root'].location.x=.4+.9*u if t<sh else .4+.9*(sh-a)
        if sk>0: dg['root'].rotation_euler=(0,.35*math.sin((t-sh)*45)*sk,pi/2-.4); [setattr(l,'rotation_euler',(0,0,0)) for l in dg['legs']]
        else: dg['root'].rotation_euler=(0,0,pi/2-.4); dogwalk(dg,t)
        dg['head'].rotation_euler=(0,0,-.5*e(t,a+.4,a+.8)); pant(dg,t); wag(dg,t)
        for i,o in enumerate(drops):
            c=t-sh-.05
            if c<0 or c>1.0: o.location=(0,0,-9); continue
            an=i*2.39; v=V((math.cos(an)*2.2,math.sin(an)*1.2,1.6+.9*(i%3)))
            o.location=V(dg['root'].location)+V((0,0,1.0))+v*c+V((0,0,-4.9*c*c)); o.scale=(1,1,max(.3,1-c))
        gx=G['root'].location.x+1.1; cset(C,(gx,-7.8,2.9),(gx,2.4,3.1),focus=(gx,2.2,2.5))
    return p
def HF_walk(P,t,ph=0,k=1):
    s=math.sin(t*7+ph); P['legL'].rotation_euler=(.4*s*k,0,0); P['legR'].rotation_euler=(-.4*s*k,0,0); P['armL'].rotation_euler=(-.3*s*k,0,0); P['armR'].rotation_euler=(.3*s*k,0,0); P['root'].location.z=.1+.06*abs(math.sin(t*7+ph))*k
def dogwalk(R,t,k=1):
    for i,l in enumerate(R['legs']): l.rotation_euler=(.45*math.sin(t*11+(0 if i in (0,3) else pi))*k,0,0)
    R['root'].location.z=.03*abs(math.sin(t*11))*k
def C_(S):
    sky=land('day'); S(world=sky[0],ws=sky[1]); sun('day'); [tree((x,y,0),s) for x,y,s in ((-7,8,1.4),(8,9,1.6))]
    P=popup((0,4.2,0),1.0)
    G=gavin((-1.6,-1.0,.1),.45,'shock',arms={'R':[(-.9,-.2,1.9),(-.75,-.6,2.4)],'L':[(.9,-.2,1.9),(.75,-.6,2.4)]}); dg=dog((1.5,-1.4,0),-.5,.85)
    light('AREA',(-4,-6,7),800,'#fff0d8',3,(0,2,2.6)); light('AREA',(5,-3,5),420,'#ffd9a0',2,(0,3,3.4)); light('AREA',(0,1,9),300,'#ffffff',4,(0,4,2))
    C=cam((0,-11.5,3.4),(0,2,3.6),40,(0,2.8,3.4),4); a=ST['C']; pu=a+.25; em=L("It wanted his email.")
    def p(t):
        q=pop(t,pu,.45) if t>pu else .001; P['root'].scale=(max(.001,q),)*3
        P['head'].rotation_euler=(.1*math.sin(t*5),0,.15*math.sin(t*3)); [w.rotation_euler.__setitem__(1,(1 if i else -1)*.3*math.sin(t*8)) for i,w in enumerate(P['wings'])]
        P['mouth'].scale=(1,1,.3+.7*abs(math.sin(t*9))) if t>em else (1,1,.5)
        P['sign'].location.z=1.35+(.25*abs(math.sin((t-em)*7)) if t>em else 0); P['sign'].rotation_euler=(0,.1*math.sin(t*7) if t>em else 0,0)
        G['head'].rotation_euler=(.1,0,.2*e(t,pu,pu+.3)); look(G,.2,.8); brows(G,.1); G['root'].location.y=-1.0-.4*e(t,pu,pu+.4); talk(G,.6*e(t,pu+.1,pu+.3))
        dg['head'].rotation_euler=(.25,0,0); dg['root'].location.y=-1.4-.6*e(t,pu,pu+.3); [setattr(er,'rotation_euler',(0,(1 if i else -1)*.6*e(t,pu,pu+.2),0)) for i,er in enumerate(dg['ears'])]
        x=frac('C',t); cset(C,(0,-11.5+1.0*x,3.4),(0,2,3.6),focus=(0,2.8,3.4))
    return p
def D(S):
    sky=land('day'); S(world=sky[0],ws=sky[1]); sun('day'); [tree((x,y,0),s) for x,y,s in ((-8,9,1.4),(8,10,1.6))]
    P=popup((0,4.6,0),.9); sm=[popup((x,y,z),.5,r) for x,y,z,r in ((-2.6,5.5,2.4,.2),(2.9,5.8,2.2,-.2),(.2,7.5,4.6,0))]
    G=gavin((-1.45,-.6,.1),.45,'smug',arms={'L':[(.95,-.2,2.3),(1.05,-.4,2.95)],'R':[(-.85,-.25,1.6),(-.6,-.6,1.2)]})
    sw=sword(G['armL'],(1.05-.42,-.4,2.95-1.98),(0,0,0),1.0)
    puff=[ball(.75,(0,0,-9),clay('#ffffff',.9,.6,.2),None,wob=.08,seg=16) for i in range(10)]
    light('AREA',(-4,-6,7),800,'#fff0d8',3,(0,2,2.6)); light('AREA',(5,-3,5),420,'#ffd9a0',2,(0,3,3.4)); light('AREA',(0,1,9),300,'#ffffff',4,(0,4,2))
    C=cam((0,-10.2,3.6),(0,3,4.3),38,(0,1,3.4),4); a=ST['D']; hit=a+.45; tm=L("He slew it. Three more appeared.")+(Z("He slew it. Three more appeared.")-L("He slew it. Three more appeared."))*.45
    def p(t):
        sl=e(t,hit-.22,hit); G['armL'].rotation_euler=(0,1.7*sl+.08*(1-sl)*math.sin(t*4),0); G['root'].location.z=.1+.25*math.sin(pi*e(t,hit-.3,hit+.1))
        k=1-e(t,hit,hit+.25); P['root'].scale=(max(.001,k),max(.001,k),max(.001,k*(1+.4*sl)))
        for i,o in enumerate(puff):
            c=t-hit
            if c<0 or c>.9: o.location=(0,0,-9); continue
            an=i*2.39; o.location=(2.0*math.cos(an)*c*2,4.6,3+1.6*math.sin(an)*c*2); o.scale=(max(.001,(1-c/.9)*1.3),)*3
        for j,q in enumerate(sm):
            z=pop(t,tm+.18*j,.35) if t>tm+.18*j else .001; q['root'].scale=(max(.001,z)*.42,)*3; q['head'].rotation_euler=(0,0,.25*math.sin(t*4+j))
        G['head'].rotation_euler=(.0,0,-.15+.45*e(t,tm,tm+.3)); look(G,.3*e(t,tm,tm+.3),.5); brows(G,.03+.08*e(t,tm,tm+.3)); talk(G,.7*e(t,tm+.2,tm+.4))
        x=frac('D',t); cset(C,(0,-10.2+.5*x,3.6),(0,3,4.3),focus=(0,1,3.4))
    return p
MAZE=[((-6,-3),(-6,9)),((6,-3),(6,9)),((-6,9),(6,9)),((-3.5,-1.2),(-3.5,5)),((-3.5,5),(1.5,5)),((3.5,-3),(3.5,2.4)),((1.0,2.4),(3.5,2.4)),((-1.2,.0),(1.0,.0)),((-1.2,.0),(-1.2,2.6)),((3.5,7),(6,7)),((-6,6.8),(-1,6.8)),((1.2,-3),(6,-3)),((-6,-3),(-1.2,-3))]
SIGNS=[((.0,1.2),'ABOUT',.0),((2.4,3.4),'ABOUT US',0),((-.1,7.8),'MORE ABOUT US',0),((4.6,5.6),'HOME',0)]
def mazeset(kind='day'):
    sky=land(kind); return sky,[hedge(a,b) for a,b in MAZE]
def E_(S):
    sky,_=mazeset(); S(world=sky[0],ws=sky[1]); sun('day'); hm=signpost((4.6,5.6,0),'HOME',0,1.0)
    G=gavin((-2.3,1.6,.1),0,'sad'); dg=dog((-2.0,.2,.0),0,.8)
    light('AREA',(-4,-8,12),900,'#fff0d8',4,(0,3,0)); light('AREA',(6,2,8),400,'#ffd9a0',3,(0,3,0))
    C=cam((.3,-9.5,13.5),(.3,3.0,0),34,(0,3,1),8); a=ST['E']
    def p(t):
        z=pop(t,a+.6,.3) if t>a+.6 else .001; hm.scale=(max(.001,z),)*3
        u=t-a; G['root'].location=(-2.3,1.6+2.0*e(t,a+.1,a+1.4),.1); G['root'].rotation_euler[2]=pi*e(t,a+1.45,a+1.8)
        HF_walk(G,t,0,1 if t<a+1.4 else .2); G['head'].rotation_euler=(0,0,.5*math.sin(u*3)); look(G,.6*math.sin(u*3),.2); brows(G,.1,.12)
        dg['root'].location=(-2.0,.2+2.0*e(t,a+.2,a+1.5),0); dg['root'].rotation_euler[2]=pi*e(t,a+1.5,a+1.85); dogwalk(dg,t,.6 if t<a+1.5 else 0); dg['head'].rotation_euler=(0,0,.5*math.sin(u*4+1))
        x=frac('E',t); cset(C,(.3,-10.2+1.0*x,13.5-.5*x),(.3,4.2,0),focus=(0,3,1))
    return p
def E2(S):
    sky,_=mazeset(); S(world=sky[0],ws=sky[1]); sun('day')
    SG=[signpost((x,y,0),s_,r,1.0 if y<5 else 1.45) for (x,y),s_,r in (((-2.0,3.7),'ABOUT',.35),((1.75,3.4),'ABOUT US',-.35),((-.15,5.9),'MORE ABOUT US',0))]; SG[2].location.z=1.4
    G=gavin((-.2,2.6,.1),0,'shock'); dg=dog((.75,2.0,.0),-.3,.8)
    light('AREA',(-4,-6,9),900,'#fff0d8',4,(0,3,1)); light('AREA',(5,0,7),400,'#ffd9a0',3,(0,3,1))
    C=cam((0,-6.6,7.9),(-.1,3.6,2.1),36,(-.2,2.6,2.8),4); ab=L("About. About us. More about us."); d_=Z("About. About us. More about us.")-ab
    tA=[ab+.0,ab+d_*.27,ab+d_*.58]; tr=[-.9,.9,pi]
    def p(t):
        for i,s_ in enumerate(SG): z=pop(t,tA[i],.3) if t>tA[i] else .001; s_.scale=(max(.001,z),)*3
        k=[i for i in range(3) if t>=tA[i]-.05]; tgt=tr[k[-1]] if k else 0; prv=tr[k[-2]] if len(k)>1 else 0; f=e(t,tA[k[-1]]-.05,tA[k[-1]]+.2) if k else 0
        G['root'].rotation_euler[2]=prv+(tgt-prv)*f; G['root'].location.z=.1+.15*abs(math.sin((t-ab)*12))*(f<1); G['head'].rotation_euler=(-.1,0,0); look(G,0,.3); brows(G,.12); talk(G,.5*(len(k)==3))
        dg['root'].rotation_euler[2]=-.3+(prv+(tgt-prv)*f)*.8; dg['head'].rotation_euler=(-.2,0,.2*math.sin(t*5)); [setattr(er,'rotation_euler',(0,(1 if i else -1)*.5,0)) for i,er in enumerate(dg['ears'])]
        x=frac('E2',t); cset(C,(0,-6.6+.5*x,7.9-.2*x),(-.1,3.6,2.1),focus=(-.2,2.6,2.8))
    return p
def F(S):
    S(world='#f0a77a',ws=.6); box((90,90,.4),(0,20,-.2),clay('#6fa25a',.85,.9,0,.5),None,.02,wob=0); mountains(48,'#a17cb8'); sun('dusk')
    Gt,Pc,fl=gate((0,6,0)); path([(0,-6),(0,4.5)],2.4,'#c9a97a'); [pine((x,y,0),s) for x,y,s in ((-10,3,1.8),(10,2,2.0),(-13,8,1.6),(12,9,1.7))]
    sc=scroll((0,4.7,7.4),s=.55); Pc.scale=(.001,)*3
    G=gavin((-.5,-3.2,.1),pi,'happy',arms={'R':[(-.85,-.25,1.6),(-.62,-.55,1.15)],'L':[(.85,-.2,1.6),(.62,-.55,1.15)]}); dg=dog((.9,-3.0,0),pi,.8)
    light('AREA',(-6,-10,8),1400,'#ffd9b8',4,(0,4,3)); light('AREA',(7,-6,6),600,'#ffb070',3,(0,4,3))
    C=cam((0,-13.5,2.0),(0,6,5.2),36,(0,1,3),5); a=ST['F']; rd=L("At last, the gate. And a riddle.")+(Z("At last, the gate. And a riddle.")-L("At last, the gate. And a riddle."))*.55
    def p(t):
        u=t-a; G['root'].location.y=-4.5+2.2*e(t,a,a+1.6); dg['root'].location.y=-4.3+2.2*e(t,a,a+1.6); HF_walk(G,t,0,1-e(t,a+1.4,a+1.6)); dogwalk(dg,t,1-e(t,a+1.4,a+1.6))
        G['cape'].rotation_euler=(.15+.06*math.sin(t*10),0,0)
        for i,f in enumerate(fl): f.scale=(1+.1*math.sin(t*20+i),1+.1*math.sin(t*17+i),1+.18*math.sin(t*23+i))
        s=pop(t,rd,.35) if t>rd else .001; sc.scale=(.55*max(.001,s),)*3
        x=frac('F',t); cset(C,(0,-13.5+1.5*x,2.0+.3*x),(0,6,5.2),focus=(0,-2,3))
    return p
def G_(S):
    S(world='#f0a77a',ws=.6); box((90,90,.4),(0,20,-.2),clay('#6fa25a',.85,.9,0,.5),None,.02,wob=0); sun('dusk')
    Gt,Pc,fl=gate((0,6,0)); sc=scroll((-1.0,4.7,3.4),s=1.0); Pc.scale=(.001,)*3
    G=gavin((1.75,3.6,.1),-.35,'sad',arms={'R':[(-.85,-.3,1.7),(-.55,-.6,2.15)]}); G['head'].rotation_euler=(.1,0,.55)
    light('AREA',(-3,-4,6),900,'#ffe6c8',3,(-1,4.6,3.4)); light('AREA',(5,1,6),400,'#ffb070',2,(1,4,3))
    C=cam((.4,-4.6,3.4),(.35,4.7,3.4),40,(-.6,4.6,3.4),3.5); a=ST['G']; tu=L("Tuesdays, ten till ten past.")
    def p(t):
        u=t-a; G['head'].rotation_euler=(.1+jit(t,1),0,.55-.15*e(t,tu,tu+.4)); look(G,-.9,-.2+.3*math.sin(u*2)); brows(G,.04+.1*e(t,tu+.6,tu+.9),.15); blink(G,bl(t,a+.6)); talk(G,.3*e(t,tu+.8,tu+1.0))
        G['armR'].rotation_euler=(0,0,.1*math.sin(u*6))
        for i,f in enumerate(fl): f.scale=(1+.1*math.sin(t*20+i),1+.1*math.sin(t*17+i),1+.18*math.sin(t*23+i))
        x=frac('G',t); cset(C,(.4-.25*x,-4.6+.9*x,3.4),(.35-.2*x,4.7,3.4),focus=(-.6,4.6,3.4))
    return p
def H_(S):
    S(world='#d98a6a',ws=.5); box((90,90,.4),(0,20,-.2),clay('#5f9a50',.85,.9,0,.5),None,.02,wob=0); mountains(48,'#8a6aa8'); sun('dusk')
    Gt,Pc,fl=gate((0,6,0)); sc=scroll((0,4.7,7.4),s=.55)
    cal=empty((3.3,4.62,5.6)); box((1.9,.1,2.1),(0,0,0),clay('#fbf8f1',.6,.4,.02),cal,.06); box((1.9,.12,.55),(0,-.02,.8),clay('#c4322c',.5,.4,0),cal,.06)
    T3('TODAY',.26,(0,-.1,.8),'#ffffff',cal,ext=.01,em=.8); T3('WED',.62,(0,-.1,-.15),'#20242a',cal,ext=.02,em=.06)
    G=gavin((-.3,1.6,.1),pi*0+.1,'shock',arms={'R':[(-.85,-.25,1.6),(-.62,-.55,1.15)],'L':[(.85,-.2,1.6),(.62,-.55,1.15)]})
    dg=dog((1.5,1.0,0),-.3,.82); pd=ball(1.0,(1.6,.9,.0),gloss('#5a4a3a',.08),None,(1.3,1,.06),wob=.05)
    spl=[ball(.1,(0,0,-9),gloss('#7a6a5a',.08),None,wob=.02,seg=12) for i in range(14)]
    dust=[ball(.6,(0,0,-9),clay('#e6dccd',.95,.6,.25),None,(1,.6,.7),wob=.12,seg=14) for i in range(10)]
    light('AREA',(-5,-8,8),1100,'#ffd9b8',4,(0,2,3)); light('AREA',(6,-4,6),500,'#ffb070',3,(0,2,3))
    C=cam((.5,-9.8,3.2),(.4,3,3.6),36,(.5,1.2,2.6),3.5); a=ST['H']; dr=a+.25; ps=L("The dog sat in a puddle."); sp=ps+(Z("The dog sat in a puddle.")-ps)*.75
    def p(t):
        f=min(1,max(0,(t-dr)/.22)); Pc.scale=(1,1,1) if t>=dr else (.001,)*3; Pc.location.z=3.5*(1-f*f)+(.15*math.sin((t-dr-.22)*30)*math.exp(-(t-dr-.22)*8) if t>dr+.22 else 0)
        for i,o in enumerate(dust):
            c=t-dr-.2
            if c<0 or c>1.2: o.location=(0,0,-9); continue
            an=i*.65; o.location=(-3+i*.65,4.8-1.5*c,.3+.6*c); o.scale=(max(.001,1.2*(1-c/1.2)),)*3
        kn=e(t,dr+.4,dr+.8); G['root'].location.z=.1-.75*kn; G['legL'].rotation_euler=(-1.4*kn,0,0); G['legR'].rotation_euler=(-1.4*kn,0,0); G['head'].rotation_euler=(.25*kn+jit(t,1),0,-.2*(1-kn)); look(G,0,.5*kn-.2); brows(G,.12*(1-kn),.25*kn); talk(G,.4*e(t,dr+.1,dr+.3)*(1-kn))
        G['armL'].rotation_euler=(-1.2*kn,0,-.3*kn); G['armR'].rotation_euler=(-1.2*kn,0,.3*kn)
        sd=e(t,sp-.25,sp); dg['root'].location=(1.6,.9,-.18*sd); [setattr(l,'rotation_euler',((-1.2 if i>1 else .2)*sd,0,0)) for i,l in enumerate(dg['legs'])]; dg['head'].rotation_euler=(.2-.3*sd,0,.4*sd)
        for i,o in enumerate(spl):
            c=t-sp
            if c<0 or c>.7: o.location=(0,0,-9); continue
            an=i*2.39; o.location=(1.6+1.6*math.cos(an)*c*1.6,.9+.8*math.sin(an)*c*1.6,.1+3.2*c-6*c*c)
        x=frac('H',t); cset(C,(.5,-9.8+1.0*x,3.2),(.4,3,3.6-.3*x),focus=(.5,1.2,2.6))
    return p
def I_(S):
    S(world='#fff0e0',ws=.55); shop(); HF.lamps(2,.8,'#ffe0b0',y=-.6,z=5.6)
    Gm=groomer((-1.9,.3,.1),0,'sad',arms={'R':[(-.85,-.2,1.85),(-.65,-.1,2.85)],'L':[(.85,-.4,1.5),(.5,-.9,1.55)]})
    dy=diary((-1.4,-1.0,1.6),rot=(.55,0,0),s=1.0)
    tw=empty((0,0,-9)); [tube([(.4*math.cos(a+q)*math.cos(b),.4*math.sin(a+q),.4*math.cos(a+q)*math.sin(b)) for q in (0,.9,1.8,2.7,3.6)],.03,clay('#b98d4f',.8,.6,.02),tw) for a,b in [(i*2.4,i*1.3) for i in range(14)]]
    light('AREA',(-3.5,-7,6),700,'#fff0d8',3,(-1.5,0,2.4)); light('AREA',(3.5,-2,5.6),300,'#ffd9a0',1.5,(-1,0,3))
    C=cam((-.6,-8.6,3.4),(-.6,0,2.9),40,(-1.6,-.8,2.6),2.6); a=ST['I']; sa=L("Meanwhile, the groomer wondered why Saturday was empty.")
    def p(t):
        u=t-a; Gm['armR'].rotation_euler=(.12*math.sin(u*14),0,.05*math.sin(u*14)); Gm['head'].rotation_euler=(.35+jit(t,1),.12*math.sin(u*2),.05); look(Gm,.1,-.8); brows(Gm,.05,.2); blink(Gm,bl(t,a+1.0,a+2.4))
        tx=6-(t-a)*3.6; tw.location=(tx,1.2,.45+.3*abs(math.sin(tx*1.6))); tw.rotation_euler=(0,tx*2,0)
        x=frac('I',t); cset(C,(-.6+.2*x,-10.4+1.0*x,3.4),(-.8,0,3.75-.1*x),focus=(-1.6,-.8,2.6))
    return p
def J_(S):
    S(world='#0f4a4a',ws=.6); box((40,.3,30),(0,4,8),clay('#1aa6a0',.8,.6,0),None,.01,wob=0); ph=phone(None,(.35,0,2.6),(-.05,0,0),1.1); G,B=site_new(ph)
    Gm=groomer((-1.75,-.9,.75),.3,'happy',s=.55,arms={'L':[(.85,-.3,2.0),(1.05,-.4,2.6)]})
    rays=[box((.06,.04,.5),(0,0,-9),emit('#fff6c8',2.5),None,.02,wob=0) for i in range(10)]
    light('AREA',(-3.5,-6,6),560,'#fff0d8',3,(0,0,3)); light('AREA',(4,1,6),420,'#ffb870',2,(0,0,3)); C=cam((0,-9.6,3),(0,0,3.2),40,(0,-.3,3),3); a=ST['J']; op=L("One page. One big button.")
    bt=op+(Z("One page. One big button.")-op)*.5
    def p(t):
        x=frac('J',t); g=pop(t,a+.2,.4) if t>a+.2 else .001; G.scale=(max(.001,g),)*3
        q=pop(t,bt,.45) if t>bt else .001; B.scale=(max(.001,q)*(1+.12*max(0,math.sin((t-bt)*6))*(t>bt+.45)),)*3
        for i,r in enumerate(rays):
            an=i*pi/5; c=(t-bt-.2)
            if c<0: r.location=(0,0,-9); continue
            rr=1.35+.12*math.sin(t*6); r.location=(.35+rr*1.25*math.cos(an),-.6,2.6-1.05+rr*.75*math.sin(an)); r.rotation_euler=(0,-an+pi/2,0)
        Gm['root'].location=(-1.75,-.9,.75+.08*abs(math.sin(t*6))); Gm['armL'].rotation_euler=(0,.15*math.sin(t*7),0); talk(Gm,.5*(t>a+.3)); Gm['head'].rotation_euler=(0,.06*math.sin(t*5),-.25)
        cset(C,(0,-9.6+.6*x,3.0),(0,0,3.2),focus=(0,-.3,3))
    return p
def K_(S):
    sky,HD=mazeset(); S(world=sky[0],ws=sky[1]); sun('day')
    G=gavin((-2.3,-2.0,.1),0,'happy'); dg=dog((-1.2,-2.2,.0),0,.8)
    door=empty((1.2,8.0,0)); box((3.0,.4,4.4),(0,0,2.2),clay('#7b3fa0',.6,.5,0),door,.1); box((1.6,.2,3.0),(0,-.15,1.5),clay('#f6efe4',.5,.4,0),door,.08); box((2.8,.2,.7),(0,-.3,3.6),clay('#7b3fa0',.6,.5,0),door,.08); T3('BUBBLE PAWS',.36,(0,-.42,3.6),'#ffffff',door,ext=.02,em=.9)
    clk=empty((0,0,0)); lathe([(0,0),(.9,0),(.95,.15),(0,.15)],clay('#fbf8f1',.5,.4,.02),clk,(0,0,0)).rotation_euler=(pi/2,0,0); T3('2s',.62,(0,-.25,0),'#e23b3b',clk,ext=.05,em=.4)
    lathe([(.9,0),(1.0,.0),(1.0,.25),(.9,.25)],clay('#c4322c',.5,.4,0),clk,(0,.12,0)).rotation_euler=(pi/2,0,0)
    light('AREA',(-4,-8,12),900,'#fff0d8',4,(0,3,0)); light('AREA',(6,2,8),400,'#ffd9a0',3,(0,3,0))
    C=cam((.2,-11.5,8.5),(.2,4.5,1.2),36,(0,3,1),8); a=ST['K']; go=a+.35
    def p(t):
        s=e(t,a+.05,a+.4)
        for o in HD: o.scale=(1,1,max(.02,1-s)); o.location.z=1.2*(1-s)
        r=e(t,go,go+1.1); dx,dy=1.2-(-2.3),7.2-(-2.0); G['root'].location=(-2.3+dx*r,-2.0+dy*r,.1+.25*abs(math.sin(t*14))*(0<r<1)); G['root'].rotation_euler[2]=math.atan2(-dx,dy)+pi if r<1 else 0
        r2=e(t,go+.05,go+1.15); ex,ey=1.9-(-1.2),7.0-(-2.2); dg['root'].location=(-1.2+ex*r2,-2.2+ey*r2,.2*abs(math.sin(t*14))*(0<r2<1)); dg['root'].rotation_euler[2]=math.atan2(-ex,ey)+pi if r2<1 else 0; dogwalk(dg,t,1 if 0<r2<1 else 0); wag(dg,t)
        HF_walk(G,t*1.8,0,1 if 0<r<1 else 0); G['cape'].rotation_euler=(.5*(0<r<1)+.1,0,0)
        c=pop(t,go+1.15,.35) if t>go+1.15 else .001; clk.scale=(max(.001,c)*1.25,)*3; clk.location=(-1.5,1.2,1.6); clk.rotation_euler=(-.3,0,.15)
        x=frac('K',t); cset(C,(.2,-11.5+1.0*x,8.5),(.2,4.5,1.2),focus=(0,3,1))
    return p
def Lb(S):
    sky=land('day'); S(world=sky[0],ws=sky[1]); sun('day'); [tree((x,y,0),s) for x,y,s in ((-7,8,1.4),(7,10,1.6))]
    G=gavin((-.85,.2,.1),.35,'happy',arms={'L':[(.85,-.35,1.6),(.55,-.95,2.05)],'R':[(-.85,-.35,1.55),(-.15,-.95,2.15)]})
    ph=phone(*held(G,'L',(.55,-.95,2.05),(-.05,-.18,.35),1.02),(-.2,.0,.15),.3,'#eef3f6',.8); g1,b1=site_new(ph)
    bk=empty((0,-.2,0),ph); box((1.98,.04,4.0),(0,.06,0),emit('#1AA6A0',.95),bk,.12,wob=0); tick(bk,(0,-.05,.55),1.6); T3('BOOKED',.42,(0,-.05,-.55),'#ffffff',bk,ext=.02,em=1.2)
    B1=bard((1.6,1.6,.1),-.45,'#2f9c74','#7d4fb0','#c98b5e','#1d1512'); B2=bard((2.7,3.0,.1),-.6,'#e2902c','#c4322c','#f1c9a5','#a4541f')
    nt=[note() for i in range(4)]
    light('AREA',(-4,-6,7),800,'#fff0d8',3,(0,1,2.6)); light('AREA',(5,-3,5),420,'#ffd9a0',2,(1,1,3))
    C=cam((0,-10.4,3.0),(0,1.2,3.6),40,(0,0,2.9),3.2); a=ST['Lb']; tp=L("Tap. Booked.")+.05; gu=L("The bards were gutted.")+.15
    def p(t):
        bk.scale=(1,1,1) if t>tp+.18 else (.001,)*3; g1.scale=(.001,)*3 if t>tp+.18 else (1,1,1); b1.scale=(1-.12*e(t,tp,tp+.08)*(1-e(t,tp+.08,tp+.18)),)*3
        G['armR'].rotation_euler=(-.15*e(t,tp-.15,tp)*(1-e(t,tp+.05,tp+.2)),0,0); G['head'].rotation_euler=(.25,0,.15); look(G,.4,-.6); brows(G,.06); G['root'].location.z=.1+.18*abs(math.sin((t-tp)*8))*(t>tp+.2)*(t<gu)
        dn=e(t,gu,gu+.4)
        for j,Bd in enumerate((B1,B2)):
            pl=1-dn; Bd['armR'].rotation_euler=(.25*math.sin(t*14+j)*pl,0,0); Bd['root'].location.z=.1+.06*abs(math.sin(t*7+j))*pl; Bd['head'].rotation_euler=(.35*dn,0,-.1+.2*j*pl)
            Bd['lute'].rotation_euler=(.6*dn,-.75-.4*dn,0); talk(Bd,.5*pl*(t>a+.2)); brows(Bd,.0,.25*dn)
            if dn>.5: blink(Bd,False)
        for i,n in enumerate(nt):
            c=((t-a)*1.2+i/4)%1
            if t>gu: n.location=(0,0,-9); continue
            n.location=(2.2+1.0*(i%2)+.4*math.sin(c*6),1.4,4.6+1.6*c); n.rotation_euler=(0,.3*math.sin(c*8),0)
        x=frac('Lb',t); cset(C,(0,-10.4+.8*x,3.0),(0,1.2,3.6),focus=(0,0,2.9))
    return p
def M_(S):
    S(world='#ffe9cf',ws=.55); room(); HF.lamps(1,.6,'#ffe0b0',y=-.4,z=5.8)
    dg=dog((.6,1.1,1.3),-.35,1.0); ph=phone(None,(-.35,-.2,1.95),(-.2,0,-.5),.32,'#eef3f6',.85); g1,b1=site_new(ph)
    box((1.8,1.1,1.2),(-.35,-.25,.6),clay('#9a6a42',.5,.6,0),None,.08); box((.5,.3,.15),(-.35,-.1,1.25),clay('#2a2b33',.5,.4,0),None,.04)
    bk=empty((0,-.2,0),ph); box((1.98,.04,4.0),(0,.06,0),emit('#1AA6A0',.95),bk,.12,wob=0); tick(bk,(0,-.05,.55),1.6); T3('BOOKED',.42,(0,-.05,-.55),'#ffffff',bk,ext=.02,em=1.2)
    hm=empty((0,0,0),dg['head']); d=lathe([(0,1.0),(.25,.97),(.42,.85),(.5,.68),(.52,.6)],gloss('#c7ccd4',.22),hm,(0,.02,-.2),wob=.008)
    light('AREA',(-3.5,-7,6),700,'#fff0d8',3,(0,0,2.4)); light('AREA',(3.5,-2,5.6),300,'#ffd9a0',1.5,(0,0,3))
    C=cam((.4,-7.8,2.9),(.3,0,2.2),40,(.3,-.1,2.2),2.8); a=ST['M']; tp=a+(nxt('M')-a)*.45
    FL=dg['legs'][0]
    def p(t):
        u=t-a; rr=e(t,tp-.35,tp-.05)*(1-e(t,tp+.25,tp+.5)); FL.rotation_euler=(-1.1*rr,0,.25*rr); FL.location=(-.27,-.42,.82+.25*rr)
        on=t>tp; bk.scale=(1,1,1) if on else (.001,)*3; g1.scale=(.001,)*3 if on else (1,1,1)
        dg['head'].rotation_euler=(.25*(1-on)+.03*math.sin(t*8),0,-.3*(1-on)+.1*math.sin(t*3)*on); wag(dg,t,1+on); pant(dg,t,on)
        dg['root'].location.z=1.3+.15*abs(math.sin((t-tp)*9))*on
        x=frac('M',t); cset(C,(.4-.2*x,-8.8+.8*x,2.9),(.2,0,2.95),focus=(.3,-.1,2.2))
    return p
def O(S):
    S(world='#0e2f36',ws=.5); box((40,40,.2),(0,0,-.1),clay('#0f4a4a',.6,.6,0),None,.01,wob=0); box((40,.3,30),(0,7,10),clay('#0c3a3d',.8,.6,0),None,.01,wob=0)
    G=gavin((-1.25,.2,0),.15,'happy',cape=True,arms={'R':[(-.85,-.05,1.45),(-.72,-.2,1.0)]}); Gm=groomer((1.15,.3,0),-.15,'happy',s=.95,arms={'R':[(-.85,-.4,1.45),(-.6,-1.0,1.55)]})
    mp=phone(*held(Gm,'R',(-.6,-1.0,1.55),(-.12,-.32,.35),.94),(-.05,-.06,.08),.32,'#eef3f6',.8); site_new(mp)
    dg=dog((.05,-1.3,0),.1,.85,muddy=False,clean=True)
    light('AREA',(-3.5,-7,6),900,'#ffe6c8',3,(0,0,2)); light('AREA',(4,3,6),750,'#45D9D1',2,(0,0,2.6)); light('AREA',(-4.5,3,5),260,'#ffb870',2,(0,0,2.6)); C=cam((.1,-9.6,2.3),(.1,0,1.72),38,(0,-.5,2.6),4)
    def p(t):
        u=t-ST['O']; dc=math.exp(-u*.5); G['root'].location.z=.14*abs(math.sin(u*5.2))*dc; Gm['root'].location.z=.10*abs(math.sin(u*5.2+.8))*dc; G['head'].rotation_euler=(0,.07*math.sin(u*4),.05); Gm['head'].rotation_euler=(0,-.06*math.sin(u*4),.3-.3*e(u,.9,1.2)); look(Gm,-.6*(1-e(u,.9,1.1)),0); blink(G,bl(u,1.2,3.4)); blink(Gm,bl(u,.95,2.7)); talk(G,.6)
        wag(dg,t,1.5); pant(dg,t); dg['head'].rotation_euler=(.04*math.sin(t*9),0,.15*math.sin(t*2)); G['cape'].rotation_euler=(.1+.05*math.sin(t*3),0,0)
    return p
HF.SH=SH; HF.END=END; HF.FN=dict(A=A,B=B_,C=C_,D=D,E=E_,E2=E2,F=F,G=G_,H=H_,I=I_,J=J_,K=K_,Lb=Lb,M=M_,O=O)
if __name__=='__main__':
    m=sys.argv[1]; W=int(sys.argv[2]); spp=int(sys.argv[3]); out=os.path.abspath(sys.argv[4]); os.makedirs(out,exist_ok=True); NF=int(round(END*FPS))
    if m=='stills': HF.run([(int(round(float(x)*FPS)),round(float(x)*FPS)/FPS) for x in sys.argv[5].split(',')],W,spp,out+'/%04d.jpg')
    else:
        a,b=[int(x) for x in m.split('/')]; q=[(i,i/FPS) for i in range(NF)]; HF.run(q[NF*a//b:NF*(a+1)//b],W,spp,out+'/%04d.jpg')
