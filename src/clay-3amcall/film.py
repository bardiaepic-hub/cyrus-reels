import sys,os,json,math,random,importlib.util
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(HERE,'..','clay-hassan'))
import film as HF, claylib as CL
from film import *
_sp=importlib.util.spec_from_file_location('haunt',os.path.join(HERE,'..','clay-haunted','film.py')); HN=importlib.util.module_from_spec(_sp); _sp.loader.exec_module(HN)
T3,phone,held,walk,show,hide=HN.T3,HN.phone,HN.held,HN.walk,HN.show,HN.hide
FB=HF.FB; HERE=os.path.dirname(os.path.abspath(__file__))
TL={o[0]:o[1:] for o in json.load(open(HERE+'/timing.json'))['lines']}; HF.TL=TL
def L(x): return TL[x][0]
def Z(x): return TL[x][1]
BL=[("A",None),("B","Clive."),("C","At night, his phone never rings."),("D","Exhibit A."),("E","Clive's number?"),("F","So Derek searched."),("G","Derek waited."),("H","Clive was round the corner."),
 ("I","The suspect was never a person."),("J","So Clive did the unthinkable."),("K","Next night."),("Lx","Locksmith near me. #2"),("M","Four minutes."),("N","Clive's number? #2"),("O","Can they find you at night?")]
SH=[(n,0 if k is None else math.floor((L(k)-.12)*FPS)/FPS) for n,k in BL]; ST=dict(SH)
END=math.ceil((Z("and I'll DM you how to get started.")+1.0)*FPS)/FPS
def nxt(n): i=[a for a,_ in SH].index(n); return SH[i+1][1] if i+1<len(SH) else END
def frac(n,t): return max(0,min(1,(t-ST[n])/(nxt(n)-ST[n])))
GOLD='#e8b23a'; RED='#d8402f'
# ---------------------------------------------------------------- people
def slippers(P,col='#f4d9e4'):
    m=clay(col,.95,1.6,.05,2.2)
    for k,sx in (('legL',1),('legR',-1)): ball(.3,(sx*.03,-.16,-.86),m,P[k],(1,1.5,.62),wob=.05)
def clive(loc,rotz=0,mood='happy',cap=False,slip=False,**k):
    k.setdefault('fat',1.15); f=k['fat']
    P=person(loc,rotz=rotz,skin='#a8704a',top='#2f5a8a',apron='#8a5a34',legs='#3a3532',hair='quiff',haircol='#d9d6dc',beard='#d9d6dc',mood=mood,**k)
    # key ring on the apron
    kr=empty((.25*f,-.62*f,1.0),P['root']); bpy.ops.mesh.primitive_torus_add(major_radius=.11,minor_radius=.02); o=bpy.context.object; o.parent=kr; o.rotation_euler=(pi/2,0,0); o.data.materials.append(gloss('#c3c9d2',.2))
    for i in range(3): kk=key(kr,(-.05+.06*i,-.02,-.2),('#e8b23a','#c3c9d2','#d8402f')[i],.55); kk.rotation_euler=(0,-.3+.3*i,0)
    if cap:
        H=P['head']; cm=clay('#2f5a8a',.85,1.2,.03,2); lathe([(.74,.92),(.7,1.1),(.5,1.35),(.25,1.55),(.1,1.62),(0,1.63)],cm,H); ball(.2,(.55,.15,1.2),clay('#fbf3e4',.9,1.4,.03,2),H,wob=.05)
        lathe([(.7,.85),(.78,.88),(.77,1.0),(.7,1.02)],clay('#fbf3e4',.9,1.2,.03,2),H)
    if slip: slippers(P,'#8a5a34')
    return P
def derek(loc,rotz=0,mood='sad',wet=0,**k):
    k.setdefault('fat',.92); f=k['fat']
    P=person(loc,rotz=rotz,skin='#f1c9a5',top='#b8405a',legs='#7fa3d9',hair='short',haircol='#7a5230',glasses=True,mood=mood,**k)
    lp=clay('#e9b4c0',.85,1.1,.04,2)
    for sx in (-1,1): tube([(sx*.2,-.36*f,2.2),(sx*.16,-.5*f,1.85),(sx*.02,-.58*f,1.4)],.07,lp,P['root'])
    tube([(-.6*f,-.28*f,1.28),(0,-.57*f,1.24),(.6*f,-.28*f,1.28)],.06,lp,P['root']); ball(.11,(.12,-.6*f,1.2),lp,P['root'],wob=.03)
    for sx in (-1,1): tube([(.1,-.6*f,1.2),(.16+.05*sx,-.62*f,.95),(.2+.1*sx,-.6*f,.72)],.045,lp,P['root'])
    lathe([(.6*f,.62),(.64*f,.75),(.62*f,1.0)],clay('#b8405a',.85,1.1,.04,2),P['root'],sy=.82,wob=.02)
    slippers(P)
    return P
FK=[dict(skin='#7a4a30',top='#3f8f6a',legs='#e6d6b8',hair='curly',haircol='#1d1512'),dict(skin='#f1c9a5',top='#e8a23c',legs='#5a6fd0',hair='bald',haircol='#c4622a',tache='#c4622a'),
    dict(skin='#c98b5e',top='#7d4fb0',legs='#f0c8d8',hair='short',long=True,haircol='#2c1a14'),dict(skin='#a8704a',top='#4f8fd0',legs='#e9e2d0',hat='beanie',haircol='#1d1512')]
# ---------------------------------------------------------------- props
def key(par,loc,col='#e8b23a',s=1,rot=(0,0,0)):
    K=empty(loc,par,rot=rot,s=s); m=gloss(col,.25)
    bpy.ops.mesh.primitive_torus_add(major_radius=.12,minor_radius=.04); o=bpy.context.object; o.parent=K; o.rotation_euler=(pi/2,0,0); o.data.materials.append(m)
    for p in o.data.polygons: p.use_smooth=True
    box((.06,.05,.42),(0,0,-.32),m,K,.02,wob=0); box((.1,.05,.06),(.05,0,-.42),m,K,.02,wob=0); box((.08,.05,.05),(.04,0,-.3),m,K,.02,wob=0); return K
def padlock(par,loc,rot=(0,0,0),s=1):
    P=empty(loc,par,rot=rot,s=s); box((.6,.3,.55),(0,0,0),gloss('#d8a53a',.22),P,.1); box((.07,.04,.16),(0,-.16,-.04),clay('#1a1a1a',.6,.3,0),P,.02,wob=0); ball(.05,(0,-.16,.05),clay('#1a1a1a',.6,.3,0),P,wob=0)
    S=empty((0,0,.2),P); tube([(-.19,0,0),(-.19,0,.32),(0,0,.5),(.19,0,.32),(.19,0,0)],.055,gloss('#c3c9d2',.18),S); return P,S
def ad_card(par,z,title,dist,dcol='#5a6068',w=1.85,sub='Locksmith. Open 24/7'):
    c=empty((0,-.16,z),par); box((w,.1,1.25),(0,0,0),emit('#ffffff',.8),c,.08,wob=.003)
    T3('Sponsored',.13,(-.5,-.06,.44),'#5a6068',c); T3(title,.2,(0,-.06,.18),'#1a4fb8',c); T3(sub,.13,(0,-.06,-.06),'#20242a',c)
    d=T3(dist,.16,(-.38,-.07,-.36),dcol,c,em=.6); box((.7,.07,.26),(.5,-.05,-.36),clay('#1aa6a0',.5,.2,0),c,.08,wob=0); T3('CALL',.13,(.5,-.1,-.36),'#ffffff',c); return c,d
