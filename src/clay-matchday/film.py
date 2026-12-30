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
BL=[("A",None),("B","Full house."),("C","Here's Gary."),("D","Phone out."),("E","Sandra's through on goal."),("F","Dev."),("G","He will not do it at home."),("H","Bev's seen enough."),
 ("I","A review card on the counter."),("J","Gary taps."),("K","Again, from the teapot."),("Lx","Sandra scores on her mate's phone."),("M","And Dev."),("N","Bev lifts the cup."),("O","How many said they'd do it at home?")]
SH=[(n,0 if k is None else math.floor((L(k)-.12)*FPS)/FPS) for n,k in BL]; ST=dict(SH)
END=math.ceil((Z("and I'll DM you how to get started.")+1.0)*FPS)/FPS
def nxt(n): i=[a for a,_ in SH].index(n); return SH[i+1][1] if i+1<len(SH) else END
def frac(n,t): return (t-ST[n])/(nxt(n)-ST[n])
GOLD='#f5b82e'
# ---------------------------------------------------------------- people
def headset(P,col='#1c1c22'):
    H=P['head']; k=gloss(col,.3)
    tube([(-.7,0,.6),(-.62,.02,1.1),(0,.04,1.42),(.62,.02,1.1),(.7,0,.6)],.045,k,H)
    for sx in (-1,1): ball(.2,(sx*.72,0,.55),k,H,(.6,1,1.05),wob=0)
    tube([(-.78,-.1,.45),(-.66,-.45,.25),(-.3,-.72,.2)],.03,k,H); ball(.09,(-.26,-.74,.2),clay('#2a2a30',.7,.9,0),H,wob=0)
def bev(loc,rotz=0,mood='happy',**k):
    k.setdefault('fat',1.12); return person(loc,rotz=rotz,skin='#f1c9a5',top='#f6efe2',apron='#1aa6a0',legs='#3a3f4a',hair='curly',haircol='#cfcad3',glasses=True,mood=mood,**k)
def gary(loc,rotz=0,mood='happy',**k):
    k.setdefault('fat',1.25); P=person(loc,rotz=rotz,skin='#f1c9a5',top='#ff8a1c',legs='#2c3550',hair='bald',haircol='#b5562a',beard='#b5562a',mood=mood,**k)
    f=k['fat']; lathe([(.61*f,1.22),(.625*f,1.27),(.62*f,1.33)],gloss('#e8eef2',.25),P['root'],sy=.82,wob=0); lathe([(.6*f,1.52),(.615*f,1.57),(.6*f,1.63)],gloss('#e8eef2',.25),P['root'],sy=.82,wob=0)
    return P
def sandra(loc,rotz=0,mood='happy',**k):
    return person(loc,rotz=rotz,skin='#7a4a30',top='#7d4fb0',legs='#2a2f3a',hair='short',long=True,haircol='#1d1512',scarf='#ffb03a',mood=mood,**k)
def dev(loc,rotz=0,mood='smug',top='#2f5fb0',**k):
    k.setdefault('fat',.95); return person(loc,rotz=rotz,skin='#a8704a',top=top,legs='#3a3532',hat='beanie',haircol='#1d1512',tache='#1d1512',mood=mood,**k)
def clive(loc,rotz=0,mood='happy',**k):
    P=person(loc,rotz=rotz,skin='#c98b5e',top='#1f2a5a',legs='#1f2a5a',hair='short',haircol='#9a9691',tache='#9a9691',mood=mood,fat=1.05,**k); headset(P); return P
def rob(loc,rotz=0,mood='happy',**k):
    P=person(loc,rotz=rotz,skin='#f1c9a5',top='#7a2a3a',legs='#2a2f3a',hair='quiff',haircol='#e0b04a',mood=mood,fat=.95,**k); headset(P); return P
FK=[dict(skin='#f1c9a5',top='#d9493b',hair='short',long=True,haircol='#e0b04a'),dict(skin='#7a4a30',top='#3fae6a',hat='beanie',haircol='#1d1512'),
    dict(skin='#c98b5e',top='#f0c23c',hair='curly',haircol='#2c1a14'),dict(skin='#a8704a',top='#5a6fd0',hair='bald',haircol='#3a2a20',beard='#3a2a20'),
    dict(skin='#f1c9a5',top='#e86a8a',hair='quiff',haircol='#8a4a2a'),dict(skin='#7a4a30',top='#f4f1ea',hair='short',haircol='#1d1512',bun=True)]
def fan(i,loc,rotz=0,mood='happy',**k):
    q=dict(FK[i%6]); q.update(k); return person(loc,rotz=rotz,mood=mood,legs=['#3a3f4a','#2c3550','#5a4636'][i%3],**q)
UP={'R':[(-.85,-.1,2.3),(-1.0,-.15,2.95)],'L':[(.85,-.1,2.3),(1.0,-.15,2.95)]}
HEAD={'R':[(-.95,-.3,2.75),(-.5,-.2,3.55)],'L':[(.95,-.3,2.75),(.5,-.2,3.55)]}
def cheer(P,t,i=0,k=1,base=0):
    P['root'].location.z=base+.16*abs(math.sin(t*7+i))*k; P['armL'].rotation_euler=(0,.18*math.sin(t*12+i)*k,0); P['armR'].rotation_euler=(0,-.18*math.sin(t*12+i)*k,0)
# ---------------------------------------------------------------- props
def mug(par,loc,s=1,col='#1aa6a0',rot=(0,0,0)):
    E=empty(loc,par,rot=rot,s=s); m=clay(col,.35,.3,.05); lathe([(0,0),(.3,0),(.32,.05),(.32,.62),(.28,.64),(.26,.1),(0,.1)],m,E,wob=.01)
    bpy.ops.mesh.primitive_torus_add(major_radius=.17,minor_radius=.05); o=bpy.context.object; o.parent=E; o.location=(.33,0,.32); o.rotation_euler=(pi/2,0,0); o.data.materials.append(m)
    for p in o.data.polygons: p.use_smooth=True
    ball(.27,(0,0,.56),clay('#6b3b22',.3,.2,0),E,(1,1,.08),wob=0); return E
def bottle(par,loc,col,s=1):
    E=empty(loc,par,s=s); lathe([(0,0),(.16,0),(.17,.1),(.17,.5),(.1,.66),(.06,.72),(.07,.8),(0,.81)],clay(col,.3,.3,.05),E,wob=.01); return E
def plate(par,loc,s=1,full=True):
    E=empty(loc,par,s=s); lathe([(0,0),(.5,0),(.62,.06),(.6,.08),(.45,.03),(0,.03)],clay('#fbf8f1',.3,.2,.03),E,wob=.005)
    if full:
        ball(.22,(-.15,.05,.05),clay('#fbf8f1',.4,.2,.08),E,(1,1,.18)); ball(.09,(-.15,.05,.09),clay('#f5b82e',.3,.2,.1),E,(1,1,.6))
        for i in range(2): tube([(.1,-.2+.14*i,.08),(.25,-.18+.14*i,.09),(.4,-.2+.14*i,.08)],.06,clay('#8f4423',.45,.6,.05),E)
        for i in range(9): ball(.055,(.1+.1*math.cos(i*2.1)*(i%3)/2,.22+.08*math.sin(i*2.1)*(i%3)/2,.07),clay('#e0582a',.35,.3,.08),E,wob=0,seg=12)
        box((.32,.3,.05),(-.18,-.28,.06),clay('#d9a25a',.6,.6,.03),E,.04,rot=(0,0,.4))
    return E
