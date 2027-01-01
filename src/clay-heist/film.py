import sys,os,json,math,random,importlib.util
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(HERE,'..','clay-hassan'))
import film as HF, claylib as CL
from film import *
def _mod(n,d):
    s=importlib.util.spec_from_file_location(n,os.path.join(HERE,'..',d,'film.py')); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
HN=_mod('haunt','clay-haunted'); A3=_mod('amcall','clay-3amcall'); MD=_mod('matchd','clay-matchday')
T3,phone,held,walk,show,hide=HN.T3,HN.phone,HN.held,HN.walk,HN.show,HN.hide
bricks,wallclock,rain,lamppost,bokeh,teal=A3.bricks,A3.wallclock,A3.rain,A3.lamppost,A3.bokeh,A3.teal
headset,mug,table=MD.headset,MD.mug,MD.table
FB=HF.FB; HERE=os.path.dirname(os.path.abspath(__file__))
TL={o[0]:o[1:] for o in json.load(open(HERE+'/timing.json'))['lines']}; HF.TL=TL
def L(x): return TL[x][0]
def Z(x): return TL[x][1]
BL=[("A",None),("B","Best lasagne in town."),("C","The only way in?"),("D","Frankie, the brains."),("E","Big Tony, the getaway scooter."),("E2","And Kevin."),("F","Six o'clock."),("G","Rosa's phone rang."),
 ("H","Plan B."),("I","Caught."),("J","So Rosa binned the phone."),("K","Shaz checked."),("Lx","The greatest heist in history."),("M","Kevin still doesn't know why he's here."),("N","Can customers book you without ringing?")]
SH=[(n,0 if k is None else math.floor((L(k)-.12)*FPS)/FPS) for n,k in BL]; ST=dict(SH)
END=math.ceil((Z("and I'll DM you how to get started.")+1.0)*FPS)/FPS
def nxt(n): i=[a for a,_ in SH].index(n); return SH[i+1][1] if i+1<len(SH) else END
def frac(n,t): return max(0,min(1,(t-ST[n])/(nxt(n)-ST[n])))
GOLD='#f5b82e'; RED='#d8402f'; TEALC='#1aa6a0'
# ---------------------------------------------------------------- the crew and the family
def frankie(loc,rotz=0,mood='smug',**k):
    k.setdefault('fat',1.0); return person(loc,rotz=rotz,skin='#f1c9a5',top='#1f2330',legs='#2b2d38',hair='short',haircol='#b9b6b2',tache='#b9b6b2',hat='spy',mood=mood,**k)
def shaz(loc,rotz=0,mood='happy',**k):
    k.setdefault('fat',.95); P=person(loc,rotz=rotz,skin='#7a4a30',top='#7d4fb0',legs='#2a2f3a',hair='curly',haircol='#1d1512',glasses=True,mood=mood,**k); headset(P,'#e8b23a'); return P
def tony(loc,rotz=0,mood='happy',**k):
    k.setdefault('fat',1.38); P=person(loc,rotz=rotz,skin='#c98b5e',top='#c4322c',legs='#1f2a5a',hair='bald',haircol='#2c1a14',beard='#2c1a14',mood=mood,**k)
    f=k['fat']
    for z in (1.15,1.35): lathe([(.6*f,z),(.615*f,z+.06),(.6*f,z+.12)],clay('#f4efe4',.6,.5,.02),P['root'],sy=.82,wob=0)
    return P
def rosa(loc,rotz=0,mood='happy',**k):
    k.setdefault('fat',1.08); return person(loc,rotz=rotz,skin='#c98b5e',top='#f4efe4',apron='#2f8a4a',legs='#3a3532',hair='curly',haircol='#3a2418',mood=mood,**k)
def nonna(loc,rotz=0,mood='shock',**k):
    k.setdefault('fat',.95); k.setdefault('s',.86); return person(loc,rotz=rotz,skin='#e0b08a',top='#2b2b33',legs='#2b2b33',hair='short',bun=True,haircol='#ecebf0',glasses=True,scarf='#c4322c',mood=mood,**k)
def spoon(par,loc=(0,-.16,-.3),rot=(0,0,0),s=1):
    E=empty(loc,par,rot=rot,s=s); w=clay('#b0804a',.6,.6,.05); tube([(0,0,0),(0,0,.5),(0,0,1.05)],.045,w,E); ball(.16,(0,0,1.18),w,E,(1,.45,1.3)); return E
def pigeon(loc,rotz=0,s=1,par=None,mask=True):
    E=empty(loc,par,rot=(0,0,rotz),s=s); R={'root':E}; g=clay('#8f95a2',.55,.5,.05); d=clay('#5e6472',.55,.5,.05)
    ball(.36,(0,.05,.55),g,E,(.9,1.35,.85),wob=.02); B=empty((0,.55,.55),E); ball(.25,(0,0,0),d,B,(.9,1.6,.5),rot=(.35,0,0),wob=.02)
    R['wing']=[]
    for sx in (-1,1):
        w=empty((sx*.3,.1,.62),E); ball(.2,(0,0,0),d,w,(.35,1.1,.6),rot=(.1,0,sx*.15),wob=.02); R['wing'].append(w)
    ball(.2,(0,-.28,.82),clay('#5a8a7a',.35,.4,.05,1,.6,.3),E,(1,.9,1),wob=.01)
    H=empty((0,-.35,1.0),E); R['head']=H; ball(.19,(0,0,0),clay('#6c7280',.55,.5,.05),H,wob=.01)
    lathe([(0,0),(.055,.0),(.02,.18),(0,.2)],clay('#e8d6bf',.5,.3,.1),H,(0,-.16,-.02)).rotation_euler=(pi/2,0,0)
    if mask:
        k=clay('#15151a',.7,.6,0); ball(.2,(0,.0,.07),k,H,(1.06,1.04,.42),wob=0)
        lathe([(.17,.1),(.18,.16),(.14,.24),(.06,.29),(0,.3)],clay('#1f1f26',.9,1.2,0,3),H,wob=.01); ball(.05,(0,0,.32),clay('#1f1f26',.9,1.2,0,3),H,wob=.01)
        for sx in (-1,1): ball(.055,(sx*.1,-.17,.07),clay('#f3efe6',.4,.2,0),H,(1,.6,1),wob=0,seg=14); ball(.028,(sx*.1,-.205,.07),gloss('#0c0a0a',.1),H,wob=0,seg=10)
    else:
        for sx in (-1,1): ball(.05,(sx*.11,-.12,.05),clay('#e07b2a',.4,.2,0),H,(.6,1,1),wob=0,seg=12); ball(.025,(sx*.125,-.15,.05),gloss('#0c0a0a',.1),H,wob=0,seg=8)
    for sx in (-1,1):
        for j in range(3): tube([(sx*.12,0,.25),(sx*.12,-.05,.08),(sx*.12+(j-1)*.07,-.18,.02)],.022,clay('#e0607e',.5,.3,.05),E)
    return R
def peck(R,t,k=1,ph=0):
    # pigeon head bob: forward and back in steps
    c=(t*2.6+ph)%1; y=-.35-.12*k*(1 if c<.5 else 0); R['head'].location=(0,y,1.0-.03*k*(c<.5))
def scooter(loc,rotz=0,s=1,col='#c4322c'):
    E=empty(loc,rot=(0,0,rotz),s=s); R={'root':E}; m=clay(col,.35,.35,.03); k=gloss('#22242a',.35); ch=gloss('#c3c9d2',.2)
    box((1.3,2.7,.28),(0,-.1,.48),m,E,.12); box((1.4,.4,.5),(0,-1.45,.6),m,E,.14)
    R['wheels']=[]
    for x,y in ((-.62,-1.2),(.62,-1.2),(-.62,.95),(.62,.95)):
        w=empty((x,y,.3),E); lathe([(0,-.1),(.3,-.1),(.32,0),(.3,.1),(0,.1)],k,w,wob=0).rotation_euler=(0,pi/2,0); lathe([(0,-.11),(.14,-.11),(.14,.11),(0,.11)],ch,w,wob=0).rotation_euler=(0,pi/2,0); R['wheels'].append(w)
    tube([(0,-1.35,.7),(0,-1.5,1.4),(0,-1.55,2.05)],.07,k,E); tube([(-.55,-1.5,2.05),(0,-1.6,2.12),(.55,-1.5,2.05)],.06,k,E)
    for sx in (-1,1): ball(.09,(sx*.58,-1.5,2.05),clay('#1a1a1a',.7,.5,0),E,(1,.8,.8),wob=0)
    bk=empty((0,-1.95,1.45),E); box((.9,.6,.55),(0,0,0),clay('#e8e2d0',.7,.6,0),bk,.06)
    for i in range(4): box((.04,.62,.5),(-.33+.22*i,0,0),clay('#b8b2a6',.7,.6,0),bk,.02,wob=0)
    R['lamp']=ball(.13,(0,-1.78,.8),emit('#fff2c0',6),E,(1,.5,1),wob=0)
    tube([(0,.45,.6),(0,.45,.95)],.09,k,E); box((1.2,1.2,.32),(0,.45,1.1),clay('#2a2d36',.7,.8,0),E,.14); box((1.2,.3,1.1),(0,1.0,1.7),clay('#2a2d36',.7,.8,0),E,.14)
    fl=empty((0,1.25,1.8),E); tube([(0,0,0),(0,0,1.2),(0,0,2.4)],.02,k,fl); me=bpy.data.meshes.new('fl'); me.from_pydata([(0,0,2.4),(.7,0,2.2),(0,0,2.0)],[],[(0,1,2)]); me.materials.append(clay('#f5b82e',.7,.4,0)); o=bpy.data.objects.new('fl',me); bpy.context.collection.objects.link(o); o.parent=fl; R['flag']=o
    return R