def lamppost(loc,h=6.5,glow=1.0):
    P=empty(loc); m=gloss('#23262e',.35); tube([(0,0,0),(0,0,h/2),(0,0,h)],.09,m,P); tube([(0,0,h),(.3,0,h+.35),(.9,0,h+.3)],.07,m,P)
    lathe([(0,.0),(.36,-.05),(.42,-.3),(0,-.28)],m,P,(.95,0,h+.32)); ball(.2,(.95,0,h),emit('#ffcf7a',20*glow),P,wob=0); lathe([(0,0),(.3,0),(.25,.3),(0,.3)],m,P)
    light('SPOT',(loc[0]+.95,loc[1],loc[2]+h-.2),900*glow,'#ffcf7a',.3,(loc[0]+.95,loc[1],0),spot=70,blend=.8); return P
def rain(n=110,xr=(-6,6),yr=(-3,3),zr=(-.2,10),sp=11,em=.7,seed=5):
    rg=random.Random(seed); m=emit('#9fbcff',em)
    D=[(box((.022,.022,.42),(0,0,-30),m,None,.008,wob=0),rg.uniform(*xr),rg.uniform(*yr),rg.random()) for i in range(n)]
    def f(t,k=1):
        for o,x,y,ph in D:
            c=(t*sp/(zr[1]-zr[0])+ph)%1; o.location=(x,y,zr[1]-(zr[1]-zr[0])*c) if k>0 else (0,0,-30)
    return f
def bricks(w,h,loc,cols,par=None,d=.5):
    B=empty(loc,par); box((w,d,h),(0,.1,h/2),clay('#5a4a48',.9,.8,0),B,.04,wob=0); nr=int(h/.36); nc=int(w/.68)+1
    for r in range(nr):
        for c in range(nc):
            x=-w/2+.34+c*.68-(.17 if r%2 else 0)
            if abs(x)>w/2-.2: continue
            box((.62,.14,.28),(x,-d/2+.03,.2+r*.36),clay(random.choice(cols),.85,.8,0),B,.04,wob=.02)
    return B
def frontdoor(loc=(0,0,0),door='#1f5f8f',num='7',glow=1.0,w=13,win=True,street=True):
    F=empty(loc); bricks(w,8.4,(0,.55,0),['#8a4a40','#7d413f','#96544a','#83483e'],F)
    cr=clay('#efe6d4',.6,.5,0); box((2.7,.45,4.75),(0,.2,2.38),cr,F,.06); box((2.2,.5,4.3),(0,.22,2.17),clay('#2a1d1a',.8,.5,0),F,.02,wob=0)
    hp=empty((-1.0,.02,.12),F); dm=clay(door,.4,.45,.02,1,.5,.25); box((2.0,.16,4.05),(1.0,0,2.02),dm,hp,.06,wob=.004)
    for x in (.55,1.45):
        for z in (1.0,2.9): box((.6,.06,1.35),(x,-.09,z),clay(door,.5,.5,.02),hp,.06,wob=.004)
    g=gloss('#d8a53a',.2); box((.5,.05,.1),(1.0,-.11,1.95),g,hp,.02,wob=0); ball(.08,(1.8,-.13,2.05),g,hp,wob=0); text(num,.42,(1.0,-.12,3.55),g,hp,font=FB,ext=.03,bev=.01)
    box((3.2,1.3,.3),(0,-.5,.15),clay('#b8b2a6',.8,.8,0),F,.05)
    if win: W=empty((-4.0,.2,3.0),F); box((2.4,.3,2.5),(0,0,0),cr,W,.06); box((2.0,.32,2.1),(0,.02,0),emit('#141c3a',.5),W,.02,wob=0); box((.1,.4,2.1),(0,-.02,0),cr,W,.02); box((2.0,.4,.1),(0,-.02,0),cr,W,.02); box((2.7,.6,.18),(0,-.25,-1.3),cr,W,.04)
    ball(.18,(1.75,-.05,4.25),emit('#ffd59a',6*glow),F,(1,1,1.3),wob=0); box((.3,.2,.08),(1.75,.05,4.5),gloss('#23262e',.3),F,.02)
    pv=clay('#6f7280',.6,.7,0,.8)
    for i in (range(-5,6) if street else []): box((1.55,2.4,.3),(i*1.6,-2.2,-.1),pv,F,.06)
    if street: box((40,6,.4),(0,-7,-.32),clay('#343845',.32,.8,0,.6,.6),F,.02,wob=0)
    return F,hp
def marker(loc,txt='A',par=None,s=1):
    M=empty(loc,par,s=s); y=clay('#f5c518',.45,.3,.03)
    for sy in (-1,1): box((.7,.06,.75),(0,sy*.17,.33),y,M,.04,rot=(sy*.42,0,0))
    T3(txt,.42,(0,-.33,.36),'#111111',M,em=.1,rot=(pi/2-.42,0,0)); return M
def snail(loc,par=None,s=1):
    S=empty(loc,par,s=s); b=clay('#c9b48a',.4,.4,.2); tube([(-.45,0,.08),(0,0,.1),(.45,0,.16),(.55,0,.32)],.11,b,S,[.6,1,1,.9])
    for sx in (-.06,.06): tube([(.55,sx,.38),(.6,sx*2,.55),(.62,sx*2.5,.68)],.025,b,S); ball(.04,(.62,sx*2.5,.7),gloss('#1a1a1a',.2),S,wob=0)
    sh=empty((0,0,.4),S); ball(.32,(0,0,0),clay('#b0643a',.5,.8,.05,2),sh,(1,.8,1));
    for i in range(3): bpy.ops.mesh.primitive_torus_add(major_radius=.24-.07*i,minor_radius=.04); o=bpy.context.object; o.parent=sh; o.rotation_euler=(pi/2,0,0); o.location=(.02*i,-.25+.01*i,.02*i); o.data.materials.append(clay('#e3a565',.5,.6,0))
    return S
def fridge(loc,par=None,note=True):
    F=empty(loc,par); w=clay('#f3f0e8',.35,.3,.03); box((2.3,1.9,5.4),(0,0,2.7),w,F,.25); box((2.2,.04,.05),(0,-.96,3.6),clay('#c9c4b8',.5,.4,0),F,.02,wob=0)
    tube([(.85,-1.0,3.9),(.95,-1.12,4.4),(.85,-1.0,4.9)],.06,gloss('#c3c9d2',.2),F); tube([(.85,-1.0,2.4),(.95,-1.12,2.9),(.85,-1.0,3.3)],.06,gloss('#c3c9d2',.2),F)
    for x,z,c in ((-.7,5.0,'#d8402f'),(.3,4.6,'#2f9c74'),(-.4,2.2,'#4f8fd0'),(.2,1.6,'#f5b82e')): ball(.12,(x,-.98,z),clay(c,.4,.3,.05),F,(1,.5,1))
    N=None
    if note:
        N=empty((-.15,-.99,4.1),F,rot=(0,.06,0)); box((1.15,.03,1.3),(0,0,0),clay('#fff2a8',.8,.4,.05),N,.02,wob=.004); ball(.09,(0,-.04,.58),clay('#d8402f',.4,.3,.05),N,(1,.6,1),wob=0)
        ink='#1d2a5a'; T3('CLIVE',.27,(0,-.03,.28),ink,N,em=.15); T3('LOCKSMITH',.17,(0,-.03,-.02),ink,N,em=.15); kk=key(N,(0,-.03,-.32),'#1d2a5a',.7,(0,pi/2,0))
    return F,N
def oldphone(loc,par=None,s=1):
    P=empty(loc,par,s=s); r=clay('#c4322c',.35,.35,.03); lathe([(0,0),(.62,0),(.55,.45),(.3,.6),(0,.6)],r,P,sy=.85); lathe([(0,.0),(.26,0),(.26,.03),(0,.04)],clay('#f3ead6',.5,.4,0),P,(0,-.32,.42),sy=1).rotation_euler=(1.0,0,0)
    H=empty((0,0,.72),P); tube([(-.6,0,0),(-.3,0,.12),(.3,0,.12),(.6,0,0)],.1,r,H); [ball(.17,(sx*.6,0,-.02),r,H,(1,1,.7)) for sx in (-1,1)]; return P,H