def table(loc,cloth='#c4322c',r=1.05):
    E=empty(loc); lathe([(0,1.42),(r,1.42),(r+.04,1.36),(r+.02,1.1),(r-.02,1.08),(r-.05,1.38),(0,1.38)],clay(cloth,.7,.6,.03),E,wob=.01)
    tube([(0,0,0),(0,0,.7),(0,0,1.38)],.08,gloss('#2a2a2a',.3),E); lathe([(0,0),(.45,0),(.42,.05),(0,.06)],gloss('#2a2a2a',.3),E,wob=0); return E
def teapot(par,loc,s=1,col='#d9493b'):
    E=empty(loc,par,s=s); m=clay(col,.3,.25,.05); lathe([(0,0),(.35,0),(.5,.2),(.52,.45),(.42,.68),(.2,.76),(0,.77)],m,E,wob=.01)
    lathe([(0,.76),(.22,.76),(.18,.86),(0,.9)],m,E,wob=.01); ball(.06,(0,0,.93),m,E,wob=0)
    tube([(.45,0,.3),(.68,0,.45),(.82,0,.72)],.07,m,E,[1.3,1,.7])
    bpy.ops.mesh.primitive_torus_add(major_radius=.22,minor_radius=.05); o=bpy.context.object; o.parent=E; o.location=(-.52,0,.42); o.rotation_euler=(pi/2,0,0); o.data.materials.append(m)
    for p in o.data.polygons: p.use_smooth=True
    return E
def goal(par,loc,s=1):
    E=empty(loc,par,s=s); w=clay('#ffffff',.4,.3,.05)
    tube([(-.6,0,0),(-.6,0,.35),(-.6,0,.7)],.035,w,E); tube([(.6,0,0),(.6,0,.35),(.6,0,.7)],.035,w,E); tube([(-.6,0,.7),(0,0,.7),(.6,0,.7)],.035,w,E)
    for sx in (-.6,.6): tube([(sx,0,.7),(sx,.25,.55),(sx,.45,0)],.02,w,E)
    N=empty((0,.42,.35),E); bpy.ops.mesh.primitive_grid_add(x_subdivisions=13,y_subdivisions=8,size=1); o=bpy.context.object; o.parent=N; o.scale=(1.2,.7,1); o.rotation_euler=(pi/2,0,0)
    wf=o.modifiers.new('w','WIREFRAME'); wf.thickness=.012; o.data.materials.append(clay('#f2f2f2',.6,.2,.05))
    return E,N
def card2(par,loc,rot=(0,0,0),s=1):
    E=empty(loc,par,rot=rot,s=s); box((1.1,.45,.12),(0,.05,-.62),clay('#20242a',.4,.3,0),E,.05); c=HF.card(E,(0,0,0),(-.12,0,0),1.0); return E
def scoreboard(loc,par=None,s=1,label='REVIEWS',digits=('0','1','2','3')):
    E=empty(loc,par,s=s); box((3.4,.3,1.9),(0,0,0),clay('#16181f',.4,.4,0),E,.1); box((3.15,.05,1.65),(0,-.15,0),clay('#0b0c10',.5,.3,0),E,.05,wob=0)
    for i in range(14): ball(.035,(-1.55+i*.24,-.17,.86),emit('#ffd34a',4),E,wob=0,seg=8)
    T3(label,.36,(0,-.2,.45),'#ffd34a',E,em=2.2); D=[T3(d,1.05,(0,-.2,-.3),'#ffffff',E,em=2.5) for d in digits]
    return E,D
def setscore(D,k):
    for j,o in enumerate(D): show(o,j==k)
def sadsign(par,loc,rot=(0,0,.0)):
    E=empty(loc,par,rot=rot); box((1.5,.04,1.15),(0,0,0),clay('#fdf7e3',.8,.4,0),E,.02,wob=.01)
    for i,(x,sz) in enumerate((('PLEASE',.2),('REVIEW US',.22),(':(',.3))): T3(x,sz,(0,-.04,.32-.3*i),'#2f4fb0',E,em=.04)
    box((.16,.02,.16),(0,-.03,.56),clay('#e8c33c',.5,.3,0),E,.01); return E
def cafe(score=0,sign=True,card=False,daylight=True):
    box((16,.3,14),(0,4.2,7),clay('#bfe3d2',.8,.6,0),None,.02,wob=0); box((16,.2,1.6),(0,4.0,.8),clay('#e86a6a',.6,.5,0),None,.03,wob=.01)
    box((16,.25,.18),(0,3.95,1.65),clay('#fbf3e4',.5,.5,0),None,.03)
    box((16,16,.2),(0,-4,-.1),clay('#e9dcc4',.45,.6,0),None,.01,wob=0)
    for i in range(-7,8):
        for j in range(-7,4): box((.95,.95,.03),(i+.5*(j%2),j+.4,.01),clay('#2a2d33' if (i+j)%2 else '#f2ece0',.4,.4,0),None,.02,wob=0)
    # window with daylight and bunting
    W=empty((-4.2,4.0,4.2)); fr=clay('#fbf3e4',.6,.4,0); box((2.6,.1,2.8),(0,.02,0),emit('#cfeeff',1.4 if daylight else .3),W,.02,wob=0)
    for x in (-1.3,0,1.3): box((.14,.2,3.0),(x,-.04,0),fr,W,.04)
    for z in (-1.45,0,1.45): box((2.8,.2,.14),(0,-.04,z),fr,W,.04)
    for i in range(15):
        x=-6+i*.85; z=6.7-.35*math.sin(((i%5)/4)*pi); me=bpy.data.meshes.new('f'); me.from_pydata([(-.25,0,0),(.25,0,0),(0,0,-.5)],[],[(0,1,2)]); me.materials.append(clay(['#1aa6a0','#f5b82e','#e86a6a','#ffffff'][i%4],.7,.4,0)); o=bpy.data.objects.new('f',me); bpy.context.collection.objects.link(o); o.location=(x,3.95,z)
    tube([(-6.3,3.95,6.72),(0,3.95,6.5),(6.6,3.95,6.72)],.015,clay('#ffffff',.6,.4,0))
    SB,D=scoreboard((.0,3.95,5.15),s=.95); setscore(D,score)
    sg=sadsign(None,(-1.95,4.03,3.05),(0,0,.06)) if sign else None
    # counter
    box((4.4,1.2,1.4),(3.3,1.75,.7),clay('#e86a6a',.55,.5,.02),None,.08); box((4.6,1.4,.14),(3.3,1.72,1.46),clay('#fbf3e4',.35,.4,.05),None,.06)
    for i in range(8): box((.06,.05,1.1),(1.35+i*.55,1.13,.68),clay('#fbf3e4',.4,.4,.03),None,.02)
    cm=empty((4.6,2.0,1.53)); box((1.0,.8,1.1),(0,0,.55),gloss('#c9ccd2',.2),cm,.08); box((.9,.1,.25),(0,-.42,.95),clay('#20242a',.5,.4,0),cm,.04); tube([(-.2,-.42,.5),(-.2,-.5,.35)],.04,gloss('#2a2a2a',.3),cm); mug(cm,(-.2,-.3,.0),.5,'#fbf3e4')
    # cake stand
    cs=empty((2.0,2.0,1.53)); lathe([(0,0),(.25,0),(.08,.05),(.06,.45),(.6,.48),(.62,.52),(0,.53)],gloss('#e8eef2',.25),cs,wob=0)
    lathe([(0,.53),(.45,.53),(.47,.85),(0,.88)],clay('#8a4a2a',.6,.6,.05),cs,wob=.01); lathe([(0,.86),(.47,.86),(.42,.98),(0,1.0)],clay('#fbf3e4',.5,.4,.1),cs,wob=.02); ball(.09,(0,0,1.04),clay('#d9493b',.3,.3,.1),cs,wob=0)
    tp=teapot(None,(3.05,2.0,1.53),.7)
    cd=card2(None,(2.75,1.25,2.18),s=.62) if card else None
    gl,net=goal(None,(4.1,1.45,1.53),.9) if card else (None,None)
    # menu board
    mb=empty((3.4,4.0,3.7)); box((3.0,.1,1.5),(0,0,0),clay('#20242a',.6,.4,0),mb,.06); T3("BEV'S CAFE",.3,(0,-.08,.45),'#ffd34a',mb,em=.9)
    for i,(a,b) in enumerate((('Tea','Fry up'),('Coffee','Toastie'),('Cake','Beans'))): T3(a,.18,(-.7,-.08,.08-.27*i),'#ffffff',mb,em=.7); T3(b,.18,(.7,-.08,.08-.27*i),'#ffffff',mb,em=.7)
    for x in (-2.0,2.0): lathe([(.08,.42),(.2,.38),(.42,.02),(.45,0)],clay('#1aa6a0',.4,.4,.02),None,(x,0,7.2),thick=.02); ball(.15,(x,0,7.22),emit('#ffe0b0',14),wob=0); light('SPOT',(x,0,7.2),420,'#ffe6c0',.4,(x,0,0),spot=110)
    return dict(D=D,sign=sg,card=cd,goal=gl,net=net,teapot=tp,sb=SB,cs=cs)