def seat(P,R,hands=True):
    """sit a person on the scooter: parent to it, legs forward"""
    P['root'].parent=R['root']; P['root'].location=(0,.45,.2); P['root'].rotation_euler=(0,0,0)
    for k in ('legL','legR'): P[k].rotation_euler=(-1.25,0,0)
def wallphone(loc,par=None,rot=(0,0,0),s=1,col='#c4322c'):
    E=empty(loc,par,rot=rot,s=s); R={'root':E}; m=clay(col,.35,.35,.03)
    B=empty((0,0,0),E); R['body']=B; box((.75,.3,1.1),(0,0,0),m,B,.12); lathe([(0,0),(.2,0),(.2,.04),(0,.05)],clay('#f3ead6',.5,.4,0),B,(0,-.16,.12)).rotation_euler=(pi/2,0,0)
    for i in range(9): a=i*pi/6; ball(.03,(.13*math.cos(a),-.2,.12+.13*math.sin(a)),clay('#2a2a2a',.6,.4,0),B,wob=0,seg=8)
    Hs=empty((-.48,-.08,0),B); R['hand']=Hs; tube([(0,0,-.55),(-.05,0,0),(0,0,.55)],.1,m,Hs); [ball(.16,(0,0,z),m,Hs,(1,.9,.7)) for z in (-.55,.55)]
    cp=[];
    for i in range(40): a=i*.9; cp.append((-.5+.07*math.cos(a),-.1+.07*math.sin(a),-.6-i*.028))
    tube(cp,.018,m,B)
    R['rings']=[]
    for sx in (-1,1):
        for j in range(2):
            r=.75+.3*j; o=tube([(sx*r*math.cos(a),-.1,r*math.sin(a)) for a in (-.6,-.3,0,.3,.6)],.03,emit('#ffffff',2.2),E); R['rings'].append(o)
    return R