def spider(par=None):
    S=empty((0,0,-30),par); k=clay('#1a1a1e',.5,.4,0); ball(.14,(0,0,0),k,S); ball(.09,(0,-.13,-.04),k,S)
    for sx in (-1,1):
        for i in range(4): a=-.9+i*.6; tube([(0,0,0),(sx*.2,math.sin(a)*.2,.1),(sx*.32,math.sin(a)*.33,-.12)],.018,k,S)
    for sx in (-1,1): ball(.03,(sx*.045,-.2,-.01),emit('#ffffff',.8),S,wob=0)
    th=tube([(0,0,0),(0,0,4),(0,0,8)],.006,emit('#dfe6ff',.6),S); return S
def wallclock(loc,par=None,s=1):
    C=empty(loc,par,rot=(pi/2,0,0),s=s); lathe([(0,0),(.6,0),(.66,.08),(.6,.14),(0,.14)],clay('#f3ead6',.5,.4,0),C); lathe([(.6,.0),(.7,.06),(.7,.16),(.6,.18)],clay('#2b2f3d',.5,.4,0),C)
    for i in range(12): a=i*pi/6; box((.04,.06,.1),(.5*math.sin(a),.48*math.cos(a),.15),clay('#2b2f3d',.5,.4,0),C,.01,rot=(0,0,-a),wob=0)
    hh=empty((0,0,.17),C); box((.05,.3,.03),(0,.13,0),clay('#1a1a1a',.5,.4,0),hh,.01,wob=0); mh=empty((0,0,.19),C); box((.035,.46,.03),(0,.2,0),clay('#1a1a1a',.5,.4,0),mh,.01,wob=0); return C,hh,mh
def zz(n=4,par=None):
    return [T3('Z',.5,(0,0,-30),'#ffffff',par,em=1.2,ext=.03) for i in range(n)]
# ---------------------------------------------------------------- sets
def nightstreet(S,glow=1.0,door='#1f5f8f'):
    S(world='#0b1230',ws=.35); F,hp=frontdoor((0,1.2,0),door,glow=glow); nightsky(); lamppost((4.2,-1.3,-.1),6.6,glow)
    light('AREA',(-5,-7,6),260,'#6f8cff',4,(0,0,2.5)); light('AREA',(2,-5,4),90,'#ffb870',2,(0,0,2.5)); light('POINT',(1.75,.6,4.0),90*glow,'#ffd59a',.3)
    return F,hp
def shop(S,night=False):
    S(world='#2a1d18' if night else '#f2d8b0',ws=.25 if night else .5)
    box((16,.3,10),(0,3.2,5),clay('#2f4f5a' if not night else '#1d2f36',.85,.7,0),None,.02,wob=0)
    for i in range(9): box((.5,.12,10),(-7.2+i*1.8,3.03,5),clay('#36606c' if not night else '#20363e',.85,.7,0),None,.02,wob=.01)
    box((16,16,.2),(0,-4,-.1),clay('#6a4a34',.45,.6,0),None,.01,wob=0)
    pb=empty((0,2.95,4.4)); box((7.4,.15,3.6),(0,0,0),clay('#c9a06a',.7,.6,0),pb,.06); rg=random.Random(3); cols=['#e8b23a','#c3c9d2','#d8402f','#2f9c74','#4f8fd0','#e8b23a','#c3c9d2']
    for r in range(4):
        for c in range(10):
            x=-3.3+c*.73; z=1.3-r*.85; box((.05,.25,.05),(x,-.15,z),gloss('#555b66',.3),pb,.01,wob=0); key(pb,(x,-.27,z-.18),rg.choice(cols),.95,(0,rg.uniform(-.15,.15),0))
    box((7.8,.3,.25),(0,-.05,1.9),clay('#8a5a34',.6,.6,0),pb,.04); box((7.8,.3,.25),(0,-.05,-1.9),clay('#8a5a34',.6,.6,0),pb,.04)
    # big key sign hanging on the wall
    kg=key(None,(5.4,2.85,5.6),'#e8b23a',3.2,(0,-.5,0))
    # counter
    ct=clay('#2f5a8a',.5,.5,.02); box((9,1.2,1.7),(0,-1.25,.85),ct,None,.08); box((9.3,1.45,.16),(0,-1.25,1.75),clay('#8a5a34',.4,.5,.03),None,.06)
    sg=empty((0,-1.88,.95)); box((3.6,.06,.9),(0,0,0),clay('#14223a',.5,.4,0),sg,.06); T3("CLIVE'S LOCKS",.4,(0,-.05,0),'#f5d27a',sg,em=.6)
    # key cutting machine on the counter
    km=empty((-3.1,-1.1,1.83)); box((1.2,.7,.5),(0,0,.25),clay('#5a6a7a',.45,.4,0),km,.08); lathe([(0,-.1),(.35,-.1),(.35,.1),(0,.1)],gloss('#c3c9d2',.3),km,(.2,0,.75)).rotation_euler=(pi/2,0,0); box((.2,.2,.5),(-.35,0,.7),clay('#d8402f',.4,.3,0),km,.04)
    if night:
        lamps(1,.55,'#ffcf7a',-.2,6.4); light('AREA',(-4,-6,5),90,'#6f8cff',3,(0,0,2.5)); light('AREA',(.8,-4,3.4),70,'#ffcf7a',1.5,(0,0,3.2)); light('AREA',(3,-4,4),60,'#ffb870',2,(0,0,2.5))
    else:
        lamps(3,.8,'#ffe2b0',-.3,6.6); light('AREA',(-4,-6,6),480,'#fff0d8',3,(0,0,2.6)); light('AREA',(4,-3,5),220,'#bfe0ff',2,(0,0,2.6))
def kitchen(S,night=True):
    S(world='#0b1230' if night else '#ffe9cf',ws=.3)
    wl=clay('#3b5a58' if night else '#a9d3c4',.8,.6,0); box((5.5,.3,10),(-4.25,3,5),wl,None,.02,wob=0); box((4,.3,10),(5.0,3,5),wl,None,.02,wob=0); box((4.5,.3,2.6),(.75,3,1.3),wl,None,.02,wob=0); box((4.5,.3,3.0),(.75,3,8.5),wl,None,.02,wob=0)
    for r in range(4):
        for c in range(6): box((.7,.1,.5),(-6.5+c*.75,2.82,2.3+r*.55),clay('#fbf4e4' if (r+c)%2 else '#e8c7a0',.3,.3,.03),None,.05,wob=.01)
    fr=clay('#efe6d4',.6,.5,0);
    for x in (-1.5,3.0): box((.25,.45,4.6),(x,2.95,4.8),fr,None,.04)
    for z in (2.6,7.0): box((4.75,.45,.25),(.75,2.95,z),fr,None,.04)
    box((.12,.5,4.4),(.75,2.95,4.8),fr,None,.03); box((4.5,.5,.12),(.75,2.95,4.8),fr,None,.03); box((5,.9,.15),(.75,2.6,2.55),fr,None,.04)
    out=box((20,.2,14),(0,12,5),emit('#0f1838' if night else '#bfe3ff',.6),None,.02,wob=0); hedge=[ball(1.2,(x,8,1.8),clay('#1f3a2a' if night else '#5da04c',.9,1,.02),None,(1,.7,1),wob=.08) for x in (-3,-.5,2,4.5)]
    box((24,12,.2),(0,9,-.1),clay('#232a30',.5,.6,0),None,.01,wob=0)
    box((16,16,.2),(0,-4,-.1),clay('#7a5a44',.45,.6,0),None,.01,wob=0)
    ctr=clay('#4f6a86' if night else '#d9a27c',.5,.5,.02); box((5.5,1.6,2.2),(-4.2,2.0,1.1),ctr,None,.06); box((5.7,1.8,.15),(-4.2,2.0,2.25),clay('#f3ead6',.4,.4,.02),None,.05)
    kt=empty((-5.2,2.0,2.35)); lathe([(0,0),(.45,0),(.5,.4),(.38,.8),(0,.85)],gloss('#c4322c',.25),kt); tube([(.4,0,.6),(.7,0,.75),(.85,0,.9)],.06,gloss('#c4322c',.25),kt)
    return out