def cafelights(e_=1):
    light('AREA',(-4,-7,7),650*e_,'#fff3e0',4,(0,1,2.5)); light('AREA',(5,-3,6),300*e_,'#ffd9a0',3,(1,1,2.5)); light('AREA',(-4.2,2.8,4.2),300*e_,'#cfeeff',2.6,(-1,0,2))
def crowd2(Q,t,k=1): HF.crowd(Q,t,k)
def handsonhead(P,on):
    if on: return
# ---------------------------------------------------------------- the phone screens
def screen_football(ph):
    G=empty((0,-.14,0),ph); box((1.9,.01,3.8),(0,0,0),emit('#0f1a14',.6),G,.1,wob=0); box((1.8,.01,1.7),(0,-.012,.55),emit('#2f9c4a',.8),G,.05,wob=0)
    box((.03,.01,1.6),(0,-.02,.55),emit('#e8ffe8',1.2),G,.005,wob=0); T3('LIVE',.2,(0,-.03,1.62),'#ff4a3a',G,em=1.6)
    for sx,c in ((-1,'#e23b3b'),(1,'#3d63d6')): ball(.24,(sx*.55,-.03,.55),emit(c,1.4),G,(1,.3,1),wob=0)
    T3('2 - 1',.42,(0,-.03,-.55),'#ffffff',G,em=1.6); T3("88'",.22,(0,-.03,-1.0),'#ffd34a',G,em=1.4); return G
def screen_review(ph,name="Bev's Cafe"):
    G=empty((0,-.14,0),ph); box((1.9,.01,3.8),(0,0,0),emit('#f7f9fb',.75),G,.1,wob=0); T3(name,.24,(0,-.03,1.35),'#20242a',G,em=.08)
    T3('Rate your visit',.15,(0,-.03,1.0),'#5a6068',G,em=.08)
    st=[]
    for i in range(5): star(.16,((i-2)*.36,-.03,.45),emit('#c9ccd2',.6),G,d=.1); st.append(star(.16,((i-2)*.36,-.04,.45),emit(GOLD,1.6),G,d=.12))
    B=empty((0,-.03,-.6),G); box((1.3,.02,.42),(0,0,0),emit('#1AA6A0',.9),B,.12,wob=0); T3('POST',.2,(0,-.03,0),'#ffffff',B,em=1.4)
    return G,st
def screen_dead(ph):
    G=empty((0,-.14,0),ph); box((1.9,.01,3.8),(0,0,0),emit('#050506',.2),G,.1,wob=0); B=empty((0,-.03,0),G)
    for x,z,w,h in ((0,.36,.7,.06),(0,-.36,.7,.06),(-.32,0,.06,.72),(.32,0,.06,.72),(0,.42,.24,.08)): box((w,.01,h),(x,0,z),emit('#ff3b30',2),B,.01,wob=0)
    box((.5,.01,.12),(0,0,-.26),emit('#ff3b30',2),B,.01,wob=0); return G,B
def screen_done(ph):
    G=empty((0,-.14,0),ph); box((1.9,.01,3.8),(0,0,0),emit('#f7f9fb',.75),G,.1,wob=0)
    for i in range(5): star(.16,((i-2)*.36,-.04,.75),emit(GOLD,1.6),G,d=.12)
    tk=HN.tick(G,(0,-.04,-.25),1.1,'#1aa6a0'); T3('Thank you!',.24,(0,-.03,-1.05),'#20242a',G,em=.08); return G
def phones(par,loc,rot=(0,0,0),s=1,kinds=()):
    p=phone(par,loc,rot,s,'#0b0c10',.2); R={'p':p}
    for k in kinds:
        if k=='foot': R[k]=screen_football(p)
        if k=='rev': R[k],R['st']=screen_review(p)
        if k=='dead': R[k],R['bat']=screen_dead(p)
        if k=='done': R[k]=screen_done(p)
    return R
def pick(R,k):
    for n in ('foot','rev','dead','done'):
        if n in R: show(R[n],n==k)
def starburst(n=14,col=GOLD,r=.13):
    m=emit(col,1.8); return [star(r,(0,0,-9),m) for i in range(n)]
def burst(SS,t,t0,org,spd=1.0,up=1.0,spread=1.3,life=1.1):
    for q,s in enumerate(SS):
        c=(t-t0)*spd
        if c<0 or c>life: s.scale=(.001,)*3; continue
        a=q*2.39996; s.scale=(max(.001,min(1.1,c*9)*(1-e(c,life*.6,life))),)*3
        s.location=(org[0]+spread*c*math.cos(a),org[1]-.5*c*abs(math.sin(a)),org[2]+up*(2.6*c-2.0*c*c)+.5*math.sin(a)*c); s.rotation_euler=(c*6+q,c*7,q)
def confetti(n=70,seed=3):
    rr=random.Random(seed); cols=['#1aa6a0','#ffffff','#45D9D1','#f5b82e']; return [(box((.12,.02,.22),(0,0,-9),clay(cols[i%4],.5,.3,.1),None,.01,wob=0),rr.uniform(-4.5,4.5),rr.uniform(-2.5,3),rr.random(),rr.uniform(.6,1.2)) for i in range(n)]
def tape(C,t,t0,top=9):
    for o,x,y,ph,sp in C:
        c=t-t0-ph*.6
        if c<0: o.location=(0,0,-9); continue
        o.location=(x+.3*math.sin(c*3+ph*9),y,top-sp*2.3*c); o.rotation_euler=(c*5*sp+ph*6,c*3,ph*9)