def ringing(R,t,on):
    B=R['body']; B.location=(.04*math.sin(t*90)*on,0,0); B.rotation_euler=(0,.06*math.sin(t*70)*on,0)
    for i,o in enumerate(R['rings']): o.scale=(1,1,1) if on and (int(t*8)+i//2)%2==0 else (.001,)*3
def signcard(par,loc,lines,rot=(0,0,0),w=1.6,h=1.0,col='#fbf3e0',ink='#20242a',sz=.2,s=1):
    E=empty(loc,par,rot=rot,s=s); box((w,.04,h),(0,0,0),clay(col,.7,.5,.03),E,.03,wob=.003)
    for i,(x,c,z) in enumerate(lines): T3(x,z or sz,(0,-.03,(len(lines)-1)/2*sz*1.3-i*sz*1.3),c or ink,E,em=.15)
    return E
def lasagne(par,loc,s=1,rot=(0,0,0),tray=True,w=1.2,d=.8):
    E=empty(loc,par,rot=rot,s=s)
    if tray: box((w+.16,d+.16,.32),(0,0,.16),gloss('#c9ccd2',.22),E,.05,wob=0)
    for i,c in enumerate(('#f2d28a','#c4402a','#f2d28a','#c4402a')): box((w,d,.07),(0,0,.1+.07*i),clay(c,.6,.6,.08),E,.03,wob=.004)
    box((w,d,.09),(0,0,.42),clay('#f5c65a',.45,.8,.1,2),E,.04,wob=.01)
    for i in range(14): ball(.05,((i*.37%1-.5)*w*.85,((i*.61)%1-.5)*d*.8,.47),clay('#a8542a',.5,.6,.05),E,(1.2,1,.3),wob=0,seg=10)
    return E
def slice_(par,loc,s=1,rot=(0,0,0)):
    E=empty(loc,par,rot=rot,s=s)
    for i,c in enumerate(('#f2d28a','#c4402a','#f2d28a','#c4402a','#f2d28a')): box((.55,.42,.06),(0,0,.04+.06*i),clay(c,.6,.6,.08),E,.02,wob=.004)
    box((.56,.43,.07),(0,0,.34),clay('#f5c65a',.45,.8,.1,2),E,.03,wob=.01); return E
def dish(par,loc,s=1):
    E=empty(loc,par,s=s); lathe([(0,0),(.5,0),(.62,.06),(.6,.08),(.45,.03),(0,.03)],clay('#fbf8f1',.3,.2,.03),E,wob=.005); slice_(E,(0,0,.03),.9); return E
def mitts(P):
    m=clay('#c4322c',.9,1.1,.03,2)
    for k in ('handL','handR'): ball(.24,(0,-.02,-.18),m,P[k],(1.05,.8,1.3),wob=.03)
def bin_(loc,par=None,s=1):
    E=empty(loc,par,s=s); m=gloss('#9aa2ad',.3); lathe([(0,0),(.55,0),(.6,1.3),(.62,1.35),(0,1.35)],m,E,wob=.004)
    Ld=empty((0,.62,1.38),E); lathe([(0,-.62),(.64,-.62),(.64,-.55),(.5,-.5),(0,-.48)],m,Ld,(0,-.62,0),wob=0); box((.3,.1,.1),(0,-.68,.15),clay('#2a2a2a',.6,.4,0),E,.03); return E,Ld
def screen_site(par,mode=0):
    """Rosa's website on a phone or tablet screen (par is the phone empty, screen faces -Y)."""
    G=empty((0,-.14,0),par); box((1.9,.01,3.8),(0,0,0),emit('#fbf6ee',.8),G,.1,wob=0)
    box((1.9,.012,.62),(0,-.005,1.55),emit('#c4322c',1.0),G,.05,wob=0); T3("ROSA'S",.34,(0,-.02,1.55),'#ffffff',G,em=1.4)
    pic=empty((0,-.02,.62),G); box((1.6,.01,1.0),(0,0,0),emit('#f2d28a',.7),pic,.08,wob=0)
    for i in range(3): box((1.5,.01,.1),(0,-.005,-.3+.22*i),emit('#d0552e',.8),pic,.03,wob=0)
    box((1.5,.012,.14),(0,-.008,.38),emit('#f5c65a',1.0),pic,.04,wob=0)
    T3('Lasagne every night',.15,(0,-.02,-.06),'#20242a',G,em=.1)
    R={'G':G}
    ch=empty((0,-.02,-.55),G); R['chips']=ch
    for i,(x,tx) in enumerate(((-.58,'Sat'),(0,'7pm'),(.58,'4 ppl'))): box((.5,.01,.3),(x,0,0),emit('#e9eef2',.9),ch,.1,wob=0); T3(tx,.13,(x,-.012,0),'#20242a',ch,em=.1)
    B=empty((0,-.02,-1.2),G); R['btn']=B; box((1.6,.012,.5),(0,0,0),emit(TEALC,1.0),B,.16,wob=0); T3('BOOK A TABLE',.2,(0,-.012,0),'#ffffff',B,em=1.5)
    D=empty((0,-.03,-1.2),G); R['done']=D; box((1.6,.012,.5),(0,0,0),emit('#1f9a52',1.0),D,.16,wob=0); T3('BOOKED',.22,(.15,-.012,0),'#ffffff',D,em=1.5); HN.tick(D,(-.5,-.012,.06),.38,'#ffffff')
    D.scale=(.001,)*3
    return R
def blueprint(par,loc,rot=(0,0,0),s=1,red=True):
    E=empty(loc,par,rot=rot,s=s); box((5.2,3.4,.04),(0,0,0),clay('#1f4f9a',.85,.5,0),E,.02,wob=.003); w=emit('#e6f0ff',1.1); R={'root':E}
    def ln(a,b): box((abs(b[0]-a[0])+.04,abs(b[1]-a[1])+.04,.01),((a[0]+b[0])/2,(a[1]+b[1])/2,.03),w,E,.005,wob=0)
    for a,b in (((-2.3,-1.5),(2.3,-1.5)),((-2.3,1.5),(2.3,1.5)),((-2.3,-1.5),(-2.3,1.5)),((2.3,-1.5),(2.3,1.5)),((.9,-1.5),(.9,.3)),((.9,.9),(.9,1.5)),((.9,.2),(2.3,.2))): ln(a,b)
    for x,y in ((-1.6,-.7),(-.3,-.7),(-1.6,.6),(-.3,.6)):
        bpy.ops.mesh.primitive_torus_add(major_radius=.32,minor_radius=.025); o=bpy.context.object; o.parent=E; o.location=(x,y,.03); o.data.materials.append(w)
    for i,(x,y,tx,sz) in enumerate(((1.6,-.7,'KITCHEN',.2),(1.6,.85,'DOOR',.2),(-.95,1.15,"ROSA'S",.3))):
        T3(tx,sz,(x,y,.04),'#e6f0ff',E,rot=(0,0,0),em=1.0)
    R['x']=None
    if red:
        r=emit('#ff3b30',2.0); X=empty((-.3,.6,.06),E); R['x']=X
        bpy.ops.mesh.primitive_torus_add(major_radius=.55,minor_radius=.05); o=bpy.context.object; o.parent=X; o.data.materials.append(r)
        for a in (.785,-.785): box((.95,.09,.03),(0,0,.02),r,X,.02,rot=(0,0,a),wob=0)
        T3('TABLE 4',.2,(0,-.75,.04),'#ff6a5e',X,rot=(0,0,0),em=1.6)
    # dotted path from the door to the table
    for i in range(7): ball(.05,(1.5-.28*i,.85-.04*i,.04),emit('#ffd34a',2),E,wob=0,seg=8)
    return R
# ---------------------------------------------------------------- sets
def hideout(S,lamp=1.0,garage=False):
    S(world='#07080c',ws=.15)
    bricks(18,10,(0,3.4,0),['#3a2f33','#332a2e','#40343a','#2e272b'])
    box((30,30,.2),(0,-6,-.1),clay('#2a2b30',.45,.7,0,.8),None,.01,wob=0)
    # cork board with the plan, photos and red string
    cb=empty((-3.3,3.05,4.6)); box((3.6,.1,2.4),(0,0,0),clay('#b0804a',.9,1.2,0,3),cb,.06)
    for x,z,c,tx in ((-1.1,.5,'#f3ead6',"ROSA'S"),(.9,.55,'#f3ead6','LASAGNE'),(-1.0,-.55,'#fff2a8','6PM'),(.95,-.5,'#f3ead6','TABLE 4')):
        cd=empty((x,-.07,z),cb,rot=(0,(x*7%1-.5)*.2,0)); box((1.2,.03,.8),(0,0,0),clay(c,.8,.5,.03),cd,.03,wob=.004); T3(tx,.2,(0,-.03,0),'#20242a',cd,em=.15); ball(.06,(0,-.05,.32),clay(RED,.4,.3,.05),cd,wob=0)
    rd=clay('#d81f1f',.5,.3,.05)
    for a,b in (((-1.1,.82),(.95,-.18)),((.9,.87),(-1.0,-.23))): tube([(a[0],-.12,a[1]),((a[0]+b[0])/2,-.14,(a[1]+b[1])/2-.15),(b[0],-.12,b[1])],.02,rd,cb)
    # hanging lamp over the table
    lp=empty((0,-.6,6.3)); tube([(0,0,3),(0,0,1.5),(0,0,0)],.02,gloss('#222222'),lp); lathe([(.08,.0),(.25,-.05),(.75,-.65),(.78,-.67)],clay('#2f5a3a',.4,.4,.02),lp,thick=.02); ball(.2,(0,0,-.4),emit('#ffe2b0',16*lamp),lp,wob=0)
    sl=light('SPOT',(0,-.6,5.9),2400*lamp,'#ffe2b0',.3,(0,-.6,0),spot=70,blend=.6)
    tb=empty((0,-.6,0)); box((5.6,3.6,.2),(0,0,1.7),clay('#5a3a2a',.5,.6,0),tb,.06)
    for x in (-2.5,2.5):
        for y in (-1.5,1.5): box((.2,.2,1.6),(x,y,.8),clay('#4a2f22',.5,.6,0),tb,.04)
    bp=blueprint(tb,(0,0,1.81),(0,0,0),1.0)
    light('AREA',(-5,-7,5),260,'#6f8cff',4,(0,0,2.5)); light('AREA',(5,-4,4),160,'#ffb870',3,(0,0,2.5)); light('AREA',(0,-9,6),520*lamp,'#ffe6c8',5,(0,-1,3))
    return bp,lp,tb
def kitchenR(S,night=False):
    S(world='#2a1d18',ws=.3)
    box((18,.3,10),(0,3.3,5),clay('#e9dcc4',.8,.6,0),None,.02,wob=0)
    for r in range(6):
        for c in range(18): box((.76,.1,.56),(-6.8+c*.8,3.12,1.8+r*.6),clay('#fbf4e4' if (r+c)%2 else '#2f8a4a',.3,.3,.03),None,.05,wob=.01)
    box((30,20,.2),(0,-4,-.1),clay('#8a5a3a',.45,.6,0),None,.01,wob=0)
    for i in range(-8,9):
        for j in range(-6,4): box((.95,.95,.03),(i+.5*(j%2),j+.4,.01),clay('#2a2d33' if (i+j)%2 else '#f2ece0',.4,.4,0),None,.02,wob=0)
    # stove with pots
    box((3.6,1.6,1.8),(2.8,2.3,.9),gloss('#c9ccd2',.25),None,.06); box((3.7,1.7,.1),(2.8,2.3,1.85),clay('#2a2a2a',.6,.4,0),None,.03)
    box((3.2,.1,.9),(2.8,1.48,.9),gloss('#20242a',.15),None,.04)
    for x,c in ((2.0,'#c4322c'),(3.6,'#c3c9d2')): lathe([(0,0),(.55,0),(.58,.9),(.62,.95),(0,.95)],gloss(c,.25),None,(x,2.3,1.9))
    st=[ball(.18,(0,0,-30),clay('#ffffff',.9,.4,.3),None,wob=.05,seg=14) for i in range(8)]
    # shelf with jars and a string of garlic
    box((5,.5,.12),(-3.8,3.0,5.2),clay('#8a5a3a',.6,.6,0),None,.03)
    for i in range(6): lathe([(0,0),(.18,0),(.2,.5),(.12,.55),(0,.55)],clay(['#c4322c','#f5b82e','#2f8a4a','#e8e2d0','#c4322c','#8a4a2a'][i],.3,.3,.05),None,(-5.8+.75*i,3.0,5.26))
    for i in range(5): ball(.16,(-1.2,3.0,6.2-.3*i),clay('#f3ead6',.7,.6,.1),None,(1,1,1.2),wob=.03)
    tube([(-1.2,3.0,6.6),(-1.2,3.0,6.2),(-1.2,3.0,5.0)],.02,clay('#c9a06a',.8,.6,0),None)
    # worktop
    box((7,1.6,1.7),(-2.6,-1.4,.85),clay('#2f8a4a',.5,.5,.02),None,.08); box((7.2,1.8,.14),(-2.6,-1.4,1.75),clay('#f3ead6',.35,.4,.05),None,.06)
    for x in (-5.6,-1.0): lamps_(x)
    light('AREA',(-4,-7,6),420,'#fff0d8',4,(0,0,2.6)); light('AREA',(5,-3,5),200,'#ffc58a',2,(0,0,2.6))
    def steam(t):
        for i,o in enumerate(st):
            cu=((t*.5+i/8)%1); x=(2.0 if i%2 else 3.6)+.15*math.sin(cu*6+i); o.location=(x,2.3,3.0+1.8*cu); o.scale=(max(.001,(.5+cu)*(1-cu)*1.6),)*3
    return steam
def lamps_(x,y=.5,z=6.4,e_=1):
    tube([(x,y,9),(x,y,8),(x,y,z+.35)],.02,gloss('#222222'),None); lathe([(.08,.42),(.2,.38),(.42,.02),(.45,0)],clay('#c4322c',.4,.4,.02),None,(x,y,z),thick=.02); ball(.15,(x,y,z+.02),emit('#ffd08a',16*e_),wob=0)
    light('SPOT',(x,y,z),320*e_,'#ffd08a',.35,(x,y,0),spot=110)
def facade(S,night=True,door_open=0,sign_full=True):
    S(world='#0b1230' if night else '#ffcf9a',ws=.35 if night else .7)
    F=empty((0,1.2,0)); bricks(16,9.5,(0,.55,0),['#8a4a40','#7d413f','#96544a','#83483e'],F)
    cr=clay('#efe6d4',.6,.5,0); R={}
    # windows with warm diners inside
    for x in (-3.6,3.6):
        W=empty((x,.15,2.6),F); box((3.0,.3,3.0),(0,0,0),cr,W,.06); box((2.6,.2,2.6),(0,.15,0),emit('#ffb96a',.5),W,.02,wob=0)
        box((.1,.35,2.6),(0,-.05,0),cr,W,.02); box((3.3,.6,.2),(0,-.25,-1.55),cr,W,.04)
        T3('Trattoria',.3,(0,-.18,.75),'#f5d27a',W,em=.8)
    for i,x in enumerate((-4.4,-2.9,2.9,4.4)):
        p=person((x,2.2,.05),rotz=pi*0+(.4 if x<0 else -.4),s=.75,mood='happy',**[dict(skin='#f1c9a5',top='#2f7fd0',hair='short',haircol='#e0b04a'),dict(skin='#7a4a30',top='#e2902c',hat='beanie',haircol='#1d1512'),dict(skin='#c98b5e',top='#d6456b',hair='short',long=True,haircol='#2c1a14'),dict(skin='#f1c9a5',top='#2f9c74',hair='bald',haircol='#9a9691',tache='#9a9691')][i])
        p['root'].parent=F
    box((10,.3,6),(0,2.8,3),clay('#7a3a2a',.6,.6,0),F,.02,wob=0)
    # door
    box((2.7,.45,4.75),(0,.2,2.38),cr,F,.06); box((2.2,.5,4.3),(0,.22,2.17),emit('#ffcf7a',1.2) if door_open else clay('#2a1d1a',.8,.5,0),F,.02,wob=0)
    hp=empty((-1.0,.02,.12),F); R['door']=hp; dm=clay('#2f6a4a',.4,.45,.02,1,.5,.25); box((2.0,.16,4.05),(1.0,0,2.02),dm,hp,.06,wob=.004)
    box((1.4,.06,1.4),(1.0,-.1,2.8),emit('#ffcf7a',.9),hp,.04,wob=0); ball(.08,(1.8,-.13,2.05),gloss('#d8a53a',.2),hp,wob=0)
    if sign_full:
        sg=empty((1.0,-.16,1.75),hp,rot=(0,.05,0),s=1.25); box((1.5,.04,.62),(0,0,0),clay('#fbf3e0',.7,.5,.03),sg,.03,wob=.003); T3('FULLY',.2,(0,-.03,.12),RED,sg,em=.3); T3('BOOKED',.2,(0,-.03,-.14),RED,sg,em=.3)
        tube([(-.5,-.02,.31),(0,-.02,.62),(.5,-.02,.31)],.012,clay('#2a2a2a',.6,.4,0),sg); R['sign']=sg
    # sign board and awning
    B=empty((0,-.2,5.3),F); box((8,.5,1.2),(0,0,0),clay('#1f3a2a',.5,.5,0),B,.08); T3("ROSA'S",.82,(0,-.3,0),'#fbe9c4',B,em=1.4 if night else .4,ext=.05)
    for x in (-3.4,3.4): ball(.14,(x,-.5,.75),emit('#ffd59a',10),B,wob=0)
    for i in range(14):
        x=-3.9+i*.6; m=clay('#c4322c' if i%2 else '#fbf3e0',.6,.5,.03); box((.58,1.2,.08),(x,-.75,4.45),m,F,.03,rot=(.45,0,0)); ball(.29,(x,-1.32,4.18),m,F,(1,.25,.7))
    pv=clay('#6f7280',.6,.7,0,.8)
    for i in range(-7,8): box((1.55,2.4,.3),(i*1.6,-1.0,-.1),pv,None,.06)
    box((40,8,.4),(0,-7,-.32),clay('#343845',.32,.8,0,.6,.6),None,.02,wob=0)
    if night: HF.nightsky()
    light('AREA',(-6,-8,7),420,'#6f8cff' if night else '#ffe6c8',6,(0,0,2.5)); light('AREA',(3,-5,4),260,'#ffb870',3,(0,0,2.5)); light('POINT',(0,-.6,5.0),160,'#ffd59a',.5)
    return R
def restaurant(S):
    S(world='#2a1d18',ws=.3)
    box((20,.3,10),(0,4.0,5),clay('#d9a27c',.8,.6,0),None,.02,wob=0); box((20,.25,2.2),(0,3.85,1.1),clay('#7a3a2a',.6,.5,0),None,.03,wob=.01)
    box((30,20,.2),(0,-4,-.1),clay('#8a5a3a',.45,.6,0),None,.01,wob=0)
    for i in range(3):
        fr=empty((-4+4*i,3.8,4.2)); box((1.8,.1,1.3),(0,0,0),clay('#b0804a',.5,.5,0),fr,.05); box((1.6,.05,1.1),(0,-.06,0),clay(['#4f8fd0','#e8b23a','#2f8a4a'][i],.6,.6,0),fr,.03)
    for x in (-3,0,3): lamps_(x,1.0,6.6,.8)
    # fairy lights
    for i in range(24): ball(.07,(-7+i*.6,3.7,6.3-.3*math.sin((i%6)/5*pi)),emit('#ffd59a',6),wob=0,seg=8)
    light('AREA',(-4,-7,6),360,'#fff0d8',4,(0,0,2.6)); light('AREA',(5,-3,5),220,'#ffc58a',2,(0,0,2.6))
def checktable(loc,r=1.6):
    E=empty(loc); cl=clay('#fbf3e0',.7,.6,.03); rc=clay('#c4322c',.7,.6,.03)
    box((r*2,r*1.4,.08),(0,0,1.42),cl,E,.03,wob=.004)
    for i in range(8):
        for j in range(5):
            if (i+j)%2: box((r*2/8,r*1.4/5,.012),(-r+r*2/8*(i+.5),-r*.7+r*1.4/5*(j+.5),1.47),rc,E,.005,wob=0)
    box((r*2,r*1.4,.9),(0,0,1.0),cl,E,.04,wob=.004)
    return E
# ---------------------------------------------------------------- shots
def A(S):
    bp,lp,tb=hideout(S); X=bp['x']
    F=frankie((0,1.75,0),0,'smug',arms={'R':[(-.9,-.3,1.5),(-.7,-.75,1.55)],'L':[(.85,-.5,1.9),(.55,-1.35,1.85)]})
    Z_=shaz((2.1,1.35,0),-.45,'happy',arms={'R':[(-.85,-.4,1.5),(-.6,-.9,1.7)],'L':[(.85,-.4,1.5),(.6,-.9,1.7)]})
    T_=tony((-2.2,1.35,0),.45,'happy',arms={'R':[(-1.0,-.4,1.5),(-.7,-.95,1.75)],'L':[(1.0,-.4,1.5),(.7,-.95,1.75)]})
    pg=pigeon((1.6,-1.6,1.81),.3,.85)
    C=cam((0,-8.6,6.6),(0,-.2,2.6),34,(0,-.3,2.2),3.2); a=L("One impossible job."); b=L("A table at Rosa's.")
    def p(t):
        x=frac('A',t); lp.rotation_euler=(.05*math.sin(t*1.6),.04*math.sin(t*1.2),0)
        s=pop(t,b-.05,.4) if t>b-.05 else .001; X.scale=(s,)*3; X.rotation_euler=(0,0,.3*(1-min(1,s)))
        tp=e(t,b-.25,b+.05)*(1-e(t,b+.7,b+1.0)); F['armL'].rotation_euler=(-.25*tp,0,0)
        F['head'].rotation_euler=(.25,0,.1*math.sin(t*1.5)); look(F,.2,-.5); blink(F,bl(t,.5,2.3)); talk(F,0)
        Z_['head'].rotation_euler=(.3,0,0); look(Z_,0,-.8); T_['head'].rotation_euler=(.3,0,.1*math.sin(t*2)); look(T_,0,-.8); blink(T_,bl(t,1.2)); blink(Z_,bl(t,2.0))
        peck(pg,t); pg['head'].rotation_euler=(0,0,.5*math.sin(t*3))
        cset(C,(0,-8.6+1.2*x,6.6-.6*x),(0,-.2,2.6),focus=(0,-.3,2.2))
    return p
def B_(S):
    R=facade(S,True); Q=[]
    for i,(x,y,r) in enumerate(((-2.4,-1.6,.6),(-3.3,-2.4,.9),(2.5,-1.7,-.6),(3.4,-2.5,-.9))):
        q=HF.folk(i,(x,y,.05),rotz=pi+r,mood='sad',s=.9); Q.append(q)
    C=cam((0,-12.4,3.0),(0,0,3.2),34,(0,-1,3),5); sb=L("Booked solid."); fv=L("Forever.")
    def p(t):
        x=frac('B',t); sg=R['sign']; g=e(t,sb-.05,sb+.15); sg.rotation_euler=(0,.35*math.sin((t-sb)*9)*math.exp(-3*max(0,t-sb))*(t>sb),0)
        for i,q in enumerate(Q): q['head'].rotation_euler=(-.1,0,.2*math.sin(t*1.3+i)); look(q,.3*math.sin(t+i),.3); blink(q,bl(t,ST['B']+.4+.3*i))
        dr=e(t,fv-.05,fv+.3)
        for i,q in enumerate(Q): q['head'].location.z=2.42-.1*dr; q['root'].scale=(1,1,1-.03*dr)
        cset(C,(0,-12.4+2.2*x,3.0),(0,0,3.2),focus=(0,-1,3))
    return p
def C_(S):
    steam=kitchenR(S); r=rosa((.5,.2,0),-.1,'happy',arms={'R':[(-.95,-.35,1.5),(-.75,-.9,1.8)],'L':[(.95,-.35,1.5),(.75,-.9,1.8)]}); mitts(r)
    lasagne(r['root'],(0,-1.25,2.0),.85)
    wp=wallphone((-1.0,3.0,4.0),None,(0,0,0),1.0); sc=signcard(None,(-2.8,3.0,4.1),[('BOOKINGS',None,None),('PHONE',RED,None),('ONLY',RED,None)],w=1.8,h=1.4,sz=.26)
    C=cam((-.6,-7.8,4.3),(-.5,1,3.3),36,(-.8,1,3.5),3.5); rr=L("Ring Rosa."); ds=L("During service.")
    def p(t):
        x=frac('C',t); steam(t); on=t>rr-.05; ringing(wp,t,on)
        r['root'].location.x=.5+.35*math.sin((t-ST['C'])*2.2); r['root'].rotation_euler[2]=-.1+.2*math.sin((t-ST['C'])*2.2); r['head'].rotation_euler=(0,0,.2+.3*e(t,ds,ds+.3)); look(r,-.6*e(t,ds,ds+.3),0); blink(r,bl(t,ST['C']+.6)); brows(r,.06*e(t,ds,ds+.3)); talk(r,0)
        cset(C,(-.6+.3*x,-7.8+.6*x,4.3),(-.5,1,3.3),focus=(-.8,1,3.5))
    return p
def D_(S):
    bp,lp,tb=hideout(S,.9)
    F=frankie((-2.2,-3.2,0),.15,'smug',arms={'R':[(-.9,-.3,1.5),(-.75,-.7,1.2)],'L':[(.9,-.3,1.7),(.85,-.9,2.6)]})
    ptr=empty((0,-.15,-.3),F['handL']); tube([(0,0,0),(0,-.6,.8),(0,-1.2,1.6)],.03,clay('#b0804a',.6,.6,0),ptr); ball(.05,(0,-1.2,1.62),clay(RED,.4,.3,0),ptr,wob=0)
    Z_=shaz((2.3,-3.2,0),-.15,'happy',arms={'R':[(-.9,-.35,1.5),(-.55,-.95,1.9)],'L':[(.9,-.35,1.5),(.55,-.95,1.9)]})
    tab=phone(None,(2.3,-4.25,2.0),(-.9,0,0),.2,'#9fd8ff',1.2)
    for i in range(3): box((.5,.02,.12),(-.2+.0*i,0,.3-.22*i),emit(['#45D9D1','#ffd34a','#ff6a5e'][i],2.0),tab,.02,wob=0)
    an=empty((0,0,0),Z_['head']); tube([(.3,.05,1.2),(.42,.05,1.6),(.5,.05,2.0)],.025,gloss('#c3c9d2',.2),an); ball(.08,(.5,.05,2.05),emit('#ff3b30',3),an,wob=0)
    sp1=light('SPOT',(-2.2,-8,8),2200,'#ffe2b0',.3,(-2.2,-3.2,2.8),spot=35,blend=.5); sp2=light('SPOT',(2.3,-8,8),2200,'#ffe2b0',.3,(2.3,-3.2,2.8),spot=35,blend=.5)
    C=cam((-2.2,-11.6,3.3),(-2.2,-3,3.2),40,(-2.2,-3.6,3.2),3.2); sz_=L("Shaz, the gadgets.")
    def p(t):
        m=e(t,sz_-.35,sz_+.05); x=frac('D',t)
        cset(C,(-2.2+4.5*m,-11.6+.6*x,3.3),(-2.2+4.5*m,-3,3.2),focus=(-2.2+4.5*m,-3.6,3.2))
        tw=e(t,ST['D']+.1,ST['D']+.4); F['armL'].rotation_euler=(-.3*tw+.08*math.sin(t*5),0,0); F['head'].rotation_euler=(0,-.08,.25*tw); look(F,.5,0); brows(F,.06*tw,.1); blink(F,bl(t,ST['D']+.8)); talk(F,0)
        tp=abs(math.sin(t*14)); Z_['armL'].rotation_euler=(.1*tp,0,0); Z_['armR'].rotation_euler=(.1*(1-tp),0,0); Z_['head'].rotation_euler=(.2-.25*m,0,0); look(Z_,0,-.6+.8*m); blink(Z_,bl(t,sz_+.4)); talk(Z_,0)
    return p
def garage(S):
    S(world='#07080c',ws=.15); bricks(18,10,(0,3.4,0),['#3a2f33','#332a2e','#40343a','#2e272b'])
    box((30,30,.2),(0,-6,-.1),clay('#2a2b30',.45,.7,0,.8),None,.01,wob=0)
    rd=empty((0,3.0,0));
    for i in range(12): box((7,.2,.36),(0,0,.2+i*.38),clay('#6f7280' if i%2 else '#5f6270',.5,.5,0,.8),rd,.04,wob=.004)
    box((7.6,.4,.5),(0,0,4.7),clay('#2a2b30',.5,.5,0),rd,.05)
    for x in (-3.9,3.9): box((.4,.4,4.9),(x,0,2.45),clay('#2a2b30',.5,.5,0),rd,.05)
    for y in (-2,-.5):
        for x in (-2.2,2.2): box((.2,.5,.05),(x,y,.02),emit('#f5c518',.4),None,.02,wob=0)
def E_(S):
    garage(S); sc=scooter((0,0,0),.0,1.0); T_=tony((0,0,0),0,'smug',arms={'R':[(-.9,-.6,1.5),(-.58,-1.05,2.05)],'L':[(.9,-.6,1.5),(.58,-1.05,2.05)]}); seat(T_,sc)
    hd=light('SPOT',(0,-1.9,.8),0,'#fff2c0',.2,(0,-8,.5),spot=55); hd.parent=sc['root']; hd.location=(0,-1.9,.8)
    hd.rotation_euler=(V((0,-8,.2))-V((0,-1.9,.8))).to_track_quat('-Z','Y').to_euler()
    sp=light('SPOT',(0,-4,8),2600,'#ffe2b0',.3,(0,0,2),spot=45,blend=.5); light('AREA',(-5,-6,4),200,'#6f8cff',3,(0,0,2.5)); light('AREA',(4,-3,3),120,'#ffb870',2,(0,0,2))
    C=cam((1.2,-10.4,2.2),(0,0,2.5),40,(0,-1.2,2.5),3.0); gs=L("Big Tony, the getaway scooter.")+.5
    def p(t):
        x=frac('E',t); u=t-ST['E']; dr=e(t,ST['E'],gs+.3); sc['root'].location=(0,2.2-2.2*dr,.0); sc['root'].rotation_euler=(0,.015*math.sin(t*40)*(dr<1),0)
        for w in sc['wheels']: w.rotation_euler=(-sc['root'].location.y*3.3,0,0)
        hd.data.energy=1400; sc['flag'].rotation_euler=(0,0,.3*math.sin(t*6))
        T_['head'].rotation_euler=(0,0,-.35*e(t,gs+.2,gs+.5)); look(T_,-.4*e(t,gs+.2,gs+.5),0); brows(T_,-.02,.1*e(t,gs+.2,gs+.5)); blink(T_,bl(t,gs+.7)); talk(T_,0)
        wk=gs+.45<t<gs+.7; T_['blink'][0].scale=(1,1,1) if wk else (.001,)*3; T_['pup'][0].scale=(.001,)*3 if wk else (1,1,1)
        cset(C,(1.2-.5*x,-10.4+1.2*x,2.2),(0,0,2.5),focus=(0,-1.2+sc['root'].location.y*.2,2.5))
    return p
def E2(S):
    bp,lp,tb=hideout(S,.9); pg=pigeon((0,-1.6,1.81),.15,1.25)
    F=frankie((-2.3,-1.8,0),-.9,'smug',s=.98); Z_=shaz((2.4,-1.5,0),.95,'happy'); T_=tony((.2,1.9,0),pi,'happy')
    C=cam((0,-7.4,3.2),(0,-1.6,2.9),50,(0,-1.7,2.6),2.0); nk=L("Nobody knows why.")
    def p(t):
        x=frac('E2',t); peck(pg,t,1.0)
        tilt=e(t,nk,nk+.15); pg['head'].rotation_euler=(0,.45*tilt*math.sin(1.57+.0)*(1 if int((t-nk)*2.2)%2==0 else -1) if t>nk else 0,0)
        for w in pg['wing']: w.rotation_euler=(0,(1 if w.location.x>0 else -1)*.5*max(0,math.sin((t-ST['E2'])*20))*(t-ST['E2']<.5),0)
        for q,k in ((F,-1),(Z_,1)):
            q['head'].rotation_euler=(.2,0,k*.45*e(t,nk-.1,nk+.2)); look(q,-k*.8*e(t,nk-.1,nk+.2),-.4); brows(q,.08*e(t,nk,nk+.2),.1); talk(q,0)
        T_['head'].rotation_euler=(.15,0,0); talk(T_,0); blink(F,bl(t,ST['E2']+.5)); blink(Z_,bl(t,nk+.6))
        cset(C,(0,-7.4+1.1*x,3.2),(0,-1.6,2.9),focus=(0,-1.7,2.6))
    return p
def F_(S):
    bp,lp,tb=hideout(S); wc,hh,mh=wallclock((3.9,3.0,6.0),None,1.3)
    hh.rotation_euler=(0,0,pi); mh.rotation_euler=(0,0,0)
    F=frankie((-2.0,-2.6,0),.35,'smug',arms={'R':[(-.9,-.3,1.5),(-.7,-.75,1.55)],'L':[(.9,-.3,1.6),(.55,-.5,3.0)]})
    Z_=shaz((0,-2.9,0),0,'happy',arms={'R':[(-.9,-.3,1.5),(-.7,-.75,1.55)],'L':[(.9,-.3,1.6),(.55,-.5,3.0)]})
    T_=tony((2.2,-2.6,0),-.35,'happy',arms={'R':[(-.9,-.3,1.5),(-.7,-.75,1.55)],'L':[(1.0,-.3,1.6),(.62,-.5,3.0)]})
    PH=[]
    for q in (F,Z_,T_):
        h=q['handL']; b=empty((0,0,0),h); box((.2,.34,.6),(0,-.18,-.25),gloss('#111318',.2),b,.05,wob=0); box((.02,.3,.52),(-.11,-.18,-.25),emit('#9fd8ff',2.5),b,.02,wob=0); PH.append(b)
    pg=pigeon((0,.4,1.81),pi,.9)
    light('AREA',(0,-9,5),700,'#ffe6c8',5,(0,-2.6,3)); light('AREA',(4,-6,6),300,'#45D9D1',2,(0,-2.6,3))
    C=cam((0,-11.2,3.3),(0,-1,3.3),38,(0,-2.7,3.3),3.2); tp=L("Three phones."); ra=L("Ring at once.")
    def p(t):
        x=frac('F',t); up=e(t,tp-.15,tp+.15)
        for i,q in enumerate((F,Z_,T_)):
            q['armL'].rotation_euler=(1.2*(1-up),0,0); q['head'].rotation_euler=(0,-.12*up,0); look(q,.5*up,0); brows(q,.05*up,.08); talk(q,0); blink(q,bl(t,ST['F']+.3+.2*i))
            q['root'].location.z=.06*abs(math.sin((t-ra)*12))*(t>ra)
        mh.rotation_euler=(0,0,-.02*math.sin(t*20)*(t<tp)); peck(pg,t); pg['head'].rotation_euler=(0,0,.6*math.sin(t*2.5))
        cset(C,(0,-11.2+1.0*x,3.3),(0,-1,3.35),focus=(0,-2.7,3.3))
    return p
def G_(S):
    steam=kitchenR(S); r=rosa((-.3,-.4,0),0,'shock',arms={'R':[(-1.0,-.35,1.5),(-1.15,-.9,1.75)],'L':[(1.0,-.35,1.5),(1.15,-.9,1.75)]}); mitts(r)
    l1=lasagne(r['root'],(-1.2,-1.35,1.78),.6); l2=lasagne(r['root'],(1.2,-1.35,1.78),.6)
    wp=wallphone((-3.2,3.0,4.2),None,(0,0,0),1.15); sc=signcard(None,(-5.2,3.0,4.0),[('BOOKINGS',None,None),('PHONE',RED,None),('ONLY',RED,None)],w=1.8,h=1.4,sz=.26)
    C=cam((-1.6,-9.2,3.6),(-1.6,1,3.55),36,(-.6,-.5,3.4),3.2); hh=L("Her hands?"); fl=L("Full of lasagne.")
    def p(t):
        x=frac('G',t); steam(t); ringing(wp,t,1)
        lk=e(t,ST['G']+.2,ST['G']+.5)*(1-e(t,hh-.1,hh+.15)); r['head'].rotation_euler=(.0+.3*e(t,hh-.1,hh+.15)*(1-e(t,fl,fl+.2)),0,.5*lk); look(r,-.8*lk,-.9*e(t,hh-.1,hh+.15)*(1-e(t,fl,fl+.2)))
        sh=e(t,fl,fl+.2); r['armL'].rotation_euler=(-.25*sh*abs(math.sin(t*6)),0,0); r['armR'].rotation_euler=(-.25*sh*abs(math.sin(t*6+1.5)),0,0); brows(r,.08,.12*sh); talk(r,.5*sh); blink(r,bl(t,hh+.5))
        r['root'].location.x=-.3+.05*math.sin(t*9)
        cset(C,(-1.6+.8*x,-9.2+1.2*x,3.6),(-1.6+.8*x,1,3.55),focus=(-.6,-.5,3.4))
    return p
def alley(S):
    S(world='#0b1230',ws=.3); bricks(24,9,(0,3.0,0),['#6a3a34','#5d3531','#733f38','#633833'])
    box((40,20,.2),(0,-4,-.1),clay('#2c2f38',.45,.7,0,.8),None,.01,wob=0)
    bd=empty((5.0,2.5,0)); box((2.6,.3,4.6),(0,0,2.3),clay('#efe6d4',.6,.5,0),bd,.06); box((2.1,.35,4.2),(0,-.05,2.1),clay('#4a6a8a',.5,.5,0),bd,.05)
    signcard(bd,(0,-.3,3.6),[('KITCHEN',None,None)],w=1.6,h=.5,sz=.24)
    ball(.18,(5.0,2.0,4.9),emit('#ffd59a',8),None,wob=0); light('POINT',(5.0,1.6,4.8),160,'#ffd59a',.3)
    for x,c in ((-4.5,'#2f6a4a'),(-2.8,'#3a4a6a')):
        lathe([(0,0),(.7,0),(.75,1.9),(.8,2.0),(0,2.0)],clay(c,.5,.5,0),None,(x,1.9,0)); lathe([(0,0),(.85,0),(.8,.15),(0,.25)],clay(c,.5,.5,0),None,(x,1.9,2.0))
    for i in range(6): ball(.35,(-1.2+.5*i,2.5,.2),clay('#2a1e18',.8,.8,0),None,(1.2,1,.6),wob=.05) if i in (0,1) else None
    lamppost((-6,1.5,0),6.6,.8); HF.nightsky()
    light('AREA',(-5,-8,6),420,'#6f8cff',5,(0,0,2.5)); light('AREA',(4,-5,4),160,'#ffb870',3,(0,0,2.5))
def H_(S):
    alley(S); sc=scooter((-1.0,-.6,0),pi/2,.95); T_=tony((0,0,0),0,'smug',arms={'R':[(-.9,-.6,1.5),(-.58,-1.05,2.05)],'L':[(.9,-.6,1.5),(.58,-1.05,2.05)]}); seat(T_,sc)
    pg=pigeon((-2,-2.2,0),pi/2,.8); light('AREA',(-3,4,7),500,'#9fbcff',4,(0,0,2)); light('AREA',(0,-9,5),900,'#ffe6c8',5,(0,-1,2.5))
    C=cam((-.5,-11.0,2.6),(-.5,0,2.4),38,(-.5,-1.4,2.6),4.0); ts=L("Top speed, four miles an hour.")
    def p(t):
        x=frac('H',t); u=t-ST['H']; sc['root'].location.x=-1.0+1.5*x; sc['root'].rotation_euler=(0,.01*math.sin(t*40),pi/2)
        for w in sc['wheels']: w.rotation_euler=(-sc['root'].location.x*3.3,0,0)
        sc['flag'].rotation_euler=(0,0,.15*math.sin(t*4)); T_['head'].rotation_euler=(0,0,-.5); look(T_,-.3,0); brows(T_,-.03,.18); blink(T_,bl(t,ST['H']+.7)); talk(T_,0)
        T_['root'].location.z=.2+.02*math.sin(t*30)
        # Kevin overtakes on foot
        pg['root'].location=(-1.2+3.6*x,-2.2,.04*abs(math.sin(t*10))); peck(pg,t*1.6)
        lk=e(t,ts+.5,ts+.8); T_['head'].rotation_euler=(.15*lk,0,-.9*lk); look(T_,.6*lk,-.6*lk)
        cset(C,(-.5+.6*x,-11.0+.8*x,2.6),(-.5+.6*x,0,2.4),focus=(-.5+.6*x,-1.4,2.6))
    return p
def I_(S):
    steam=kitchenR(S)
    # the back door in the back wall, open onto the night alley
    dx=-3.2; bd=empty((dx,3.0,0)); cr=clay('#efe6d4',.6,.5,0); box((2.9,.4,4.9),(0,0,2.45),cr,bd,.06); box((2.3,.45,4.4),(0,-.02,2.2),clay('#0f1838',.9,.5,0),bd,.02,wob=0)
    for i in range(12): ball(.03,(-1+.2*i,-.26,2.6+1.5*((i*.37)%1)),emit('#dfe8ff',3),bd,wob=0,seg=8)
    dr=empty((-1.15,-.25,0),bd,rot=(0,0,1.9)); box((2.2,.14,4.3),(1.1,0,2.15),clay('#4a6a8a',.5,.5,0),dr,.05)
    sc=scooter((dx,2.4,0),0,.92); T_=tony((0,0,0),0,'shock',arms={'R':[(-.95,-.3,2.3),(-1.0,-.35,3.0)],'L':[(.95,-.3,2.3),(1.0,-.35,3.0)]}); seat(T_,sc)
    n=nonna((-.9,.3,0),1.35,'smug',arms={'R':[(-.9,-.3,1.6),(-.8,-.6,2.6)],'L':[(.9,-.3,1.5),(.6,-.8,1.5)]}); sp=spoon(n['handR'],(0,-.1,-.25))
    light('SPOT',(dx,-3,7),1800,'#ffe2b0',.3,(dx,3,2.5),spot=40,blend=.5); light('AREA',(0,-8,5),420,'#ffe6c8',4,(-1.5,1,3))
    C=cam((-2.2,-9.0,3.6),(-2.2,1,3.2),38,(-1.8,1,3.2),4); ca=ST['I']; ws=L("With a wooden spoon.")
    def p(t):
        x=frac('I',t); steam(t); rv=e(t,ws+.25,Z("With a wooden spoon.")+.45)
        sc['root'].location.y=2.4-.8*e(t,ca-.3,ca+.05)+.9*rv
        T_['head'].rotation_euler=(-.05,0,-.35); look(T_,.7,0); brows(T_,.1); talk(T_,.7); blink(T_,False)
        sw=math.sin((t-ca)*7)*e(t,ca+.2,ca+.5); n['armR'].rotation_euler=(-.5+.5*sw,0,0); sp.rotation_euler=(.4*sw,0,0)
        n['head'].rotation_euler=(0,.05*math.sin(t*6),-.25); look(n,-.6,0); brows(n,-.04,.25); talk(n,.5*abs(math.sin(t*9))*e(t,ca+.4,ca+.6)); n['root'].location.z=.05*abs(math.sin(t*7))
        cset(C,(-2.2+.4*x,-9.0+.9*x,3.6),(-2.2,1,3.2),focus=(-1.8,1,3.2))
    return p
def J_(S):
    steam=kitchenR(S); r=rosa((-.5,-.3,0),0,'smug',arms={'R':[(-.95,-.4,1.6),(-1.5,-.7,2.3)],'L':[(.95,-.35,1.5),(.6,-.9,1.6)]})
    hs=empty((0,0,0)); m=clay('#c4322c',.35,.35,.03); WP=empty((0,0,0)); box((.75,.3,1.1),(0,0,0),m,WP,.12); tube([(-.48,-.08,-.55),(-.53,-.08,0),(-.48,-.08,.55)],.1,m,WP)
    bn,ld=bin_((-2.6,-2.9,0)); wp0=(-2.4,3.0,4.2)
    tab=phone(None,(0,0,0),(0,0,0),.42,'#fbf6ee',.8); site=screen_site(tab)
    C=cam((-.8,-10.2,3.5),(-.8,0,3.3),38,(-.6,-.8,3.3),3.2); bn_=ST['J']; nw=L("New website.")
    def p(t):
        x=frac('J',t); steam(t); u=t-bn_
        # Rosa pulls the phone off the wall and drops it in the bin
        g=e(t,bn_+.1,bn_+.55); dp=e(t,bn_+.55,bn_+.95); pos=mix(mix(wp0,(-2.3,-2.6,3.6),g),(-2.6,-2.9,.9),dp)
        WP.location=pos; WP.rotation_euler=(0,1.5*dp,.4*g); WP.scale=(1,1,1) if t<bn_+1.0 else (.001,)*3
        ld.rotation_euler=(-1.2*e(t,bn_+.35,bn_+.5)*(1-e(t,bn_+1.0,bn_+1.15)),0,0)
        r['armR'].rotation_euler=(0,0,-.3+.5*g-.6*dp*(1-e(t,nw-.4,nw))); r['head'].rotation_euler=(0,0,.5*(1-e(t,nw-.4,nw))); look(r,-.6*(1-e(t,nw-.4,nw)),-.3*dp)
        tu=e(t,nw-.35,nw+.05); tab.location=mix((.1,-1.2,1.0),(.45,-1.9,3.2),tu); tab.rotation_euler=(-.1*(1-tu),0,0); tab.scale=(.5,)*3 if tu>.02 else (.001,)*3
        r['armL'].rotation_euler=(-1.0*tu,0,0); brows(r,.05*tu,-.05); blink(r,bl(t,nw+.5)); talk(r,0)
        bb=L("Book button."); pu=1+.18*math.sin(min(1,max(0,(t-bb)/.3))*pi)*(t>bb); site['btn'].scale=(pu,pu,pu)
        cset(C,(-.8+.5*x,-10.2+1.4*x,3.5),(-.8+.6*x,0,3.3+.15*x),focus=(-.6,-.8+-.6*tu,3.3))
    return p
def K_(S):
    S(world='#07080c',ws=.15); bokeh(9,14,5,('#ffe2b0','#ff9d5c','#6f8cff'))
    box((40,.3,30),(0,16,8),emit('#0d1020',.3),None,.01,wob=0)
    ph=phone(None,(0,0,2.1),(-.05,0,0),.95,'#fbf6ee',.8); site=screen_site(ph)
    F=frankie((-2.2,5.5,-.8),.4,'smug'); T_=tony((2.4,5.8,-.9),-.45,'happy'); pg=pigeon((.75,3.0,4.0),-.2,.9)
    hand=empty((0,0,0)); sk=clay('#7a4a30',.5,.3,.18); ball(.26,(0,0,0),sk,hand,(1.15,.85,1.05)); [ball(.09,(-.13+.11*i,-.2,-.02-.03*i),sk,hand,(1,1,1.2),wob=0) for i in range(3)]; ball(.08,(-.24,-.12,.12),sk,hand,(1,1,1.4),wob=0); tube([(.1,-.05,.2),(.1,-.08,.55),(.1,-.12,.8)],.07,sk,hand); ball(.072,(.1,-.12,.8),sk,hand,wob=0); tube([(0,.1,-.25),(0,.3,-1.2),(.2,.6,-2.6)],.27,clay('#7d4fb0',.7,.4,.03),hand)
    light('AREA',(-3.5,-6,6),360,'#dfe6ff',3,(0,0,3)); light('AREA',(4,1,6),300,'#45D9D1',2,(0,0,3)); light('AREA',(0,3,7),300,'#ffb870',3,(0,5,3))
    C=cam((0,-7.0,2.95),(0,0,2.9),40,(0,-.3,2.5),3); tf=L("Table for four."); ot=L("One tap."); bk=L("Booked.")
    def p(t):
        x=frac('K',t); ch=site['chips']; cs=1+.15*math.sin(min(1,max(0,(t-tf)/.3))*pi)*(t>tf); ch.scale=(cs,cs,cs)
        tp=min(1,abs(t-(ot+.2))/.25); hand.location=(.05,-.7-.5*tp,.42-1.2*tp); hand.rotation_euler=(-.4,0,-.3)
        hand.scale=(1,1,1) if ot-.6<t<ot+.9 else (.001,)*3
        dn=t>ot+.2; site['btn'].scale=(.001,)*3 if dn else (1,1,1); s=pop(t,ot+.2,.35) if dn else .001; site['done'].scale=(s,s,s)
        for q,k in ((F,1),(T_,-1)): q['root'].location.z=-.85+.25*abs(math.sin((t-bk)*8))*(t>bk); q['head'].rotation_euler=(0,0,k*.1); look(q,k*.5,-.3); talk(q,.6*(t>bk)); blink(q,bl(t,ST['K']+.5))
        peck(pg,t); pg['root'].location.z=4.0+.3*abs(math.sin((t-bk)*9))*(t>bk)
        cset(C,(0,-7.0+.5*x,2.95),(0,0,2.9+.05*x),focus=(0,-.3,2.5))
    return p
def Lx_(S):
    R=facade(S,True,door_open=1,sign_full=False); hp=R['door']; hp.rotation_euler=(0,0,-1.4)
    r=rosa((.0,.9,.05),0,'happy',arms={'R':[(-.9,-.2,2.2),(-1.2,-.4,2.9)],'L':[(.9,-.2,2.2),(1.2,-.4,2.9)]})
    X0=[(-2.3,-3.9),(-3.7,-4.6),(-5.1,-4.2)]
    crew=[frankie((0,0,.05),-.75,'smug'),shaz((0,0,.05),-.75,'happy'),tony((0,0,.05),-.75,'smug')]
    pg=pigeon((-6.2,-4.9,.05),-.75,.8); light('AREA',(2,-10,5),700,'#ffe6c8',5,(-3,-4,2.5))
    C=cam((2.6,-12.6,2.4),(-1.8,-2.2,3.1),36,(-3.0,-4.0,3),5)
    def p(t):
        x=frac('Lx',t); u=t-ST['Lx']
        for i,q in enumerate(crew):
            q['root'].location.x=X0[i][0]+1.9*x; q['root'].location.y=X0[i][1]+1.4*x; walk(q,u*.55,i*1.3,.9,7); q['root'].location.z+=.05
            q['head'].rotation_euler=(0,0,.35); look(q,.4,0); blink(q,bl(t,ST['Lx']+.7+.4*i)); talk(q,0)
        pg['root'].location=(-6.2+2.0*x,-4.9+1.4*x,.05+.05*abs(math.sin(u*6))); peck(pg,u*.6)
        r['root'].location.z=.05+.08*abs(math.sin(u*4)); r['armL'].rotation_euler=(0,.2*math.sin(u*5),0); r['armR'].rotation_euler=(0,-.2*math.sin(u*5),0); talk(r,.5); r['head'].rotation_euler=(0,0,-.3); look(r,-.5,0)
        cset(C,(2.6-.5*x,-12.6+.8*x,2.4),(-1.8+.3*x,-2.2,3.1),focus=(-3.0+1.9*x,-4.0+1.4*x,3))
    return p
def M_(S):
    restaurant(S); tb=checktable((0,0,0));
    F=frankie((-1.9,.5,0),-.85,'happy',arms={'R':[(-.9,-.3,1.5),(-.7,-.75,1.6)],'L':[(.9,-.3,1.5),(.7,-.75,1.6)]})
    Z_=shaz((1.9,.5,0),.85,'happy',arms={'R':[(-.9,-.3,1.5),(-.7,-.75,1.6)],'L':[(.9,-.3,1.5),(.7,-.75,1.6)]})
    T_=tony((0,2.1,0),0,'happy',arms={'R':[(-1.0,-.3,1.5),(-.9,-.9,1.65)],'L':[(1.0,-.3,1.5),(.9,-.9,1.65)]})
    for x,y in ((-1.1,.3),(1.1,.3),(0,1.0)): dish(tb,(x,y,1.5),.9)
    cdl=empty((-.6,-.3,1.5)); lathe([(0,0),(.12,0),(.1,.5),(0,.5)],clay('#fbf3e0',.6,.4,.2),cdl); ball(.07,(0,0,.6),emit('#ffcf7a',14),cdl,(1,1,1.6),wob=0); light('POINT',(-.6,-.3,2.3),40,'#ffcf7a',.2)
    pg=pigeon((.55,-.55,1.5),.1,.85); nap=empty((0,0,0),pg['root']); box((.5,.04,.5),(0,-.47,.55),clay('#fbf3e0',.7,.5,.03),nap,.02,rot=(.2,0,pi/4))
    sl=slice_(None,(.0,-.95,1.5),.55)
    C=cam((0,-9.4,3.9),(0,.2,3.35),36,(.4,-.6,2.2),3.0); kv=L("Kevin still doesn't know why he's here.")
    def p(t):
        x=frac('M',t); u=t-kv
        for i,q in enumerate((F,Z_,T_)):
            ch=abs(math.sin(t*6+i*2)); q['head'].rotation_euler=(.1,0,[.3,-.3,0][i]); look(q,[.4,-.4,0][i],-.4); talk(q,.4*ch*(i!=2)); blink(q,bl(t,ST['M']+.4+.5*i)); brows(q,.03)
        T_['armR'].rotation_euler=(-.3*abs(math.sin(t*5)),0,0)
        peck(pg,t,.6); hl=int(u*1.6)%2; pg['head'].rotation_euler=(0,(.5 if hl else -.5)*e(t,kv+.2,kv+.4),(.6 if hl else -.6)*e(t,kv,kv+.2))
        cset(C,(0,-9.4+1.2*x,3.9),(0,.2,3.35),focus=(.4,-.6,2.2))
    return p
def N_(S):
    teal(S); r=rosa((-1.0,0,0),.12,'happy',arms={'L':[(.85,-.4,1.45),(.72,-1.0,1.6)]}); F=frankie((1.15,.35,0),-.15,'happy',s=.97,arms={'R':[(-1.0,-.05,1.5),(-.85,-.4,1.15)]})
    tab=phone(*held(r,'L',(.72,-1.0,1.6),(.12,-.32,.45),1.08),(-.05,.06,-.08),.34,'#fbf6ee',.8); site=screen_site(tab); site['btn'].scale=(.001,)*3; site['done'].scale=(1,1,1)
    pg=pigeon((0,0,0),0,.55); pg['root'].parent=F['root']; pg['root'].location=(.62,.05,2.28)
    light('AREA',(-3.5,-7,6),900,'#ffe6c8',3,(0,0,2)); light('AREA',(4,3,6),750,'#45D9D1',2,(0,0,2.6)); light('AREA',(-4.5,3,5),260,'#ffb870',2,(0,0,2.6)); C=cam((.1,-9.6,2.3),(.1,0,1.72),38,(0,-.5,2.6),4)
    def p(t):
        u=t-ST['N']; dc=math.exp(-u*.5); r['root'].location.z=.12*abs(math.sin(u*5.2))*dc; F['root'].location.z=.10*abs(math.sin(u*5.2+.8))*dc; r['head'].rotation_euler=(0,.07*math.sin(u*4),.05); F['head'].rotation_euler=(0,-.06*math.sin(u*4),.35-.35*e(u,.9,1.2)); look(F,-.6*(1-e(u,.9,1.1)),0); blink(r,bl(u,1.2,3.4)); blink(F,bl(u,.95,2.7)); talk(r,0); talk(F,0)
        peck(pg,t); pg['head'].rotation_euler=(0,0,.5*math.sin(t*2))
    return p
HF.SH=SH; HF.END=END; HF.FN=dict(A=A,B=B_,C=C_,D=D_,E=E_,E2=E2,F=F_,G=G_,H=H_,I=I_,J=J_,K=K_,Lx=Lx_,M=M_,N=N_)
if __name__=='__main__':
    m=sys.argv[1]; W=int(sys.argv[2]); spp=int(sys.argv[3]); out=os.path.abspath(sys.argv[4]); os.makedirs(out,exist_ok=True); NF=int(round(END*FPS))
    if m=='stills': HF.run([(int(round(float(x)*FPS)),round(float(x)*FPS)/FPS) for x in sys.argv[5].split(',')],W,spp,out+'/%04d.jpg')
    else:
        a,b=[int(x) for x in m.split('/')]; q=[(i,i/FPS) for i in range(NF)]; HF.run(q[NF*a//b:NF*(a+1)//b],W,spp,out+'/%04d.jpg')