def bedroom(S):
    S(world='#0b1230',ws=.25); wl=clay('#3a3a5c',.85,.7,0)
    box((6,.3,10),(-4.6,3.2,5),wl,None,.02,wob=0); box((4,.3,10),(4.6,3.2,5),wl,None,.02,wob=0); box((5.2,.3,3.2),(0,3.2,1.6),wl,None,.02,wob=0); box((5.2,.3,2.2),(0,3.2,9.0),wl,None,.02,wob=0)
    for i in range(14): box((.3,.08,.3),(-7+i*1.1 if i<6 else 3+(i-6)*1.1 % 4,3.02,4+2*math.sin(i)),clay('#4a4a70',.8,.6,0),None,.04) if False else None
    fr=clay('#d9cbb0',.6,.5,0)
    for x in (-2.55,2.55): box((.3,.45,4.9),(x,3.1,5.6),fr,None,.04)
    for z in (3.15,8.05): box((5.4,.45,.3),(0,3.1,z),fr,None,.04)
    box((.14,.5,4.8),(0,3.1,5.6),fr,None,.03)
    for sx in (-1,1): box((1.1,.35,5.6),(sx*3.3,2.85,5.3),clay('#6a2a4a',.85,1.2,.03,1.6),None,.15,wob=.05)
    box((30,.2,20),(0,24,6),emit('#101a40',.7),None,.02,wob=0); box((30,20,.2),(0,16,-.1),clay('#2a2f3a',.5,.6,0),None,.01,wob=0)
    bd=clay('#6b4a30',.6,.6,0); box((5.6,.4,3.4),(0,2.75,1.7),bd,None,.1); box((5.4,4.4,.9),(0,.6,.8),clay('#f3ead6',.7,.6,.03),None,.2)
    for x in (-1.3,1.3): ball(.9,(x,2.2,1.7),clay('#fbf8f1',.9,1,.05,1.5),None,(1.1,.45,.55),wob=.04)
    nt=clay('#8a5a34',.6,.6,0); box((1.3,1.2,1.6),(-3.7,1.5,.8),nt,None,.06)
    return bd
def duvet(par=None):
    d=box((5.6,3.4,.7),(0,-.4,1.5),clay('#3f6fb0',.9,1.2,.03,2),par,.3,wob=.06); return d
def teal(S):
    S(world='#0e2f36',ws=.5); box((40,40,.2),(0,0,-.1),clay('#0f4a4a',.6,.6,0),None,.01,wob=0); box((40,.3,30),(0,7,10),clay('#0c3a3d',.8,.6,0),None,.01,wob=0)
def bokeh(n=9,y=14,seed=2,cols=('#ffcf7a','#ff9d5c','#9fbcff')):
    rg=random.Random(seed); return [ball(rg.uniform(.25,.5),(rg.uniform(-6,6),y,rg.uniform(1,9)),emit(rg.choice(cols),rg.uniform(3,7)),wob=0,seg=16) for i in range(n)]
def stamp(par,loc):
    S=empty(loc,par); r=emit('#e0312a',1.4)
    for z in (.62,-.62): box((4.2,.06,.12),(0,0,z),r,S,.03,wob=0)
    for x in (-2.04,2.04): box((.12,.06,1.36),(x,0,0),r,S,.03,wob=0)
    T3('CASE CLOSED',.62,(0,-.04,0),'#e0312a',S,em=1.4,ext=.05); return S
# ---------------------------------------------------------------- shots
def A(S):
    S(world='#0b1230',ws=.35); nightsky(); rg=random.Random(4)
    doors=[('#1f5f8f','3'),('#c4322c','5'),('#2f8f5a','7'),('#e8b23a','9')]; P=[];SL=[]
    for i,(dc,n) in enumerate(doors):
        x=i*4.2; F,hp=frontdoor((x,1.6,0),dc,n,glow=.7,w=4.2,win=False,street=False); 
        if i==0:
            for j in range(-6,14): box((1.55,2.4,.3),(j*1.6,-.6,-.1),clay('#6f7280',.6,.7,0,.8),None,.06)
            box((40,6,.4),(6,-5.4,-.32),clay('#343845',.32,.8,0,.6,.6),None,.02,wob=0); bricks(8,8.4,(-6.2,2.15,0),['#8a4a40','#7d413f','#96544a'])
        q=dict(FK[i]); q.pop('legs',None); p=person((x,-.6,.05),rotz=[-.55,-.6,-.65,-.7][i],mood='sad',legs=['#e6d6b8','#5a6fd0','#f0c8d8','#e9e2d0'][i],arms={'R':[(-.75,-.3,1.45),(-.4,-.7,1.6)],'L':[(.75,-.3,1.45),(.4,-.7,1.6)]},**q)
        for k_ in ('legL','legR'):
            for o in list(p[k_].children):
                if o.data and len(o.data.materials) and o.data.materials[0].name.startswith('clay#2a2422'): o.hide_render=True
        P.append(p); sc=['#f4d9e4','#bfe3ff','#ffe9a8','#d9f0c8'][i]; m=clay(sc,.95,1.6,.05,2.2)
        SL.append([ball(.3,(x+sx*.3,-.75,.08),m,None,(1,1.5,.62),wob=.05) for sx in (-1,1)])
    puffs=[[ball(.3,(0,0,-30),clay('#e8ecf4',.9,1,.2),None,wob=.06,seg=16) for j in range(6)] for i in range(4)]
    lamppost((-2.2,-1.8,-.1),6.6,.8); rf=rain(200,(-6,14),(-5,2),(-.2,11),10,.5)
    light('AREA',(-5,-9,7),620,'#6f8cff',6,(4,0,2.5)); light('AREA',(2,-6,4),200,'#ffb870',3,(4,0,2.5))
    C=cam((-5.2,-8.6,3.6),(5,1,2.4),34,(1.5,-.6,2.6),5.6); v=L("Clive's customers vanish.")+.55
    def p(t):
        x=frac('A',t); rf(t)
        for i,q in enumerate(P):
            tv=v+.22*i; g=e(t,tv-.05,tv+.08); s=max(.001,1-g); q['root'].scale=(s,s,s) if g<1 else (.001,)*3
            q['root'].location.z=.05+.04*abs(math.sin(t*14+i))*(1-g); q['head'].rotation_euler=(.05,0,.25*math.sin(t*1.7+i*2)); look(q,.5*math.sin(t*1.7+i*2),-.2); blink(q,bl(t,.6+i*.7,2.4+i*.5)); talk(q,0)
            for j,o in enumerate(puffs[i]):
                u=t-tv
                if 0<u<.6: a=j*math.tau/6; o.location=(i*4.2+.9*u*math.cos(a)*2,-.9,1.8+1.6*u*math.sin(a)+.5); o.scale=(max(.001,(1-u/.6)*1.3),)*3
                else: o.location=(0,0,-30)
        cset(C,(-5.2+1.2*x,-8.6+1.4*x,3.6),(5,1,2.5),focus=(1.5,-.6,2.6))
    return p