# ---------------------------------------------------------------- shots
def A(S):
    S(world='#1a2244',ws=.4)
    box((20,.3,12),(0,3.2,6),clay('#2a3358',.8,.6,0),None,.02,wob=0); box((20,16,.2),(0,-4,-.1),clay('#2a2438',.45,.6,0),None,.01,wob=0)
    for i in range(9): box((.12,.2,12),(-8+i*2,3.0,6),clay('#323c66',.8,.6,0),None,.02,wob=.01)
    SB,D=scoreboard((0,3.0,5.2),s=1.05); setscore(D,0); T3("BEV'S CAFE",.3,(0,-.2,-1.25),'#45D9D1',SB,em=1.6)
    # the desk
    dk=empty((0,-.9,0)); box((5.4,1.2,1.5),(0,0,.75),clay('#1aa6a0',.55,.5,.02),dk,.1); box((5.6,1.4,.14),(0,-.02,1.55),clay('#fbf3e4',.4,.4,.05),dk,.06)
    lv=empty((0,-.62,.85),dk); box((1.5,.05,.55),(0,0,0),clay('#16181f',.4,.4,0),lv,.06); rd=ball(.12,(-.45,-.05,0),emit('#ff3b30',6),lv,wob=0); T3('LIVE',.3,(.18,-.05,0),'#ffffff',lv,em=1.6)
    for x in (-1.0,1.0): mug(dk,(x*1.9,-.2,1.62),.45,'#fbf3e4')
    sh=[]
    for x in (-2.4,-1.2,1.3,2.5): sh.append(box((.5,.02,.7),(x,-.1,1.64),clay('#fbf8f1',.7,.3,0),dk,.01,rot=(-1.3,0,.1*x)))
    C1=clive((-1.15,0,.0),.12,'happy',arms={'R':[(-.85,-.4,1.6),(-.5,-.9,1.62)],'L':[(.85,-.35,2.3),(1.0,-.5,3.0)]}); C2=rob((1.2,.2,.0),-.15,'shock',arms={'R':[(-.85,-.4,1.6),(-.6,-.95,1.62)],'L':[(.85,-.4,1.6),(.6,-.95,1.62)]})
    sp=[box((.03,.03,.3),(0,0,-9),emit('#ffe6a0',4),None,.01,wob=0) for i in range(10)]
    light('AREA',(-3,-7,6),700,'#fff0d8',3,(0,0,2.8)); light('AREA',(4,-2,6),380,'#ffb870',2,(0,0,3)); light('AREA',(0,2,8),500,'#7f9fff',4,(0,0,3)); light('SPOT',(0,-3,9),1500,'#ffffff',.4,(0,2.6,5),spot=40)
    C=cam((0,-9.6,3.6),(0,0,3.55),36,(0,-.2,3.2),3.2)
    def p(t):
        for i,P in enumerate((C1,C2)):
            P['head'].rotation_euler=(-.05+.05*math.sin(t*9+i),0,[.25,-.3][i]+.08*math.sin(t*3+i)); look(P,[.4,-.4][i],.1); P['root'].location.z=.1*abs(math.sin(t*6+i*1.3)); blink(P,bl(t,.9+i*.6))
        talk(C1,.85*abs(math.sin(t*14))); C1['armL'].rotation_euler=(0,.25*math.sin(t*9),0); brows(C1,.08); brows(C2,.06)
        talk(C2,.4); rd.scale=(1,1,1) if round(t*3)%2 else (.5,.5,.5)
        for i,s in enumerate(sp):
            c=((t*.9+i/10)%1); s.location=(-3+6*((i*.618)%1),2.6,6.6+1.6*c); s.rotation_euler=(0,c*3+i,0)
        x=frac('A',t); cset(C,(0,-9.6+1.8*x,3.6),(0,0,3.55),focus=(0,-.2,3.2))
    return p
def folkfill(spots):
    Q=[]
    for i,(x,y,rz,sit) in enumerate(spots):
        P=fan(i,(x,y,-.12 if sit else 0),rotz=rz,s=.95); Q.append(P)
        if sit:
            for lg in ('legL','legR'): P[lg].rotation_euler=(1.5,0,0)
    return Q
def crowdsit(Q,t,k=1):
    for i,q in enumerate(Q):
        z=q['root'].location.z; HF.crowd([q],t+i,k); q['root'].location.z=z if z<0 else q['root'].location.z
def B_(S):
    S(world='#ffe9cf',ws=.5); R=cafe(0); cafelights()
    for loc,c in (((-2.3,-.9,0),'#c4322c'),((.2,.2,0),'#2f5fb0'),((-3.2,2.0,0),'#2f9c74')): T_=table(loc,c); plate(T_,(0,0,1.43),.7); mug(T_,(.45,-.35,1.43),.4)
    Q=folkfill([(-2.3,.05,.1,1),(.2,1.15,-.1,1),(1.15,-.1,-1.1,1),(-3.2,2.95,.0,1),(-.75,-.1,1.0,1),(2.1,.3,pi-.3,0)])
    Bv=bev((3.4,2.7,0),.1,'sad',arms={'R':[(-.8,-.3,1.5),(-.45,-.75,1.62)],'L':[(.8,-.3,1.5),(.45,-.75,1.62)]})
    C=cam((.4,-11.6,4.6),(.3,1.2,3.2),33,(0,.5,3),3.5)
    def p(t):
        crowdsit(Q,t,.6); Bv['head'].rotation_euler=(.12+jit(t,1),0,-.2+.1*math.sin(t*1.5)); look(Bv,-.6,-.2); brows(Bv,.03,.25); blink(Bv,bl(t,ST['B']+.6))
        nl=L("Nil reviews."); R['D'][0].scale=(1,1,1) if t<nl else ((1.3,)*3 if round(t*8)%2 else (1,1,1))
        x=frac('B',t); cset(C,(.4-.2*x,-11.6+1.4*x,4.6),(.3,1.2,3.2+.2*x),focus=(0,.5,3))
    return p
def C_(S):
    S(world='#ffe9cf',ws=.5); R=cafe(0); cafelights()
    T_=table((-.2,-.6,0),'#c4322c'); P_=plate(T_,(-.1,-.35,1.43),.85,True); mug(T_,(.6,-.2,1.43),.45); b1=bottle(T_,(-.75,-.1,1.43),'#d9332a',.6); bottle(T_,(.75,.35,1.43),'#5a2a1a',.6)
    G=gary((-.2,.55,-.25),0,'happy',arms={'R':[(-.9,-.4,1.65),(-.55,-.9,1.7)],'L':[(.9,-.3,1.65),(.75,-.75,1.75)]})
    Q=folkfill([(-3.2,1.4,-.4,0),(2.4,1.0,.4,0),(-2.2,2.8,.2,0)])
    pr=phones(G['handL'],(0,-.12,-.35),(0,0,0),.15,('rev',)); pick(pr,'rev'); pp=pr['p']
    C=cam((.2,-8.6,3.2),(-.2,.5,3.05),40,(-.2,.0,3.0),2.4); a=ST['C']; go=L("He's going for the review!")
    def p(t):
        crowd2(Q,t,.4); u=t-a; up=e(t,go-.1,go+.4)
        G['armL'].rotation_euler=(-1.0*up,.0,-.3*up); pp.scale=(.15*max(.001,up),)*3
        G['head'].rotation_euler=(.08-.1*up+jit(t,1),0,.15*(1-up)+.05*math.sin(u*2)); look(G,.3*(1-up)+.5*up,-.6*(1-up)+.3*up); brows(G,.03+.06*up,-.1*up); talk(G,.4*max(0,math.sin(u*7))*(t<go))
        G['root'].location.z=-.25+.05*abs(math.sin(u*5))*(t<go); blink(G,bl(t,a+.5))
        x=frac('C',t); cset(C,(.2,-8.6+2.0*x,3.2),(-.2,.5,3.1),focus=(-.2,.0,3.0))
    return p