def B_(S):
    shop(S); c=clive((0,.1,0),.05,'happy',arms={'R':[(-1.05,-.4,1.7),(-1.0,-.9,2.3)],'L':[(1.05,-.4,1.7),(1.0,-.9,2.35)]})
    pl,sh=padlock(c['handL'],(0,-.18,-.42),(0,0,0),1.0); kk=key(c['handR'],(0,-.2,-.35),'#c3c9d2',1.1,(0,.6,0))
    C=cam((.2,-8.6,3.3),(0,0,3.35),40,(0,-.8,3),3.5); a=L("Never met a lock he couldn't open."); o_=Z("Never met a lock he couldn't open.")-.35
    def p(t):
        x=frac('B',t); g=e(t,o_,o_+.12); sh.location.z=.2+.32*g; pl.rotation_euler=(0,.18*math.sin((t-o_)*30)*(o_<t<o_+.4),0)
        tw=e(t,a,a+.35); c['armR'].rotation_euler=(-.25*tw,0,.15*math.sin(t*10)*tw*(1-g)); kk.rotation_euler=(0,.6+2*tw,0)
        lk=L("Locksmith."); c['head'].rotation_euler=(.04+jit(t,1),.06*math.sin(t*3),.1*math.sin(t*2)-.15*e(t,lk,lk+.2)*(1-e(t,a,a+.3))); look(c,.3*math.sin(t*2)*(1-g)+.55*g,-.2*(1-g)+.1*g); brows(c,.07*g); talk(c,0); blink(c,bl(t,ST['B']+.5,a+.6))
        c['root'].scale=(1,1,1+.025*g); cset(C,(.2-.3*x,-8.8+1.1*x,3.3),(0,0,3.35),focus=(0,-.8,3))
    return p
def C_(S):
    shop(S,True); c=clive((0,.1,0),.0,'sad',arms={'R':[(-1.0,-.3,1.5),(-.6,-.95,1.75)],'L':[(1.0,-.3,1.5),(.6,-.95,1.75)]})
    ph,hs=oldphone((1.55,-1.2,1.83),None,.75); mob=phone(None,(-1.6,-1.25,1.86),(pi/2,0,-.3),.22,'#0d1016',.2); wc,hh,mh=wallclock((-3.9,2.95,6.2)); sp=spider()
    C=cam((0,-8.4,3.3),(0,0,2.75),40,(0,-1.1,2.4),3.2); w=L("So where did they go?")
    def p(t):
        x=frac('C',t); u=t-ST['C']; hh.rotation_euler=(0,0,-1.2-u*.4); mh.rotation_euler=(0,0,-u*4.5)
        sp.location=(1.55,-1.2,8.5-5.9*e(t,ST['C']+.2,ST['C']+2.0)+.05*math.sin(t*3)); sp.rotation_euler=(0,0,.3*math.sin(t*2))
        g=e(t,w,w+.3); c['armR'].rotation_euler=(-.2*g,.7*g,.0); c['armL'].rotation_euler=(-.2*g,-.7*g,0); c['root'].location.z=.06*g
        c['head'].rotation_euler=(.25*(1-g)+jit(t,2),.12*g,-.3*(1-g)); look(c,.6*(1-g),-.8*(1-g)); brows(c,.08*g,.1*g); blink(c,bl(t,ST['C']+1.1)); talk(c,0)
        cset(C,(0,-8.4+.9*x,3.3),(0,0,2.75+.2*x),focus=(0,-1.1,2.4))
    return p
def D_(S):
    F,hp=nightstreet(S); d=derek((0,-1.0,.15),0,'sad',arms={'R':[(-.75,-.25,1.4),(-.6,-.55,1.15)],'L':[(.75,-.25,1.4),(.6,-.55,1.15)]})
    mk=marker((-1.6,-2.4,0)); rf=rain(130,(-6,6),(-5,1),(-.2,10),10,.55); fl=light('AREA',(0,-8,4),0,'#ffffff',3,(0,0,2.5))
    C=cam((0,-9.8,3.0),(0,0,2.85),40,(0,-1.3,2.6),4); a=L("Exhibit A."); lo=L("Locked out."); gw=L("In his dressing gown.")
    def p(t):
        x=frac('D',t); rf(t); hp.rotation_euler=(0,0,-.55*(1-e(t,lo-.15,lo+.02))); s=pop(t,a,.3) if t>a else .001; mk.scale=(s,)*3
        fl.data.energy=6000*max(0,1-(t-a)/.18) if t>a else 0
        jm=e(t,lo,lo+.08)*(1-e(t,lo+.3,lo+.6)); d['root'].location.z=.15+.25*jm*(t>lo)
        pt=e(t,gw,gw+.2); sw=math.sin(t*16)*pt; d['armR'].rotation_euler=(.3*sw,0,0); d['armL'].rotation_euler=(-.3*sw,0,0)
        tn=e(t,lo,lo+.15)*(1-e(t,lo+.6,lo+.9)); d['head'].rotation_euler=(.05+.15*pt+jit(t,3),0,1.0*tn); look(d,.0,-.7*pt); brows(d,.06*tn); talk(d,.7*tn); blink(d,bl(t,ST['D']+.4,gw+.5))
        cset(C,(0,-9.8+1.2*x,3.0),(0,0,2.85),focus=(0,-1.3,2.6))
    return p
def E_(S):
    kitchen(S); fg,nt=fridge((-2.6,1.0,0)); d=derek((.75,3.75,1.15),pi*0,'sad',arms={'R':[(-.75,-.3,1.6),(-.75,-.55,2.6)],'L':[(.75,-.3,1.6),(.75,-.55,2.6)]})
    rf=rain(90,(-1.5,3),(3.5,4.6),(-.2,8),9,.6); light('AREA',(.75,6.5,6),140,'#9fbcff',2,(.75,5,3)); light('AREA',(-4,-6,6),180,'#6f8cff',3,(-2,1,3)); light('POINT',(-2.6,-2.5,4.6),70,'#ffe2b0',1); light('AREA',(.75,.5,5.0),260,'#ffe2b0',1.5,(.75,3.75,5.0))
    C=cam((-2.6,-6.5,4.2),(-2.6,0,4.1),40,(-2.7,0,4.1),3); a=L("Inside.")
    def p(t):
        x=frac('E',t); rf(t); g=e(t,a-.35,a+.1); tg=mix((-2.6,0,4.1),(.7,3.7,4.9),g); cset(C,mix((-2.6,-6.5,4.2),(-.4,-6.0,3.9),g),tg,focus=mix((-2.7,0,4.1),(.75,3.3,5.0),g))
        nt.rotation_euler=(0,.06+.03*math.sin(t*2),0); d['head'].rotation_euler=(.0,.03*math.sin(t*5),.05*math.sin(t*1.3)); look(d,-.6,-.1); brows(d,.05); blink(d,bl(t,a+.35)); d['root'].location.x=.75+.02*math.sin(t*20); d['root'].location.z=1.15
        tp=math.sin(t*9)*e(t,a+.2,a+.4); d['armL'].rotation_euler=(.15*tp,0,0)
    return p
def phoneshot(S,mine):
    S(world='#0b1230',ws=.35); bokeh(); rf=rain(70,(-5,5),(1,6),(-1,10),9,.45); box((40,.3,30),(0,16,8),emit('#0d1530',.4),None,.01,wob=0)
    ph=phone(None,(0,0,2.55),(-.05,0,0),1.12,'#eef3f6',.8); box((1.8,.08,.42),(0,-.13,1.5),emit('#ffffff',.8),ph,.16,wob=0); full='locksmith near me'; tx=T3(full,.15,(0,-.18,1.5),'#20242a',ph)
    T3('Results',.13,(-.6,-.14,1.05),'#5a6068',ph)
    if mine: ac,dt=ad_card(ph,.3,"Clive's Locks",'4 min away','#1a8f4a')
    else: ac,dt=ad_card(ph,.3,'Locksmith 24/7','40 min away','#d8402f',sub='Call any time')
    gr=[box((1.75,.06,.42),(0,-.13,-.75-.55*i),emit('#ffffff',.55),ph,.06,wob=0) for i in range(3)]
    light('AREA',(-3.5,-6,6),360,'#dfe6ff',3,(0,0,3)); light('AREA',(4,1,6),300,'#45D9D1',2,(0,0,3)); C=cam((0,-7.0,2.75),(0,0,2.7),40,(0,-.3,2.7),3)
    return ph,tx,full,ac,dt,gr,rf,C
def F(S):
    ph,tx,full,ac,dt,gr,rf,C=phoneshot(S,False); a=L("Locksmith near me."); b=L("Top result."); fm=L("Forty minutes away.")
    def p(t):
        x=frac('F',t); rf(t); k=int(max(0,min(1,(t-a+.15)/(Z("Locksmith near me.")-a)))*len(full)); tx.data.body=full[:k]+('|' if int(t*6)%2 or k<len(full) else '')
        r=pop(t,b-.15,.35) if t>b-.15 else .001; ac.scale=(r,)*3; [show(o,t>b-.2) for o in gr]
        q=1+.25*math.sin(max(0,min(1,(t-fm)/.35))*pi)*(t>fm); dt.scale=(q,q,q)
        cset(C,(0,-7.0+.5*x,2.75),(0,0,2.7+.1*x),focus=(0,-.3,2.7))
    return p
def G(S):
    F_,hp=nightstreet(S,.9); d=derek((0,-1.0,.15),0,'sad',arms={'R':[(-.6,-.45,1.45),(-.25,-.7,1.75)],'L':[(.6,-.45,1.45),(.25,-.7,1.75)]})
    rf=rain(260,(-6,6),(-5,1),(-.2,10),13,.75,9); sn=snail((-3.2,-2.0,.05),None,.9); pd=lathe([(0,.02),(1.6,.015),(2.0,0)],clay('#3fb2ea',.12,.25,.05,.6,.7,.5),None,(0,-1.4,.08),sy=.6,wob=.05)
    drip=[ball(.05,(0,0,-30),clay('#9fd8ff',.1,.2,.05),None,(1,1,1.4),wob=0,seg=12) for i in range(3)]
    mn=ball(.8,(-6,9,9),emit('#ffe9b8',1.1),wob=.04)
    C=cam((0,-10.2,3.0),(0,0,2.9),40,(0,-1.3,2.7),3.5); h=L("Two hours.")
    def p(t):
        x=frac('G',t); rf(t); u=t-ST['G']; sn.location.x=-3.2+5.6*x; sn.rotation_euler=(0,0,.05*math.sin(t*3)); mn.location=(-6+12*x,9,9+2.5*math.sin(x*pi))
        pd.scale=(.4+.9*x,.4+.9*x,1); sh=.025*math.sin(t*60); d['root'].location=(sh,-1.0,.15); d['head'].rotation_euler=(.1+.1*e(t,h,h+.3),0,.04*math.sin(t*50)); look(d,-.6*e(t,h,h+.3),-.2-.4*e(t,h,h+.3)); brows(d,-.02); blink(d,bl(t,ST['G']+.8,h+.4)); talk(d,.25*abs(math.sin(t*40)))
        for i,o in enumerate(drip): c=((t*1.4+i/3)%1); o.location=(0,-1.72-.05*c,4.95-1.6*c*c) if c<.85 else (0,0,-30)
        cset(C,(.1*math.sin(x*pi),-10.2+1.2*x,3.0),(0,0,2.9),focus=(0,-1.3,2.7))
    return p
def H_(S):
    bedroom(S); c=clive((0,1.05,.05),0,'happy',cap=True,arms={'R':[(-1.0,-.35,1.5),(-.55,-.9,1.45)],'L':[(1.0,-.35,1.5),(.55,-.9,1.45)]},head_rot=(0,.25,0))
    duvet(); mob=phone(None,(-3.65,1.5,1.62),(pi/2,0,.2),.2,'#0d1016',.2)
    # the street through the window: Derek under the lamp in the rain
    F,hp=frontdoor((1.3,10.5,1.2),'#1f5f8f',w=9,win=False,street=False); box((12,4,.3),(1.3,8,1.1),clay('#6f7280',.6,.7,0,.8),None,.04,wob=0); d=derek((1.3,9.0,1.35),0,'sad',arms={'R':[(-.6,-.45,1.45),(-.25,-.7,1.75)],'L':[(.6,-.45,1.45),(.25,-.7,1.75)]}); rf=rain(120,(-3,5),(5,8.5),(1,11),12,.8)
    lm=empty((-3.7,1.5,1.6)); lathe([(0,0),(.25,0),(.1,.1),(.08,.8),(0,.8)],gloss('#2a2a2a',.3),lm); lathe([(.3,.7),(.45,1.3),(.5,1.32)],clay('#e9d9b8',.7,.6,.15),lm,thick=.03); ball(.16,(0,0,1.0),emit('#ffd59a',8),lm,wob=0); light('POINT',(-3.4,1.0,2.9),120,'#ffcf7a',.4)
    light('SPOT',(1.3,6,8),1600,'#ffcf7a',.3,(1.3,9.0,2.5),spot=45); light('AREA',(-3,-6,6),110,'#6f8cff',4,(0,1,2.5)); light('AREA',(3,-2,3),40,'#ffb870',2,(0,1,2.5))
    zs=zz(4); C=cam((-1.0,-7.6,3.9),(.3,3,4.3),36,(0,.5,3.6),5.6); cr=L("Clive was round the corner.")
    def p(t):
        x=frac('H',t); rf(t); br=math.sin(t*2.4); c['root'].location.z=.05+.04*br; c['head'].rotation_euler=(-.18+.05*br,.22,0); blink(c,True); talk(c,.35+.25*br); brows(c,.0)
        for i,z in enumerate(zs): cu=((t*.45+i/4)%1); z.location=(.6+.9*cu+.15*math.sin(t*3+i),.6,5.0+2.2*cu); z.scale=(max(.001,(.4+cu)*(1-cu)*2.2),)*3; z.rotation_euler=(pi/2,0,.3*math.sin(t+i))
        d['root'].location.z=1.35+.015*math.sin(t*50)
        cset(C,(-1.0+.4*x,-7.6+.6*x,3.9),(.3,3,4.3),focus=(0,.5,3.6))
    return p
def I_(S):
    S(world='#08090c',ws=.15); box((20,.3,14),(0,3,6),clay('#2a2420',.85,.7,0),None,.02,wob=0); box((20,20,.2),(0,-6,-.1),clay('#1f1a18',.6,.6,0),None,.01,wob=0)
    bd=empty((0,2.7,4.2)); box((7.4,.2,5.2),(0,0,0),clay('#b0804a',.9,1.2,0,3),bd,.08);
    for z in (2.7,-2.7): box((7.8,.32,.24),(0,-.05,z),clay('#5a3a2a',.6,.5,0),bd,.04)
    for x in (-3.8,3.8): box((.24,.32,5.6),(x,-.05,0),clay('#5a3a2a',.6,.5,0),bd,.04)
    def card_(x,z,txt,r=0,col='#f3ead6',ink='#20242a',sz=.3):
        c=empty((x,-.13,z),bd,rot=(0,r,0)); box((1.6,.04,1.05),(0,0,0),clay(col,.8,.5,.03),c,.03,wob=.004); T3(txt,sz,(0,-.03,0),ink,c,em=.12); ball(.08,(0,-.06,.42),clay('#d8402f',.4,.3,.05),c,wob=0); return c
    cs=[card_(-1.55,1.55,'DEREK',.08),card_(1.55,1.6,'CLIVE',-.06),card_(-1.55,-1.65,'3AM',-.1,sz=.42),card_(1.55,-1.6,'40 MIN',.07)]
    cen=empty((0,-.2,0),bd); fr=empty((0,0,0),cen); box((1.9,.05,1.3),(0,0,0),clay('#f3ead6',.8,.5,.03),fr,.03,wob=.004); T3('?',.8,(0,-.04,0),'#d8402f',fr,em=.4)
    bk=empty((0,0,0),cen,rot=(0,0,pi)); box((1.9,.05,1.3),(0,0,0),emit('#ffffff',.8),bk,.04,wob=.003); T3('Sponsored',.15,(-.45,-.05,.42),'#5a6068',bk); T3('THE AD',.42,(0,-.05,.02),'#1a4fb8',bk,em=.5); box((.9,.06,.24),(0,-.04,-.38),clay('#1aa6a0',.5,.2,0),bk,.08,wob=0)
    rd=clay('#d81f1f',.5,.3,.05)
    for (x,z) in ((-1.55,1.97),(1.55,2.02),(-1.55,-1.23),(1.55,-1.18)): tube([(x,-.3,z),((x)*.5,-.32,(z+.6)*.5),(0,-.34,.6)],.025,rd,bd)
    lp=empty((0,-2.5,8.2)); tube([(0,0,3),(0,0,1.5),(0,0,0)],.02,gloss('#222222'),lp); lathe([(.08,.0),(.25,-.05),(.6,-.6),(.62,-.62)],clay('#2f5a3a',.4,.4,.02),lp,thick=.02); ball(.18,(0,0,-.35),emit('#ffe2b0',14),lp,wob=0)
    sl=light('SPOT',(0,-2.5,7.8),2600,'#ffe2b0',.3,(0,2.7,4.2),spot=55,blend=.5); sl.parent=lp; sl.location=(0,0,-.3); sl.rotation_euler=(V((0,2.7,4.2))-V((0,-2.5,7.8))).to_track_quat('-Z','Y').to_euler()
    light('AREA',(-4,-6,4),40,'#6f8cff',3,(0,2,4))
    C=cam((0,-6.6,4.0),(0,2.7,4.15),40,(0,2.4,4.2),4); a=L("It was an ad.")
    def p(t):
        x=frac('I',t); lp.rotation_euler=(.06*math.sin(t*1.8),.05*math.sin(t*1.4),0); g=e(t,a-.1,a+.25); cen.rotation_euler=(0,0,pi*g); s=1+.35*math.sin(min(1,max(0,(t-a-.1)/.45))*pi); cen.scale=(s,s,s); cen.location.y=-.2-.6*math.sin(g*pi)
        for i,c in enumerate(cs): c.rotation_euler=(0,c.rotation_euler[1],0)
        cset(C,(0,-6.6+1.6*x,4.0),(0,2.7,4.15),focus=(0,2.4,4.2))
    return p