def D_(S):
    S(world='#ffe9cf',ws=.5); R=cafe(0); cafelights()
    T_=table((-.2,-.6,0),'#c4322c'); plate(T_,(-.1,-.35,1.43),.85,True); g1=bottle(T_,(-.85,-.55,1.43),'#d9332a',.6); g2=bottle(T_,(.85,-.55,1.43),'#5a2a1a',.6)
    G=gary((-.2,.55,-.25),0,'happy',arms={'L':[(.85,-.45,1.9),(.7,-.85,2.05)],'R':[(-.85,-.45,1.8),(-.35,-.95,1.85)]})
    pr=phones(G['handL'],(.05,-.12,-.4),(.15,0,-.15),.2,('rev','foot')); pp=pr['p']
    ball_=ball(.09,(0,0,0),clay('#fbf8f1',.4,.3,.05),None,wob=0); pent=[ball(.035,(0,0,0),clay('#16181f',.5,.3,0),ball_,wob=0,seg=10) for i in range(5)]
    for i,o in enumerate(pent): a=i*1.25; o.location=(.08*math.cos(a),.08*math.sin(a)*.5,.05*math.sin(a*2))
    Q=folkfill([(-3.0,1.6,-.4,0),(2.6,1.2,.4,0)])
    C=cam((.7,-6.4,3.2),(-.1,.5,2.9),42,(-.1,-.3,2.9),2.2); a=ST['D']; oh=L("Oh no, he's checking the football.")
    def p(t):
        u=t-a; sw=t>=oh-.05; pick(pr,'foot' if sw else 'rev'); crowd2(Q,t,.3)
        G['head'].rotation_euler=(.22+jit(t,1),0,-.2); look(G,.6,-.7); brows(G,.08*sw,-.15*(not sw)); talk(G,.6*e(t,oh+.3,oh+.5)); blink(G,bl(t,a+.4))
        G['root'].location.z=-.25+.06*abs(math.sin(u*9))*e(t,oh+.3,oh+.5)
        k=e(t,oh+.2,oh+1.4); ball_.location=(-1.6+3.6*k,-1.35+.3*k,1.55+.45*math.sin(pi*k)); ball_.rotation_euler=(k*12,0,k*5); ball_.scale=(1,1,1) if 0<k<1 else (.001,)*3
        x=frac('D',t); cset(C,(.7-.1*x,-6.4+.7*x,3.2),(-.1,.5,2.9),focus=(-.1,-.3,2.9))
    return p
def E_(S):
    S(world='#ffe9cf',ws=.5); R=cafe(0); cafelights()
    for loc,c in (((-2.6,-.3,0),'#c4322c'),((2.2,.1,0),'#2f5fb0')): T_=table(loc,c); plate(T_,(0,0,1.43),.7); mug(T_,(.45,.35,1.43),.4)
    Sd=sandra((0,-.9,0),0,'happy',arms={'L':[(.85,-.45,1.95),(.72,-.8,2.1)],'R':[(-.85,-.3,1.55),(-.75,-.6,1.1)]})
    pr=phones(Sd['handL'],(.05,-.12,-.4),(.15,0,-.15),.2,('rev','dead')); pp=pr['p']
    SP=[(-2.6,.6,-.3),(-1.4,1.6,.2),(2.3,1.1,.4),(1.2,2.4,-.2),(-3.6,1.9,-.3)]
    Q=[fan(i,(x,y,0),rotz=r,s=.95) for i,(x,y,r) in enumerate(SP)]; Q2=[fan(i,(x,y,0),rotz=r,s=.95,mood='shock',arms=HEAD) for i,(x,y,r) in enumerate(SP)]
    C=cam((.2,-8.8,3.2),(.2,.6,3.15),37,(.9,-1.0,3.1),2.6); a=ST['E']; dd=L("And her battery dies!")+.55
    def p(t):
        u=t-a; dead=t>=dd; pick(pr,'dead' if dead else 'rev')
        k=min(4,int(max(0,u-.2)/.38)); [show(s,j<=k and not dead) for j,s in enumerate(pr['st'])]
        y=-.9+1.4*e(t,a,dd)-.0; Sd['root'].location=(.9,y,0); walk(Sd,t,0,1-e(t,dd-.2,dd),8); Sd['armL'].rotation_euler=(0,0,0)
        Sd['head'].rotation_euler=(.22*(not dead)+jit(t,1),0,-.2*(not dead)+.05*math.sin(u*3)); look(Sd,.6*(not dead),-.7*(not dead)); brows(Sd,.1*dead,-.2*dead)
        if dead: Sd['root'].location.z=0; talk(Sd,.6)
        for i,(q,q2) in enumerate(zip(Q,Q2)):
            hh=t>=dd+.08+.04*i; show(q['root'],not hh,.95); show(q2['root'],hh,.95)
            if not hh: HF.crowd([q],t+i,.4)
            else: q2['root'].location.z=.05*abs(math.sin(t*9+i)); q2['head'].rotation_euler=(.15,0,.1*math.sin(t*3+i))
        x=frac('E',t); cset(C,(.2,-8.8+.6*x,3.2),(.2,.6+.4*x,3.15),focus=(.9,y-.1,3.1))
    return p
def F_(S):
    S(world='#ffe9cf',ws=.5); R=cafe(0); cafelights()
    dr=empty((-1.2,3.9,0)); box((2.0,.25,3.9),(0,0,1.95),clay('#2f5fb0',.5,.4,0),dr,.06); box((1.4,.1,1.4),(0,-.12,2.6),emit('#dff1ff',1.2),dr,.03,wob=0); ball(.1,(.75,-.2,1.9),gloss('#e8c33c',.2),dr,wob=0)
    Dv=dev((-.6,.9,0),-.15,'smug',arms={'L':[(.88,-.35,1.95),(1.1,-.6,2.3)],'R':[(-.85,-.1,1.5),(-.75,-.3,1.0)]})
    th=empty((0,0,0),Dv['handL']); box((.12,.12,.3),(0,-.05,.0),clay('#a8704a',.5,.3,.18),th,.05)
    Bv=bev((2.6,2.6,0),-.3,'happy',arms={'R':[(-.8,-.3,1.5),(-.45,-.75,1.62)],'L':[(.8,-.3,1.5),(.45,-.75,1.62)]})
    C=cam((.4,-7.2,3.2),(-.2,1,3.2),40,(-.6,.6,3.1),2.4); a=ST['F']; hs=L("I'll do it at home, he says.")
    def p(t):
        u=t-a; Dv['head'].rotation_euler=(-.05+jit(t,1),.08,-.1+.25*e(t,hs-.2,hs+.1)); look(Dv,-.4,0); talk(Dv,flap(t,"I'll do it at home, he says.")*.7); brows(Dv,.04); blink(Dv,bl(t,a+.3,hs+.9))
        tu=e(t,hs-.3,hs); Dv['armL'].rotation_euler=(.5*(1-tu),0,0); Dv['root'].location.z=.04*abs(math.sin(u*5))
        Bv['head'].rotation_euler=(.05,0,.3); look(Bv,-.7,0); brows(Bv,.02,.2*e(t,hs+.4,hs+.8))
        x=frac('F',t); cset(C,(.4-.2*x,-7.2+1.4*x,3.2),(-.25,1,3.25),focus=(-.6,.6,3.1))
    return p
def G_(S):
    S(world='#101836',ws=.35)
    box((14,.3,9),(0,2.6,4.5),clay('#3a3550',.8,.6,0),None,.02,wob=0); box((14,16,.2),(0,-5,-.1),clay('#4a3a3a',.45,.6,0),None,.01,wob=0)
    for i in range(10): box((.4,.12,9),(-6+i*1.4,2.42,4.5),clay('#433d5c',.8,.6,0),None,.02,wob=.01)
    sf=clay('#c4322c',.8,.9,.03,1.5); box((4.6,1.6,1.0),(0,1.2,.6),sf,None,.25); box((4.6,.6,1.6),(0,1.95,1.6),sf,None,.25)
    for x in (-2.3,2.3): box((.6,1.7,1.5),(x,1.2,.85),sf,None,.25)
    for x in (-1.1,1.1): box((2.1,1.4,.35),(x,1.0,1.25),clay('#d9493b',.85,1,.03,1.5),None,.15)
    Dv=dev((-.4,.75,.95),.0,'happy',top='#6f8fd0',arms={'R':[(-.8,-.45,1.6),(-.5,-.85,1.9)],'L':[(.8,-.45,1.6),(.45,-.95,1.75)]})
    for leg in ('legL','legR'): Dv[leg].rotation_euler=(1.45,0,0)
    bw=empty((0,0,0),Dv['handL']); E_b=empty((0,-.25,-.45),bw,s=.6); lathe([(0,0),(.25,.02),(.42,.3),(.44,.34),(0,.33)],clay('#fbf8f1',.4,.3,.05),E_b,wob=.01); [ball(.07,(.25*math.cos(i*2.4)*(i%3)/2,.25*math.sin(i*2.4)*(i%3)/2,.32),clay('#e0a040',.7,.8,.05),E_b,wob=.02,seg=10) for i in range(9)]
    sp=empty((0,0,0),Dv['handR']); tube([(0,-.1,-.2),(.05,-.4,-.05),(.1,-.7,.1)],.03,gloss('#c9ccd2',.2),sp)
    ph=phones(None,(1.45,.5,1.52),(-pi/2+.6,0,.25),.22,('rev',)); pick(ph,'rev'); [hide(s) for s in ph['st']]
    T3('Leave a review?',.2,(0,-.04,1.75),'#20242a',ph['rev'],em=.08)
    tv=light('AREA',(0,-5,2.4),420,'#7fb0ff',3,(0,1,2.5)); light('AREA',(-4,-3,6),160,'#8f9fff',3,(0,1,2.5)); lp=light('AREA',(3.5,.5,4.5),180,'#ffd59a',2,(0,1,2))
    C=cam((.7,-6.6,3.3),(.45,1.0,2.35),40,(.6,.8,2.4),2.4); a=ST['G']
    def p(t):
        u=t-a; ch=max(0,math.sin(u*6)); Dv['armR'].rotation_euler=(-.35*ch,0,0); talk(Dv,.5*ch); Dv['head'].rotation_euler=(.02,0,-.05+.03*math.sin(u*3)); look(Dv,0,-.1); brows(Dv,.0); blink(Dv,bl(t,a+.7))
        bz=(u%1.0)<.25 and u<1.6; ph['p'].location=(1.45+(.02*math.sin(t*90) if bz else 0),.5,1.52); ph['p'].rotation_euler=(-pi/2+.6+(pi-.6)*e(t,a+1.7,a+1.95),0,.25)
        tv.data.energy=420*(1+.25*math.sin(t*11)*math.sin(t*3.7))
        x=frac('G',t); cset(C,(.7-.2*x,-6.6+.8*x,3.3),(.45,1.0,2.35),focus=(.6,.8,2.4))
    return p
def subboard(par,loc,s=1):
    E=empty(loc,par,s=s); box((2.0,.2,1.4),(0,0,0),clay('#16181f',.4,.4,0),E,.08); box((.12,.12,1.6),(0,.05,-1.45),clay('#2a2a2a',.4,.4,0),E,.04)
    HN.tri(E,(-.85,-.12,.48),.3,'#ff3b30',2.5).rotation_euler=(0,pi/2,0); T3('SIGN',.32,(.15,-.12,.3),'#ff3b30',E,em=2.2)
    HN.tri(E,(-.55,-.12,-.5),.3,'#3bff6a',2.5).rotation_euler=(0,-pi/2,0); T3('CARD',.32,(.15,-.12,-.3),'#3bff6a',E,em=2.2); return E
def H_(S):
    S(world='#ffe9cf',ws=.5); R=cafe(0,sign=True); cafelights()
    Bv=bev((-.45,1.9,0),.15,'smug')
    sb=subboard(None,(0,0,0),.9); sg=R['sign']
    C=cam((-.9,-6.8,3.7),(-1.0,2,3.75),38,(-.8,1.5,3.4),2.4); a=ST['H']; oc=L("On comes the new signing.")
    def p(t):
        u=t-a; rip=e(t,a+.25,a+.6); fall=e(t,a+.6,a+1.2)
        sg.location=(-1.95+.2*rip,4.03-1.2*rip,3.05-2.9*fall*fall); sg.rotation_euler=(1.2*fall,.4*rip,.06+2*fall); sg.scale=(1,1,1) if fall<1 else (.001,)*3
        up=pop(t,oc,.45) if t>oc else .001; sb.location=(-.45,1.55,5.25+.05*math.sin(t*9)); sb.scale=(.9*max(.001,up),)*3; sb.rotation_euler=(0,.04*math.sin(t*5),0)
        ar=e(t,oc-.2,oc+.1); Bv['armL'].rotation_euler=(-2.75*ar,0,.15*ar); Bv['armR'].rotation_euler=(-2.75*ar,0,-.15*ar)
        if t<oc-.2:
            g=e(t,a+.05,a+.3)*(1-e(t,a+.7,a+1.0)); Bv['armR'].rotation_euler=(-2.2*g,0,-.6*g); Bv['root'].rotation_euler=(0,0,.15+.5*g)
        else: Bv['root'].rotation_euler=(0,0,.05)
        Bv['head'].rotation_euler=(-.05+jit(t,1),0,.5*e(t,a,a+.2)*(1-e(t,a+.8,a+1.0))); look(Bv,-.6*(t<a+.9),.2); brows(Bv,.0,.3); blink(Bv,bl(t,a+1.1))
        x=frac('H',t); cset(C,(-.9-.2*x,-6.8+.8*x,3.7),(-1.0,2,3.8),focus=(-.8,1.5,3.4))
    return p
def I_(S):
    S(world='#ffe9cf',ws=.45); R=cafe(0,sign=False,card=True); cafelights(.8)
    cd=R['card']; sp=light('SPOT',(2.75,-.5,6),0,'#fff3d0',.3,(2.75,1.25,2.2),spot=30,blend=.3)
    rays=[box((.04,.03,.35),(0,0,-9),emit('#fff6c8',3),None,.02,wob=0) for i in range(12)]
    arm=empty((0,0,0)); tube([(4.3,-2.6,1.6),(3.6,-1.2,2.0),(3.0,-.2,2.25)],.14,clay('#7d4fb0',.7,.45,.05),arm,[1.2,1.1,1]); ball(.13,(2.95,-.12,2.27),clay('#7a4a30',.5,.3,.18),arm,(1,1.1,.8))
    pr=phones(arm,(2.88,-.0,2.3),(0,0,-.35),.13,('rev',)); pick(pr,'rev')
    C=cam((2.4,-2.4,2.75),(2.75,1.25,2.25),40,(2.75,1.2,2.25),2.2); a=ST['I']; tp=L("Just tap your phone.")+.45
    def p(t):
        u=t-a; ap=e(t,a,a+.5); sp.data.energy=1500*ap
        for i,r in enumerate(rays):
            an=i*pi/6+u*.4; rr=.72+.06*math.sin(t*6+i); r.location=(2.75+rr*math.cos(an),1.05,2.2+rr*1.15*math.sin(an)); r.rotation_euler=(0,-an+pi/2,0); r.scale=(1,1,ap)
        k=e(t,tp-.6,tp)*(1-.2*e(t,tp+.1,tp+.4)); arm.location=(1.6*(1-k),-1.2*(1-k)+.95*k,-.1*(1-k)+.0)
        [show(s,j<=int(max(0,(t-tp)/.08))) for j,s in enumerate(pr['st'])]
        x=frac('I',t); cset(C,(2.4+.1*x,-2.4+.5*x,2.75),(2.75,1.25,2.25),focus=(2.75,1.2,2.25))
    return p