def J_(S):
    shop(S,True); c=clive((0,.1,0),0,'smug',arms={'R':[(-1.0,-.3,1.55),(-.55,-.9,1.95)],'L':[(1.0,-.3,1.55),(.55,-.9,1.95)]})
    mp=phone(None,(1.1,-1.4,2.3),(-.25,0,-.15),.55,'#eef3f6',.7); ac,dt=ad_card(mp,.4,"Clive's Locks",'4 min away','#1a8f4a'); [box((1.7,.05,.3),(0,-.13,-.85-.45*i),emit('#ffffff',.55),mp,.04,wob=0) for i in range(3)]
    fl=light('AREA',(-6,-3,8),0,'#cfe0ff',6,(0,0,3)); sp_=light('SPOT',(0,-4,8),1800,'#ffe2b0',.3,(0,0,3),spot=35,blend=.4)
    C=cam((0,-8.2,3.3),(0,0,3.0),40,(0,-1.3,3.0),3.2); h=L("He got his own.")
    def p(t):
        x=frac('J',t); u=t-ST['J']; fl.data.energy=5000*(max(0,1-abs(u-.35)/.08)+max(0,1-abs(u-.6)/.06))
        g=pop(t,h-.05,.4) if t>h-.05 else 0; ac.scale=(max(.001,min(1.1,g)),)*3; tl=e(t,h-.1,h+.3)
        mp.location=(1.1-.5*tl,-1.4-.6*tl,2.3+.5*tl); mp.rotation_euler=(-.25+.25*tl,0,-.15+.15*tl)
        c['head'].rotation_euler=(.18*(1-tl)+jit(t,4),0,0); look(c,.7*(1-tl),-.6*(1-tl)); brows(c,-.04+.08*tl,-.08); blink(c,bl(t,ST['J']+.9)); talk(c,0)
        cset(C,(0,-8.2+1.2*x,3.3),(0,0,3.0+.15*x),focus=(0,-1.3,3.0))
    return p
def K_(S):
    F_,hp=nightstreet(S,1.0,'#1f5f8f'); d=derek((0,-1.0,.15),0,'sad',arms={'R':[(-.75,-.25,1.4),(-.6,-.55,1.15)],'L':[(.75,-.25,1.4),(.6,-.55,1.15)]})
    mk=marker((-1.6,-2.4,0),'A'); rf=rain(150,(-6,6),(-5,1),(-.2,10),10,.6,11)
    C=cam((0,-9.6,3.0),(0,0,2.85),40,(0,-1.3,2.6),4); lo=L("Locked out. #2"); ag=L("Again.")
    def p(t):
        x=frac('K',t); rf(t); hp.rotation_euler=(0,0,-.7*(1-e(t,lo-.2,lo))); jm=e(t,lo,lo+.08)*(1-e(t,lo+.3,lo+.6)); d['root'].location.z=.15+.25*jm*(t>lo)
        fp=e(t,ag-.1,ag+.15); d['armL'].rotation_euler=(-1.75*fp,0,.5*fp); d['head'].rotation_euler=(.05+.2*fp,0,0); look(d,0,-.2*(1-fp)); blink(d,fp>.6 or bl(t,ST['K']+.5)); brows(d,-.03); talk(d,0)
        cset(C,(0,-9.6+1.1*x,3.0),(0,0,2.85),focus=(0,-1.3,2.6))
    return p
def Lx(S):
    ph,tx,full,ac,dt,gr,rf,C=phoneshot(S,True); a=L("Locksmith near me. #2"); b=L("Top result. #2"); cl=L("Clive. #2")
    c=clive((0,.95,.7),0,'happy',s=.85,arms={'R':[(-.9,-.1,1.9),(-1.0,-.35,2.6)],'L':[(.9,-.1,1.9),(1.0,-.35,2.6)]}); kk=key(c['handR'],(0,-.2,-.35),'#e8b23a',1.3,(0,.3,0))
    def p(t):
        x=frac('Lx',t); rf(t); k=int(max(0,min(1,(t-a+.15)/(Z("Locksmith near me. #2")-a)))*len(full)); tx.data.body=full[:k]+('|' if int(t*6)%2 or k<len(full) else '')
        r=pop(t,b-.12,.3) if t>b-.12 else .001; ac.scale=(r,)*3; [show(o,t>b-.2) for o in gr]
        q=pop(t,cl-.05,.42) if t>cl-.05 else 0; on=t>cl-.07; c['root'].scale=(.85*max(.001,q),)*3 if on else (.001,)*3; c['root'].location=(0,.95,.7+1.5*q); c['armR'].rotation_euler=(0,.25*math.sin(t*10),0); c['armL'].rotation_euler=(0,-.25*math.sin(t*10),0); c['head'].rotation_euler=(0,.07*math.sin(t*7),0); talk(c,0)
        ph.location.z=2.55-1.2*e(t,cl,cl+.3); cset(C,(0,-7.0+.4*x-1.6*e(t,cl,cl+.4),2.75+.6*e(t,cl,cl+.4)),(0,0,2.7+.7*e(t,cl,cl+.4)),focus=(0,-.3,2.7+.8*e(t,cl,cl+.4)))
    return p