TAPP=(1.82,.41); TAPR=pi-.85; FROM=(1.2,-.15)
def tapper(P,t,a,tp,back=.0):
    k=e(t,a,tp-.15); x=FROM[0]+(TAPP[0]-FROM[0])*k; y=FROM[1]+(TAPP[1]-FROM[1])*k; P['root'].location=(x,y,0); P['root'].rotation_euler=(0,0,TAPR)
    walk(P,t,0,(1 if 0<k<1 else 0),9); P['root'].location.z=0; P['armL'].rotation_euler=(.3*(1-e(t,tp-.35,tp)),0,0)
def J_(S):
    S(world='#ffe9cf',ws=.5); R=cafe(0,sign=False,card=True); cafelights()
    G=gary((0,0,0),0,'happy',arms={'L':[(.88,-.5,1.9),(.42,-1.0,2.2)],'R':[(-.85,-.1,1.5),(-.75,-.3,1.0)]})
    pr=phones(G['handL'],(0,-.15,-.4),(1.2,0,0),.14,('rev','done')); pick(pr,'rev')
    SS=starburst(16); bigs=star(.3,(0,0,-9),emit(GOLD,2.2))
    Q=folkfill([(-1.2,1.6,.3,0),(-2.4,1.0,-.2,0),(-.2,2.6,.1,0)])
    Bv=bev((3.5,2.6,0),-.4,'happy')
    C=cam((5.6,-4.9,3.5),(2.3,1.2,3.0),36,(2.2,.6,3),3); a=ST['J']; tp=L("Five stars.")-.1; bn=L("Back of the net!")
    def p(t):
        u=t-a; tapper(G,t,a,tp)
        done=t>=tp; pick(pr,'done' if done else 'rev'); burst(SS,t,tp,(2.75,1.2,2.3),1.0,1.2)
        k=e(t,bn-.45,bn+.05); bigs.location=(2.75+(4.1-2.75)*k,1.2+.3*k,2.4+1.0*math.sin(pi*k)); bigs.rotation_euler=(k*9,0,k*4); bigs.scale=(1,1,1) if 0<k<1 else (.001,)*3
        hit=math.exp(-max(0,t-bn-.05)*5)*(t>bn+.05); R['net'].location.y=.42+.3*hit*abs(math.cos((t-bn)*14))
        setscore(R['D'],1 if t>=bn else 0); g=t>=bn
        for i,q in enumerate(Q):
            if g: cheer(q,t,i)
            else: HF.crowd([q],t+i,.3)
        if g: G['armR'].rotation_euler=(-2.6*e(t,bn,bn+.2),0,-.3); talk(G,.8); brows(G,.1); G['root'].location.z=.12*abs(math.sin(t*7))
        G['head'].rotation_euler=(.15*(not g),0,-.2*(not g)); look(G,.3*(not g),-.4*(not g)); blink(G,bl(t,a+.3)); cheer(Bv,t,0,1 if g else 0); brows(Bv,.1*g); talk(Bv,.6*g)
        x=frac('J',t); cset(C,(5.6-.4*x,-4.9+.6*x,3.5),(2.3,1.2,3.0),focus=(2.2,.6,3))
    return p
def K_(S):
    S(world='#ffe9cf',ws=.5); R=cafe(1,sign=False,card=True); cafelights()
    tp_=R['teapot']; tp_.location=(2.0,2.05,1.53); tp_.scale=(.85,.85,.85); tp_.rotation_euler=(0,0,-.9); R['cs'].location.x=-9
    box((16,.3,14),(0,-6.5,7),clay('#bfe3d2',.8,.6,0),None,.02,wob=0); box((16,.2,1.6),(0,-6.3,.8),clay('#e86a6a',.6,.5,0),None,.03,wob=.01)
    for x in (.6,4.4): box((2.4,.1,2.6),(x,-6.32,4.0),emit('#cfeeff',1.3),None,.02,wob=0)
    dr=box((2.0,.12,3.9),(2.5,-6.3,1.95),clay('#2f5fb0',.5,.4,0),None,.06); T3('OPEN',.35,(.6,-6.25,5.6),'#1aa6a0',None,em=.6,rot=(pi/2,0,pi))
    PS=[]
    for mood in ('happy','shock'):
        G=gary((2.75,-.15,0),0,mood,arms={'L':[(.88,-.5,1.9),(.4,-1.0,2.25)],'R':[(-.85,-.4,2.3),(-.95,-.5,3.0)]}); G['root'].rotation_euler=(0,0,pi+.05)
        pr=phones(G['handL'],(0,-.15,-.4),(1.2,0,0),.14,('done',)); pick(pr,'done'); PS.append(G)
    SS=starburst(16)
    C=cam((1.85,3.85,2.9),(2.95,-.4,3.0),28,(2.75,-.1,3.2),2.4); a=ST['K']; sm=L("In slow motion.")
    def p(t):
        u=t-a; slow=t>=sm-.1; G2,G=PS; show(G['root'],slow); show(G2['root'],not slow)
        P=G if slow else G2
        burst(SS,((t-(sm-.1))*.25+(sm-.1-a) if slow else u),.0,(2.75,1.0,2.3),1.0,.5,1.9,3.0)
        P['head'].rotation_euler=(-.15,0,0); talk(P,.85 if slow else .4); brows(P,.12); look(P,0,.5); blink(P,False)
        P['root'].location.z=.05*abs(math.sin(u*2)) if slow else .12*abs(math.sin(u*8))
        P['armR'].rotation_euler=(0,.1*math.sin(t*(2 if slow else 10)),0)
        x=frac('K',t); cset(C,(1.85+.15*x,3.85-.15*x,2.9),(2.95,-.4,3.0),focus=(2.75,-.1,3.2))
    return p
def Lx_(S):
    S(world='#ffe9cf',ws=.5); R=cafe(1,sign=False,card=True); cafelights()
    Sd=sandra((0,0,0),0,'happy',arms={'L':[(.88,-.5,1.9),(.42,-1.0,2.2)]})
    pr=phones(Sd['handL'],(0,-.15,-.4),(1.2,0,0),.14,('rev','done')); pick(pr,'rev')
    Mt=fan(3,(.1,1.0,0),rotz=-.3,mood='happy')
    SS=starburst(14); Q=folkfill([(-2.4,1.2,-.3,0),(-1.1,2.2,.2,0)])
    C=cam((-.2,-8.6,3.4),(1.0,.6,3.0),36,(1.4,-.2,2.8),3); a=ST['Lx']; tp=a+.7; sl=tp+.45
    def p(t):
        u=t-a; done=t>=tp; pick(pr,'done' if done else 'rev'); burst(SS,t,tp,(2.75,1.2,2.3)); setscore(R['D'],2 if done else 1)
        if t<sl-.2: tapper(Sd,t,a-.3,tp)
        else:
            k=e(t,sl,sl+.8); Sd['root'].rotation_euler=(-.3*k*(1-e(t,sl+.8,sl+1.2)),0,TAPR+(2*pi-TAPR)*e(t,sl-.2,sl+.05)); Sd['root'].location=(TAPP[0]-1.1*k,TAPP[1]-2.0*k,-.5*e(t,sl,sl+.2))
            for leg in ('legL','legR'): Sd[leg].rotation_euler=(1.5*e(t,sl,sl+.2),0,0)
            Sd['armL'].rotation_euler=(0,0,-1.3*e(t,sl,sl+.2)); Sd['armR'].rotation_euler=(0,0,1.3*e(t,sl,sl+.2)); talk(Sd,.8); brows(Sd,.1)
        Sd['head'].rotation_euler=(.1*(t<tp),0,0); look(Sd,0,.2); blink(Sd,bl(t,a+.4))
        cheer(Mt,t,1,1 if done else .15); talk(Mt,.6*done)
        for i,q in enumerate(Q): cheer(q,t,i,1 if done else .15)
        x=frac('Lx',t); cset(C,(-.2+.3*x,-8.6+.4*x,3.4),(1.0,.4-.4*x,3.0),focus=(1.6-1.0*x,.2-1.4*x,2.8))
    return p
def stopwatch(par,loc,s=1):
    E=empty(loc,par,s=s); lathe([(0,0),(.9,0),(.95,.15),(0,.18)],clay('#fbf8f1',.4,.3,.05),E).rotation_euler=(pi/2,0,0)
    lathe([(.9,0),(1.0,0),(1.0,.25),(.9,.25)],clay('#1aa6a0',.5,.4,0),E,(0,.12,0)).rotation_euler=(pi/2,0,0); ball(.15,(0,0,1.12),clay('#1aa6a0',.5,.4,0),E); box((.12,.1,.2),(0,0,1.02),clay('#1aa6a0',.5,.4,0),E,.03)
    T3('2s',.62,(0,-.22,-.05),'#20242a',E,em=.06,ext=.05); hd=empty((0,-.2,0),E); box((.05,.03,.7),(0,0,.32),clay('#e23b3b',.5,.3,0),hd,.02); return E,hd
def M_(S):
    S(world='#ffe9cf',ws=.5); R=cafe(2,sign=False,card=True); cafelights()
    Dv=dev((0,0,0),0,'smug',arms={'L':[(.88,-.5,1.9),(.42,-1.0,2.2)]})
    pr=phones(Dv['handL'],(0,-.15,-.4),(1.2,0,0),.14,('rev','done')); pick(pr,'rev'); SS=starburst(12)
    sw,hd=stopwatch(None,(3.05,.55,4.55),.7); Q=folkfill([(-1.2,1.4,.3,0),(-2.4,.8,-.2,0),(-.2,2.5,.2,0)])
    Bv=bev((3.5,2.6,0),-.4,'shock')
    C=cam((5.2,-5.2,3.6),(2.1,1.0,3.3),36,(2.1,.5,3),3); a=ST['M']; sc=L("Scores in two seconds."); tp=sc+.45
    def p(t):
        done=t>=tp; pick(pr,'done' if done else 'rev'); burst(SS,t,tp,(2.75,1.2,2.3)); setscore(R['D'],3 if done else 2)
        if t<sc: Dv['root'].location=(FROM[0]-.6,FROM[1]-.4,0); Dv['root'].rotation_euler=(0,0,TAPR); walk(Dv,t,0,0); Dv['armL'].rotation_euler=(.3,0,0)
        else: tapper(Dv,t,sc-.05,tp)
        s=pop(t,sc,.35) if t>sc else .001; sw.scale=(.7*max(.001,s),)*3; hd.rotation_euler=(0,min(1,max(0,(t-sc)/.45))*pi*.7,0)
        if done: Dv['armR'].rotation_euler=(-1.3*e(t,tp+.2,tp+.4),0,-.2); brows(Dv,.06)
        Dv['head'].rotation_euler=(.05,0,-.3*(t<sc)); look(Dv,-.4*(t<sc),-.2); blink(Dv,bl(t,ST['M']+.5,tp+.6)); brows(Bv,.1); look(Bv,-.6,0); talk(Bv,.5*done)
        for i,q in enumerate(Q): cheer(q,t,i,1 if done else .15)
        x=frac('M',t); cset(C,(5.2-.4*x,-5.2+.6*x,3.6),(2.1,1.0,3.3),focus=(2.1,.5,3))
    return p
def N_(S):
    S(world='#ffe9cf',ws=.5); R=cafe(3,sign=False,card=True); cafelights()
    Bv=bev((-.75,-.5,0),.08,'happy',arms={'R':[(-.85,-.15,2.75),(-.45,-.25,4.05)],'L':[(.85,-.15,2.75),(.45,-.25,4.05)]}); mg=mug(Bv['root'],(0,-.25,3.95),1.2,'#1aa6a0',(0,0,pi/2))
    Q=[gary((-2.6,.6,0),.3,'happy',arms=UP),sandra((1.5,.5,0),-.3,'happy',arms=UP),dev((-1.7,1.6,0),.1,'happy',arms=UP),fan(0,(.4,1.5,0),-.1,'happy',arms=UP)]
    CF=confetti(80)
    C=cam((0,-10.6,3.2),(0,.6,3.55),34,(0,-.4,3.5),3.2); a=ST['N']; mg_=L("It's a mug.")
    def p(t):
        u=t-a; lift=e(t,a,a+.5); mg.location=(0,-.25,3.7+.3*lift+.08*math.sin(t*8)*lift); Bv['root'].location.z=.1*abs(math.sin(u*6))
        tape(CF,t,a); talk(Bv,.7*lift); brows(Bv,.08); look(Bv,0,.3); blink(Bv,bl(t,mg_+.3))
        for i,q in enumerate(Q): cheer(q,t,i)
        x=frac('N',t); cset(C,(0,-10.6+.8*x,3.2),(0,.6,3.55),focus=(0,-.4,3.5))
    return p
def O_(S):
    S(world='#0e2f36',ws=.5); box((40,40,.2),(0,0,-.1),clay('#0f4a4a',.6,.6,0),None,.01,wob=0); box((40,.3,30),(0,7,10),clay('#0c3a3d',.8,.6,0),None,.01,wob=0)
    Bv=bev((-.3,.6,0),.05,'happy',arms={'L':[(.85,-.35,2.0),(.8,-.6,2.6)]}); mug(Bv['root'],(.85,-.55,2.45),.9,'#1aa6a0')
    G=gary((-2.2,1.1,0),.25,'happy'); Sd=sandra((1.2,1.6,0),-.15,'happy'); Dv=dev((2.25,-.1,0),-.3,'happy',arms={'L':[(.85,-.35,1.6),(.55,-.85,1.9)]})
    cd=card2(None,(-1.35,-1.2,1.5),s=.75); box((1.0,1.0,1.1),(-1.35,-1.2,.55),clay('#e86a6a',.55,.5,.02),None,.08)
    light('AREA',(-3.5,-7,6),900,'#ffe6c8',3,(0,0,2)); light('AREA',(4,3,6),750,'#45D9D1',2,(0,0,2.6)); light('AREA',(-4.5,3,5),260,'#ffb870',2,(0,0,2.6)); C=cam((.1,-10.4,2.4),(.1,0,1.85),38,(0,-.2,2.6),4)
    def p(t):
        u=t-ST['O']; dc=math.exp(-u*.5)
        for i,P in enumerate((Bv,G,Sd,Dv)): P['root'].location.z=.12*abs(math.sin(u*5.2+i*.8))*dc; P['head'].rotation_euler=(0,.07*math.sin(u*4+i),0); blink(P,bl(u,1.0+i*.5,3.2+i*.3))
        talk(Bv,.4*max(0,math.sin(u*6)))
    return p
HF.SH=SH; HF.END=END; HF.FN=dict(A=A,B=B_,C=C_,D=D_,E=E_,F=F_,G=G_,H=H_,I=I_,J=J_,K=K_,Lx=Lx_,M=M_,N=N_,O=O_)
if __name__=='__main__':
    m=sys.argv[1]; W=int(sys.argv[2]); spp=int(sys.argv[3]); out=os.path.abspath(sys.argv[4]); os.makedirs(out,exist_ok=True); NF=int(round(END*FPS))
    if m=='stills': HF.run([(int(round(float(x)*FPS)),round(float(x)*FPS)/FPS) for x in sys.argv[5].split(',')],W,spp,out+'/%04d.jpg')
    else:
        a,b=[int(x) for x in m.split('/')]; q=[(i,i/FPS) for i in range(NF)]; HF.run(q[NF*a//b:NF*(a+1)//b],W,spp,out+'/%04d.jpg')