def M_(S):
    F_,hp=nightstreet(S,1.0); inside=box((2.1,.3,4.1),(0,2.0,2.17),emit('#ffd59a',2.0),None,.02,wob=0); wl=light('AREA',(0,1.6,2.2),0,'#ffd59a',2,(0,-4,1.5))
    c=clive((-1.6,-1.1,.0),.55,'happy',cap=True,slip=True,arms={'L':[(.85,-.35,1.5),(.62,-.9,1.85)],'R':[(-.9,-.2,1.5),(-.95,-.45,1.1)]}); bx=empty((-.25,-.15,-.25),c['handR']); box((.9,.5,.6),(0,0,-.25),clay('#d8402f',.4,.4,.02),bx,.06); tube([(-.3,0,.05),(0,0,.3),(.3,0,.05)],.04,gloss('#23262e',.3),bx)
    kk=key(c['handL'],(0,-.2,-.35),'#e8b23a',1.1,(0,.3,0))
    d=derek((1.5,-1.4,.0),-.4,'happy',arms={'R':[(-.9,-.1,1.9),(-1.0,-.3,2.6)],'L':[(.9,-.1,1.9),(1.0,-.3,2.6)]}); rf=rain(70,(-6,6),(-5,1),(-.2,10),8,.45,13)
    st=stamp(None,(0,-3.6,1.35)); sw=empty((2.4,-3.4,4.6));
    C=cam((0,-11.6,3.1),(0,0,2.75),38,(0,-1.4,2.6),4.5); fm=ST['M']; op=L("Door open."); cc=L("Case closed.")
    def p(t):
        x=frac('M',t); rf(t); u=t-fm; en=e(t,fm,fm+.6); c['root'].location=(-1.6-2.6*(1-en),-1.1,.0);
        if en<1: walk(c,t,0,1,9)
        else: c['legL'].rotation_euler=c['legR'].rotation_euler=(0,0,0); c['root'].location.z=0
        tw=e(t,op-.35,op-.05); c['armL'].rotation_euler=(0,.6*tw*math.sin(t*14)*(t<op),0)
        g=e(t,op,op+.35); hp.rotation_euler=(0,0,-1.6*g); wl.data.energy=900*g; inside.scale=(1,1,1)
        dj=e(t,op+.15,cc-.1); d['root'].location=(1.5-1.5*dj,-1.4+2.6*dj,.0+.6*math.sin(dj*pi)); d['root'].rotation_euler=(0,0,-.4+.4*dj); d['root'].scale=(max(.001,1-.35*dj),)*3
        d['head'].rotation_euler=(0,0,0); talk(d,.7*e(t,op,op+.2)); look(d,-.3,0)
        c['head'].rotation_euler=(.05,0,.2); look(c,.4,-.2); blink(c,bl(t,fm+.9)); talk(c,0)
        sc=e(t,cc-.05,cc+.12); s=max(.001,3.2-2.2*sc) if t>cc-.05 else .001; st.scale=(s,s,s); st.rotation_euler=(0,-.12*sc,0); st.location=(0,-3.6,1.35)
        sh=.08*math.exp(-6*max(0,t-cc-.12))*(t>cc+.12); cset(C,(jit(t,5,1)*sh,-11.6+.9*x,3.1+jit(t,6,1)*sh),(0,0,2.75),focus=(0,-1.4,2.6))
    return p
def N_(S):
    kitchen(S,False); fg,nt=fridge((-2.5,1.0,0)); d=derek((-.2,-.6,0),.25,'happy',arms={'R':[(-.9,-.3,1.55),(-1.2,-.4,2.0)],'L':[(.8,-.4,1.5),(.55,-.95,1.75)]})
    mg=empty((0,-.18,-.38),d['handL']); lathe([(0,0),(.22,0),(.24,.4),(0,.4)],clay('#1aa6a0',.4,.3,.02),mg,thick=.03); tube([(.22,0,.1),(.36,0,.2),(.22,0,.32)],.04,clay('#1aa6a0',.4,.3,.02),mg)
    st=[ball(.07,(0,0,-30),clay('#ffffff',.9,.4,.3),None,wob=.05,seg=14) for i in range(5)]
    c=clive((1.95,.3,0),-.3,'happy',arms={'R':[(-.9,-.25,1.5),(-.7,-.7,1.3)],'L':[(.95,-.2,1.6),(1.05,-.45,2.4)]}); kk=key(c['handL'],(0,-.2,-.35),'#e8b23a',1.1,(0,.3,0))
    light('AREA',(-3,-6,6),520,'#fff0d8',3,(0,0,2.6)); light('AREA',(3,-3,5),220,'#ffc58a',2,(0,0,2.6))
    C=cam((-.3,-9.6,3.7),(-.3,0,3.5),34,(-.6,-.6,3.2),4.5); sf=L("Still on the fridge."); ins=L("Inside. #2")
    def p(t):
        x=frac('N',t); pt=e(t,sf-.1,sf+.25); d['armR'].rotation_euler=(0,0,0); d['head'].rotation_euler=(.0,.05*math.sin(t*3),.35*pt); look(d,-.7*pt,.1)
        wk=bl(t,ins+.15) or (ins+.15<t<ins+.5); d['blink'][1].scale=(1,1,1) if wk else (.001,)*3; d['pup'][1].scale=(.001,)*3 if wk else (1,1,1)
        for i,o in enumerate(st): cu=((t*.7+i/5)%1); o.location=(.5+.1*math.sin(cu*6+i),-1.5,3.6+1.0*cu); o.scale=(max(.001,(.5+cu)*(1-cu)*1.3),)*3
        c['head'].rotation_euler=(0,0,-.2); look(c,-.5,0); blink(c,bl(t,ST['N']+.6)); brows(c,.05); talk(c,0); kk.rotation_euler=(0,.3+.4*math.sin(t*6),0)
        cset(C,(-.3-.3*x,-9.6+.7*x,3.7),(-.3,0,3.5),focus=(-.6,-.6,3.2))
    return p
def O_(S):
    teal(S); c=clive((-1.05,0,0),.12,'happy',arms={'L':[(.85,-.4,1.45),(.72,-1.0,1.5)]}); d=derek((1.15,.35,0),-.15,'happy',s=.97,arms={'R':[(-1.0,-.05,1.5),(-.85,-.4,1.15)]})
    mp=phone(*held(c,'L',(.72,-1.0,1.5),(.12,-.32,.35),1.15),(-.05,.06,-.08),.32); ad_card(mp,.3,"Clive's Locks",'4 min away','#1a8f4a'); [box((1.7,.05,.2),(0,-.13,-.65-.4*i),emit('#ffffff',.55),mp,.04,wob=0) for i in range(3)]
    light('AREA',(-3.5,-7,6),900,'#ffe6c8',3,(0,0,2)); light('AREA',(4,3,6),750,'#45D9D1',2,(0,0,2.6)); light('AREA',(-4.5,3,5),260,'#ffb870',2,(0,0,2.6)); C=cam((.1,-9.6,2.3),(.1,0,1.72),38,(0,-.5,2.6),4)
    def p(t):
        u=t-ST['O']; dc=math.exp(-u*.5); c['root'].location.z=.12*abs(math.sin(u*5.2))*dc; d['root'].location.z=.10*abs(math.sin(u*5.2+.8))*dc; c['head'].rotation_euler=(0,.07*math.sin(u*4),.05); d['head'].rotation_euler=(0,-.06*math.sin(u*4),.35-.35*e(u,.9,1.2)); look(d,-.6*(1-e(u,.9,1.1)),0); blink(c,bl(u,1.2,3.4)); blink(d,bl(u,.95,2.7)); talk(c,0); talk(d,0)
    return p
HF.SH=SH; HF.END=END; HF.FN=dict(A=A,B=B_,C=C_,D=D_,E=E_,F=F,G=G,H=H_,I=I_,J=J_,K=K_,Lx=Lx,M=M_,N=N_,O=O_)
if __name__=='__main__':
    m=sys.argv[1]; W=int(sys.argv[2]); spp=int(sys.argv[3]); out=os.path.abspath(sys.argv[4]); os.makedirs(out,exist_ok=True); NF=int(round(END*FPS))
    if m=='stills': HF.run([(int(round(float(x)*FPS)),round(float(x)*FPS)/FPS) for x in sys.argv[5].split(',')],W,spp,out+'/%04d.jpg')
    else:
        a,b=[int(x) for x in m.split('/')]; q=[(i,i/FPS) for i in range(NF)]; HF.run(q[NF*a//b:NF*(a+1)//b],W,spp,out+'/%04d.jpg')
