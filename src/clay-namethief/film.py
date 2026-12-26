import sys,os,json,math,random
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(HERE,'..','clay-hassan'))
import film as HF, claylib as CL
from film import *
FB=HF.FB; HERE=os.path.dirname(os.path.abspath(__file__))
TL={o[0]:o[1:] for o in json.load(open(HERE+'/timing.json'))['lines']}; HF.TL=TL
def L(x): return TL[x][0]
def Z(x): return TL[x][1]
BL=[("A",None),("B","This is Leon."),("C","His mum fancies a trim."),("D","Top result?"),("E","Mum taps the first thing she sees."),("F","And then it got worse."),("G","Leon gets a selfie."),
 ("H","Lovely new shop, son."),("I","Ray pays to pop up"),("J","That night, Leon sorts it."),("K","Next morning, Mum searches again."),("Lx","She's straight in."),("M","And this time,"),("O","Searched your own name lately?")]
SH=[(n,0 if k is None else math.floor((L(k)-.12)*FPS)/FPS) for n,k in BL]; ST=dict(SH)
END=math.ceil((Z("and I'll DM you how to get started.")+1.0)*FPS)/FPS
def nxt(n): i=[a for a,_ in SH].index(n); return SH[i+1][1] if i+1<len(SH) else END
def frac(n,t): return (t-ST[n])/(nxt(n)-ST[n])
# ---------------------------------------------------------------- people
LSKIN='#9c6844'
def leon(loc,rotz=0,mood='happy',**k):
    P=person(loc,rotz=rotz,skin=LSKIN,top='#2f6fb0',apron='#1d1f26',hair='short',haircol='#141010',mood=mood,legs='#2b2d38',fat=.98,**k)
    hc=clay('#141010',.8,.9,.02); box((.88,.8,.55),(0,.1,1.42),hc,P['head'],.2,wob=.02)   # flat top
    for sx in (-1,1): box((.06,.02,.42),(sx*.5,-.36,1.02),clay('#2a201a',.8,.9,0),P['head'],.02,rot=(0,0,sx*.5),wob=0)
    return P
def mum(loc,rotz=0,mood='happy',cut='curls',**k):
    P=person(loc,rotz=rotz,skin=LSKIN,top='#e0607e',hair=None if cut=='ray' else 'short',haircol='#cfc9cf',glasses=True,scarf='#f2c14e',mood=mood,legs='#5a4a6a',fat=1.02,**k)
    hc=clay('#d8d2d8',.8,.9,.02); H=P['head']; n=34
    for i in range(n):
        a=i*2.4; z=.1+.9*i/n; r=.72*math.sqrt(max(0,1-(z*.8)**2)); x=r*math.cos(a); y=max(-.42,r*math.sin(a))+.08; zz=.62+z*.75
        if cut=='curls': ball(.2,(x,y,zz),hc,H,wob=.03,seg=20)
        elif cut=='ray':
            if x<.0: ball(.24,(x*1.1-.06,y,zz+.03),hc,H,wob=.035,seg=20)
        else: ball(.13,(x*.97,y,zz-.02),hc,H,wob=.02,seg=18)
    if cut=='ray':
        tube([(.1,.05,1.25),(.22,-.05,1.5),(.36,-.12,1.58)],.075,hc,H,[1,.8,.45])     # one sad tuft left on the shaved side
        sb=clay('#7a6f76',.9,.9,0)
        for j in range(40): a=-1.2+2.4*(j%8)/7; z=.75+.11*(j//8); ball(.022,(.66*math.cos(a)*math.cos((z-.6)*1.2)*.98,.66*math.sin(a)*.98+.03,z+.0),sb,H,wob=0,seg=8)
    return P
def ray(loc,rotz=0,mood='smug',shades=True,**k):
    P=person(loc,rotz=rotz,skin='#e8b48f',top='#f4efe4',hair='quiff',haircol='#1f1410',tache='#1f1410',hat='shades' if shades else None,mood=mood,legs='#1d1f26',fat=1.08,**k)
    g=clay('#f0b43c',.3,.3,.05,1,.6,.3); [ball(.06,(.42*math.cos(a),-.42*math.sin(a)*.82-.02,2.15-.12*math.sin(a)),g,P['root'],wob=0,seg=12) for a in [pi*(.15+.07*i) for i in range(11)]]
    return P
def sit(P,k=1):
    for g in ('legL','legR'): P[g].rotation_euler=(-1.15*k,0,0)
def cape(P,col='#1d1f26'):
    return lathe([(.18,2.36),(.42,2.26),(.78,1.8),(.98,1.2),(1.06,.72),(1.08,.55)],clay(col,.5,.4,.03),P['root'],sy=.88,thick=.03,wob=.02)
# ---------------------------------------------------------------- props
def T3(x,sz,loc,col,par,ext=.006,**k):
    o=text(x,sz,loc,emit(col,.25) if col!='#ffffff' else emit(col,1.0),par,font=FB,ext=ext,bev=0,**k); o.data.space_character=1.07; return o
def phone(par,loc,rot=(0,0,0),s=1,scr='#eef3f6',se=.55):
    p=empty(loc,par,rot=rot,s=s); box((2.2,.22,4.3),(0,0,0),gloss('#15171d',.2),p,.2,wob=0); box((1.98,.04,4.0),(0,-.11,0),emit(scr,se),p,.12,wob=0); return p
def held(P,k,hd,off,f=1.0):
    p0=((-1 if k=='R' else 1)*.42*f,0,1.98); return P['arm'+k],tuple(h+o-q for h,o,q in zip(hd,off,p0))
def minip(par,loc,rot=(0,0,0),s=.32,scr='#dff3ff'):
    p=empty(loc,par,rot=rot,s=s); box((1.0,.16,1.9),(0,0,0),gloss('#15171d',.2),p,.12,wob=0); box((.88,.03,1.76),(0,-.08,0),emit(scr,1.2),p,.08,wob=0); return p
def clippers(par,loc=(0,-.12,-.3),rot=(0,0,0),s=1):
    c=empty(loc,par,rot=rot,s=s); box((.17,.13,.52),(0,0,0),clay('#1d1f26',.4,.3,0),c,.06); box((.21,.14,.1),(0,0,.3),gloss('#c9ccd2',.15),c,.02); [box((.025,.15,.06),(-.08+.04*i,0,.37),gloss('#dfe3ea',.1),c,.005,wob=0) for i in range(5)]; return c
def bchair(loc,rotz=0,col='#c4322c',par=None):
    E=empty(loc,par,rot=(0,0,rotz)); ch=gloss('#c9ccd2',.18); c=clay(col,.35,.4,.03)
    lathe([(0,0),(.7,0),(.72,.07),(.3,.14),(0,.15)],ch,E,wob=0); tube([(0,0,.1),(0,0,.5),(0,0,.95)],.14,ch,E)
    box((1.3,1.15,.32),(0,0,1.08),c,E,.12); box((1.3,.3,1.55),(0,.72,1.95),c,E,.12)
    for sx in (-1,1): box((.2,.95,.14),(sx*.78,-.05,1.62),c,E,.06); tube([(sx*.78,-.4,1.2),(sx*.78,-.4,1.4),(sx*.78,-.45,1.55)],.04,ch,E)
    box((1.0,.32,.07),(0,-1.25,.38),ch,E,.03); tube([(0,-.4,.9),(0,-.9,.6),(0,-1.15,.4)],.04,ch,E)
    return E
def pole(loc,par=None,s=1):
    E=empty(loc,par,s=s); lathe([(0,0),(.22,0),(.22,1.6),(0,1.6)],clay('#f6f1e6',.3,.2,.05),E,wob=0)
    for z,q in ((-.02,0),(1.58,0)): lathe([(0,z),(.26,z),(.27,z+.08),(.24,z+.14),(0,z+.14)],gloss('#c9ccd2',.18),E,wob=0)
    ball(.2,(0,0,1.82),gloss('#c9ccd2',.18),E,wob=0)
    S_=empty((0,0,0),E)
    for k,col in enumerate(('#c4322c','#2f6fb0','#c4322c','#2f6fb0')):
        a0=k*pi/2; tube([(.225*math.cos(a0+j*.5),.225*math.sin(a0+j*.5),.08+j*.12) for j in range(13)],.05,clay(col,.4,.3,.02),S_,res=4)
    return E,S_
def mirror(loc,w=2.2,h=1.9,frame='#1d1f26',par=None):
    E=empty(loc,par); box((w,.06,h),(0,0,0),gloss('#b8ccd8',.03),E,.04,wob=0); [box((w+.2,.14,.12),(0,-.02,z),clay(frame,.4,.4,.02),E,.04) for z in (h/2,-h/2)]; [box((.12,.14,h+.2),(x,-.02,0),clay(frame,.4,.4,.02),E,.04) for x in (w/2,-w/2)]; return E
def bottles(x0,y,z,n=6,par=None):
    for i in range(n): c=['#1aa6a0','#e3a52f','#c4322c','#7d4fb0','#2f9c74','#f6f1e6'][i%6]; lathe([(0,0),(.13,0),(.14,.32),(.06,.42),(.06,.55),(0,.55)],gloss(c,.25),par,(x0+i*.36,y,z),wob=0)
def plane(loc):
    vs=[(0,-.5,0),(-.32,.3,0),(0,.18,-.05),(.32,.3,0),(0,.18,-.12)]; fs=[(0,1,2),(0,2,3),(0,2,4)]; me=bpy.data.meshes.new('pl'); me.from_pydata(vs,[],fs); me.materials.append(clay('#ffffff',.5,.2,.05))
    o=bpy.data.objects.new('pl',me); bpy.context.collection.objects.link(o); o.location=loc; s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.02; return o
def flashlight(loc,tgt): return light('AREA',loc,0,'#ffffff',1.2,tgt)
# ---------------------------------------------------------------- search screen
def card(ph,z,name,line,btn,bcol,spon=True):
    c=empty((0,-.16,z),ph); box((1.8,.1,1.0),(0,0,0),emit('#ffffff',.8),c,.08,wob=.003)
    if spon: T3('Sponsored',.115,(-.5,-.06,.33),'#5a6068',c)
    T3(name,.19,(0,-.06,.1),'#1a4fb8',c); T3(line,.13,(0,-.06,-.12),'#20242a',c)
    if btn: box((1.1,.07,.24),(0,-.05,-.33),clay(bcol,.5,.2,0),c,.08,wob=0); T3(btn,.12,(0,-.10,-.33),'#ffffff',c)
    else: [box((1.4-.3*j,.03,.06),(-.1-.15*j,-.06,-.3-.12*j),emit('#c9ced4',.6),c,.02,wob=0) for j in range(2)]
    return c
def bar(ph,q='',z=1.5):
    box((1.8,.08,.42),(0,-.13,z),emit('#ffffff',.85),ph,.16,wob=0); lathe([(.06,0),(.09,0),(.09,.02),(.06,.02)],clay('#5a6068',.5,.2,0),ph,(-.72,-.18,z+.03),wob=0).rotation_euler=(pi/2,0,0)
    return T3(q,.13,(.08,-.18,z),'#20242a',ph)
def typed(tx,full,t,a,b): k=int(max(0,min(1,(t-a)/max(.05,b-a)))*len(full)); tx.data.body=full[:k]+('|' if int(t*6)%2 or k<len(full) else '')
# ---------------------------------------------------------------- sets
def checker(y0=-5,y1=2.4,c1='#f2efe8',c2='#2a2b33'):
    for i in range(-6,7):
        for j in range(int(y0),int(y1)+1): box((1.0,1.0,.2),(i,j+.0,-.1),clay(c1 if (i+j)%2 else c2,.35,.4,0),None,.02,wob=0)
def leonshop(S,night=False):
    S(world='#e6f1ec' if not night else '#26305e',ws=.5 if not night else .16)
    box((14,.3,9),(0,2.6,4),clay('#efe6d2' if not night else '#b8b0a2',.8,.6,0),None,.02,wob=0)
    for i in range(19): box((.68,.12,2.0),(-6.5+i*.72,2.42,1.0),clay('#7fc3b5' if i%2 else '#74b8aa',.4,.4,0),None,.04,wob=.01)
    box((14,.2,.14),(0,2.36,2.05),clay('#f6efe2',.5,.4,0),None,.03)
    mirror((-.5,2.36,3.55),2.5,2.0); box((2.9,.5,.1),(2.9,2.2,2.95),clay('#b77c4c',.6,.5,.02),None,.03); bottles(1.95,2.2,3.0,6)
    box((3.6,.14,.8),(0,2.32,5.4),clay('#1d1f26',.5,.5,0),None,.08); text("LEON'S",.5,(0,2.2,5.4),clay('#f2c14e',.5,.3,.05),font=FB,ext=.03,bev=.01)
    P,Sp=pole((-3.3,2.1,2.4)); checker(); return Sp
def rayshop(S):
    S(world='#2a1630',ws=.3); box((14,.3,9),(0,2.6,4),clay('#4a1a2c',.8,.6,0),None,.02,wob=0)
    for i in range(19): box((.68,.12,2.0),(-6.5+i*.72,2.42,1.0),clay('#2a1a20' if i%2 else '#3a2228',.4,.4,0),None,.04,wob=.01)
    box((14,.2,.14),(0,2.36,2.05),clay('#f0b43c',.35,.4,.05),None,.03)
    text("RAY'S",.75,(0,2.3,5.25),emit('#ff4f8b',4),font=FB); tube([(-1.8,2.35,4.65),(0,2.35,4.65),(1.8,2.35,4.65)],.035,emit('#ff4f8b',4))
    mirror((-.5,2.36,3.45),2.5,2.0,'#d6a640'); checker(c1='#3a2a30',c2='#15121a'); lamps(3,.8,'#ffb3e6')
def living(S,morning=False):
    S(world='#ffe3c4',ws=.6); box((14,.3,9),(0,2.6,4),clay('#f3d9c2',.8,.6,0),None,.02,wob=0)
    for i in range(14): box((.5,.06,9),(-6.5+i*1.0,2.43,4),clay('#ecc6a6',.8,.6,0),None,.02,wob=0)
    box((14,16,.2),(0,-5,-.1),clay('#a8744a',.45,.6,0),None,.01,wob=0); box((7,5,.05),(0,-1,.02),clay('#5f8f7e',.9,1,0,2),None,.02,wob=.01)
    fr=empty((2.0,2.35,4.2)); box((1.3,.1,1.5),(0,0,0),clay('#d6a640',.4,.3,.05),fr,.05); box((1.06,.04,1.26),(0,-.05,0),emit('#cfe8f0',.6),fr,.03,wob=0)
    ball(.28,(0,-.09,.12),clay(LSKIN,.5,.3,.18),fr,(1,.4,1)); box((.5,.04,.2),(0,-.08,.38),clay('#141010',.8,.9,0),fr,.05); ball(.24,(0,-.08,-.38),clay('#2f6fb0',.6,.4,0),fr,(1.2,.3,.6)); T3('No.1 SON',.12,(0,-.1,-.53),'#c4322c',fr)
    for sx in (-1,1): ball(.035,(sx*.09,-.2,.16),clay('#0c0a0a',.3,.1,0),fr,wob=0,seg=10)
    lathe([(0,0),(.35,0),(.38,.05),(.12,.1),(.1,1.6),(0,1.6)],clay('#b77c4c',.6,.5,0),None,(-3.0,.8,0)); lathe([(.22,2.2),(.55,1.55),(.58,1.5),(.25,2.18)],clay('#f2c14e',.6,.5,.2),None,(-3.0,.8,0),thick=.02)
    ball(.12,(-3.0,.8,1.75),emit('#ffd08a',10),wob=0); light('POINT',(-3.0,.8,1.8),60,'#ffc58a',.3)
def armchair(loc,col='#7f9de8'):
    E=empty(loc); c=clay(col,.8,.9,.02,2); box((2.1,1.6,1.0),(0,0,.55),c,E,.25); box((2.1,.5,2.2),(0,.65,1.2),c,E,.25); [box((.4,1.6,1.5),(sx*.95,0,.85),c,E,.2) for sx in (-1,1)]; return E
def street_night():
    ground(); nightsky(); blocks(False)
def raysfront(glow=1): return store((0,11.2,0),0,"RAY'S",'#2a1630','#f0b43c','#ff4f8b',['#5a1f33','#4a1a2c','#62263a'],False,glow=glow)
# ---------------------------------------------------------------- shots
def A(S):
    S(world='#16224f',ws=.5); street_night(); K,B=raysfront(); light('AREA',(0,11,3.6),420,'#ff8ac0',6,(0,6,0),2)
    m=mum((1.55,8.6,.1),-.25,'happy',cut='ray',arms={'R':[(-.9,-.1,2.3),(-.75,-.4,3.0)]}); r=ray((.15,9.1,.1),.25,'smug',arms={'L':[(.85,-.1,2.3),(1.0,-.15,2.95)]}); cl=clippers(r['handL'],(0,-.12,-.25),(pi,0,0))
    l=leon((-.9,-1.6,.1),.45,'shock',arms={'R':[(-.86,-.05,1.45),(-.74,-.3,.98)],'L':[(.9,-.12,1.45),(.62,-.55,1.25)]}); P,Sp=pole((2.0,-.6,0),s=1.0)
    a=empty((-2.3,-.9,.1),rot=(0,0,-.3)); box((1.05,.08,1.5),(0,0,.78),clay('#1d1f26',.6,.6,0),a,.05,rot=(-.14,0,0))
    for x,z,sz,c in (("LEON'S",1.17,.21,'#f2c14e'),("BARBERS",.93,.17,'#ffffff'),("OPEN",.56,.27,'#45D9D1')): text(x,sz,(0,-.11+(z-.8)*.14,z),clay(c,.7,.3),a,rot=(pi/2-.14,0,0),font=FB,ext=.012,bev=.006)
    light('AREA',(-4.2,2.2,6.2),760,'#7fa4ff',2.2,(-.6,-1.3,2.4)); light('AREA',(3.6,-5,4.6),430,'#ffc58a',2.6,(-.5,-1.4,2.4)); light('AREA',(-5,-6,3),150,'#9fbcff',4,(-.5,-1.4,2.2)); light('AREA',(2,6,8.5),420,'#ffb870',4,(0,9.2,1.2))
    C=cam((.55,-9.3,2.55),(.3,2,3.35),40,(-.9,-2,2.9),1.6); a2=L("At his rival's.")
    def p(t):
        g=e(t,.3,.7); h=l['head']; h.rotation_euler=(.04+jit(t,1),.02,-.3+.75*g-.55*e(t,a2,a2+.3)); look(l,-.3+1.1*g-.9*e(t,a2,a2+.25),.1); blink(l,bl(t,.25,a2+.6)); brows(l,.1)
        Sp.rotation_euler[2]=t*2.2; m['armR'].rotation_euler=(0,.12*math.sin(t*7),.1*math.sin(t*7)); m['head'].rotation_euler=(0,.08*math.sin(t*3),.15); m['root'].location.z=.1+.05*abs(math.sin(t*4))
        r['armL'].rotation_euler=(0,.2*math.sin(t*9),0); talk(r,.4*abs(math.sin(t*5))); neon(B,.35 if round(t*12) in (4,6) else 1)
        x=t/max(.1,nxt('A')); cset(C,(.55-.12*x,-9.6+.9*x,2.6),(.35-.1*x,2,3.5),focus=(-.9,-2,2.9))
    return p
def B_(S):
    Sp=leonshop(S); lamps(3,.9); light('AREA',(-3.5,-6,5),340,'#fff0d8',3,(-.3,0,2.5)); light('AREA',(3.5,1.8,5.6),170,'#ffd9a0',1.5,(.4,.1,3))
    bchair((-.9,-.3,0),.25); l=leon((1.05,.4,.12),-.2,'happy',arms={'R':[(-.9,-.25,1.5),(-.7,-.85,1.65)],'L':[(.9,-.35,1.7),(.85,-.85,2.3)]}); cl=clippers(l['handL'],(0,-.12,-.25),(pi,0,0))
    hs=[ball(.05,(0,0,-9),clay('#3a2a20',.8,.8,0),None,(1.4,.6,.5),wob=0,seg=10) for i in range(8)]
    C=cam((.1,-8.4,3.0),(.1,0,3.0),40,(.6,-.3,3),2)
    def p(t):
        x=frac('B',t); u=t-ST['B']; bz=math.sin(t*60)*.02; cl.location=(bz,-.12,-.25); a=L("He's a barber."); g=e(t,a,a+.3)
        l['head'].rotation_euler=(-.04+jit(t,1),.06*math.sin(u*3),-.2+.2*g); look(l,-.6*(1-g),-.2*(1-g)); brows(l,.04+.04*g); blink(l,bl(t,ST['B']+.5,a+.9)); l['root'].location.z=.12+.03*abs(math.sin(u*3.5)); l['armL'].rotation_euler=(.2*math.sin(u*5),0,.1*math.sin(u*5)); talk(l,.4*g*abs(math.sin(t*6)))
        for i,o in enumerate(hs): c=(u*1.4+i/8)%1; o.location=(1.75+.2*math.sin(i*5),-.75,3.6-1.5*c*c); o.rotation_euler=(c*6+i,i,0)
        Sp.rotation_euler[2]=t*2.2; cset(C,(.3-.4*x,-8.6+1.2*x,3.0),(.1,0,3.05),focus=(.6,-.3,3))
    return p
def C_(S):
    living(S); light('AREA',(-3.5,-6,5),420,'#fff0d8',3,(0,0,2.5)); light('AREA',(3.5,1.8,5.6),200,'#ffd9a0',1.5,(0,.1,3))
    armchair((0,.6,0)); m=mum((0,.25,.42),0,'happy',arms={'R':[(-.85,-.4,1.7),(-.3,-.9,2.05)],'L':[(.85,-.4,1.7),(.3,-.9,2.05)]}); sit(m)
    ph=minip(None,(0,-.85,2.55),(-.45,0,pi),.36); tb=empty((1.75,-.6,0)); lathe([(0,0),(.4,0),(.4,1.15),(0,1.15)],clay('#b77c4c',.6,.5,0),tb); lathe([(0,1.15),(.17,1.15),(.19,1.5),(0,1.5)],clay('#f6f1e6',.4,.3,.05),tb); tube([(.18,0,1.42),(.3,0,1.35),(.18,0,1.22)],.03,clay('#f6f1e6',.4,.3,.05),tb)
    st=[ball(.05,(0,0,-9),clay('#ffffff',.9,.5,.3),None,wob=.02,seg=10) for i in range(4)]
    C=cam((0,-8.0,3.0),(0,0,2.95),40,(0,-.6,2.9),2.4); a=L("So she googles Leon's Barbers.")
    def p(t):
        x=frac('C',t); u=t-ST['C']; g=e(t,a-.2,a+.1); m['head'].rotation_euler=(.25*g+jit(t,1),.04*math.sin(u*3),.15*(1-g)); look(m,.4*(1-g),-.85*g); blink(m,bl(t,ST['C']+.5,a+1.1)); talk(m,flap(t,"His mum fancies a trim.")*.0+.3*(1-g)*abs(math.sin(t*5)))
        ph.location=(0,-.95,2.45+.15*g); ty=(t>a+.1)*abs(math.sin(t*22)); m['armR'].rotation_euler=(.05*ty,0,0); m['armL'].rotation_euler=(.05*abs(math.sin(t*22+1))*(t>a+.1),0,0)
        for i,o in enumerate(st): c=(u*.4+i/4)%1; o.location=(1.75+.08*math.sin(c*9+i),-.6,1.6+1.2*c); o.scale=(.6+c,)*3
        cset(C,(.2-.3*x,-8.2+1.4*x,3.0),(0,0,2.95),focus=(0,-.6,2.9))
    return p
def D(S):
    S(world='#0f4a4a',ws=.6); box((40,.3,30),(0,4,8),clay('#1aa6a0',.8,.6,0),None,.01,wob=0); ph=phone(None,(0,0,2.55),(-.05,0,0),1.12)
    tx=bar(ph,"leon's barbers"); rc=card(ph,.6,"Ray's Barbers",'Walk-ins welcome','BOOK NOW','#c4322c'); lc=card(ph,-.6,"Leon's Barbers",'Barber shop','',None,False)
    r=ray((1.6,-.7,.9),-.35,'smug',s=.5,arms={'R':[(-.85,-.1,2.3),(-1.0,-.15,2.95)]})
    light('AREA',(-3.5,-6,6),560,'#fff0d8',3,(0,0,3)); light('AREA',(4,1,6),420,'#ff8ac0',2,(0,0,3)); C=cam((0,-8.6,3),(0,0,3.3),40,(0,-.3,3),3); a=L("Top result?"); b=L("An ad for Ray's, across the road.")
    def p(t):
        x=frac('D',t); tx.data.body="leon's barbers"; q=pop(t,a+.25,.35); rc.scale=(max(.001,q),)*3; lc.location.z=.6-1.2*e(t,a+.15,a+.45)
        w=pop(t,b+.05,.4); on=t>b; r['root'].scale=(.5*w,)*3 if on else (.001,)*3; r['root'].location=(2.1-.5*min(1,w),-.7,.75+.55*min(1,w)); r['armR'].rotation_euler=(0,.3*math.sin(t*10),0); talk(r,.6 if on else 0); r['head'].rotation_euler=(0,.07*math.sin(t*7),.2)
        g=e(t,b+.2,b+.8); rc.location=(0,-.16-.25*g,.6); rc.scale=(max(.001,q)*(1+.1*g),)*3
        cset(C,(0,-9.4+.6*x,3.0),(0,0,3.0+.1*x),focus=(0,-.3,3))
    return p
def E_(S):
    living(S); light('AREA',(-3.5,-6,5),420,'#fff0d8',3,(0,0,2.5)); light('AREA',(3.5,1.8,5.6),200,'#ffd9a0',1.5,(0,.1,3))
    armchair((0,.6,0)); m=mum((0,.25,.42),0,'happy',arms={'R':[(-.85,-.45,1.7),(-.35,-.95,2.35)],'L':[(.85,-.4,1.7),(.3,-.95,2.15)]}); sit(m)
    ph=minip(None,(.05,-1.15,2.45),(-.35,0,pi+.05),.4); rings=[]
    for i in range(3):
        bpy.ops.mesh.primitive_torus_add(major_radius=.3,minor_radius=.025); o=bpy.context.object; o.data.materials.append(emit('#45D9D1',3)); o.rotation_euler=(pi/2,0,0); o.location=(0,0,-9); rings.append(o)
    C=cam((.3,-5.4,3.25),(0,0,3.05),45,(0,-.9,3.1),2.2); a=L("Mum taps the first thing she sees."); tp=a+.9
    def p(t):
        x=frac('E',t); u=t-ST['E']; pk=[e(t,tp-.35,tp)-e(t,tp+.12,tp+.3),e(t,tp+.35,tp+.55)-e(t,tp+.6,tp+.75)]; k=max(pk)
        m['armR'].rotation_euler=(-.35*k,0,-.25*k); m['head'].rotation_euler=(.2+jit(t,1),.03*math.sin(u*4),0); look(m,0,-.8); brows(m,.06+.04*k); talk(m,.25+.25*k); blink(m,bl(t,ST['E']+.4))
        for i,o in enumerate(rings): c=t-tp-.15*i; o.location=(.05,-1.4,2.6) if 0<c<.5 else (0,0,-9); s=.3+c*2.2; o.scale=(s,s,s)
        cset(C,(.3-.2*x,-5.6+.7*x,3.25),(0,0,3.05),focus=(0,-.9,3.1))
    return p
def F(S):
    S(world='#16224f',ws=.45); street_night(); K,B=raysfront(); light('AREA',(0,11,3.6),420,'#ff8ac0',6,(0,6,0),2)
    r=ray((1.0,9.0,.1),.0,'smug',arms={'R':[(-.85,-.1,2.3),(-1.05,-.15,2.95)],'L':[(.9,-.3,1.5),(.7,-.8,1.75)]}); cl=clippers(r['handL'],(0,-.12,-.25),(pi,0,0))
    l=leon((-.7,3.0,.1),pi-.3,'sad',s=.95); light('AREA',(-4.2,0,6),500,'#7fa4ff',2.5,(-.7,3,2.4)); light('AREA',(2,6,8.5),420,'#ffb870',4,(1,9,1.2))
    C=cam((.4,-7.6,3.3),(.4,6,3.4),40,(0,8.7,2.5),2.2)
    def p(t):
        u=t-ST['F']; dr=pop(t,ST['F']+.15,.4); B.location.z=4.75+5*(1-min(1,dr)) if dr<1 else 4.75; B.rotation_euler[1]=.06*math.sin((t-ST['F']-.55)*16)*math.exp(-4*max(0,t-ST['F']-.55)) if t>ST['F']+.55 else 0
        r['armR'].rotation_euler=(0,.25*math.sin(u*12),0); r['head'].rotation_euler=(0,.06*math.sin(u*6),0); talk(r,.5); r['root'].location.z=.1+.05*abs(math.sin(u*6)); neon(B,1 if round(t*12)%9 else .4)
        l['head'].rotation_euler=(jit(t,1)-.05,0,.12-.3*e(t,ST['F']+.2,ST['F']+.5)); l['head'].location.z=2.42-.07*e(t,ST['F']+1,ST['F']+1.3)
        x=frac('F',t); cset(C,(.4,-7.9+2.2*x,3.35),(.4+.1*x,6,3.4),focus=(0,8.7,2.5))
    return p
def G(S):
    rayshop(S); light('AREA',(-3.5,-6,5),420,'#ffe6f4',3,(0,0,2.6)); light('AREA',(3.5,2,5.6),260,'#ff9ad8',1.5,(0,0,3))
    bchair((-.3,.0,0),0,'#c4322c'); m=mum((-.3,-.15,.42),0,'happy',cut='ray',arms={'L':[(.95,-.3,2.4),(1.05,-.75,3.05)],'R':[(-.85,-.45,1.6),(-.4,-.95,1.55)]}); sit(m); cape(m,'#1d1f26')
    sp=minip(*held(m,'L',(1.05,-.75,3.05),(0,-.14,.25)),(.25,0,2.6),.36,'#ffffff')
    r=ray((1.35,.85,.12),-.45,'smug',arms={'R':[(-.9,-.3,2.3),(-.62,-.45,3.05)],'L':[(.9,-.3,1.5),(.7,-.8,1.75)]}); cl=clippers(r['handL'],(0,-.12,-.25),(pi,0,0))
    for sx in (-1,1): tube([(0,-.1,-.32),(sx*.07,-.12,-.55),(sx*.12,-.13,-.72)],.05,clay('#e8b48f',.5,.3,.18),r['handR'])
    fl=flashlight((.7,-1.6,3.2),(-.3,0,3.2)); hs=[ball(.06,(0,0,-9),clay('#d8d2d8',.8,.8,0),None,wob=.02,seg=10) for i in range(10)]
    C=cam((.1,-8.4,3.15),(.2,0,3.05),40,(0,-.5,3),2.4); a=L("Mum, in Ray's chair."); f1=L("Leon gets a selfie.")+.35
    def p(t):
        x=frac('G',t); fz=0<t-f1<.12; fl.data.energy=1400 if fz else 0; m['head'].rotation_euler=(-.05+jit(t,1),-.12,.25); look(m,.7,.25); talk(m,.35); blink(m,bl(t,f1+.05))
        r['head'].rotation_euler=(0,-.15,.35+jit(t,2)); look(r,-.5,0); talk(r,.3*abs(math.sin(t*4))); r['armR'].rotation_euler=(0,.08*math.sin(t*6),0)
        for i,o in enumerate(hs): c=((t-ST['G'])*.7+i/10)%1; o.location=(-.3+.7*math.cos(i*2.3)*(1+c),-1.0,3.6-3*c*c); o.rotation_euler=(c*6,i,0)
        cset(C,(.1-.2*x,-8.6+1.0*x,3.15),(.1,0,3.1),focus=(0,-.5,3))
    return p
def H(S):
    Sp=leonshop(S); lamps(3,.9); light('AREA',(-3.5,-6,5),340,'#fff0d8',3,(-.3,0,2.5)); light('AREA',(3.5,1.8,5.6),170,'#ffd9a0',1.5,(.4,.1,3))
    bchair((-1.5,.2,0),.3); l=leon((.35,-.1,.12),0,'shock',arms={'R':[(-.95,-.3,1.7),(-.8,-.9,2.15)],'L':[(.95,-.35,1.6),(.95,-.85,2.05)]})
    mp=minip(*held(l,'R',(-.8,-.9,2.15),(.0,-.16,.25)),(.5,0,pi-.4),.36,'#ffd6e2'); cl=clippers(l['handL'],(0,-.12,-.25),(pi,0,0))
    C=cam((0,-7.8,3.05),(0,0,3.1),40,(0,-.6,3),2.2); a=L("Where are you?")
    def p(t):
        x=frac('H',t); g=e(t,a-.1,a+.1); l['head'].rotation_euler=(.12-.1*g+jit(t,1),0,.1*math.sin((t-a)*20)*g*(1-e(t,a+.4,a+.7))); look(l,-.3,-.6+.6*g); brows(l,.03+.1*g); talk(l,.85*g); blink(l,bl(t,ST['H']+.4))
        d=e(t,a,a+.45); cl.parent=l['handL']; cl.location=(0,-.12,-.25-2.2*d*d); cl.rotation_euler=(pi+2.5*d,.6*d,0); l['root'].location.z=.12+.08*g*abs(math.sin(t*9))
        Sp.rotation_euler[2]=t*2.2; cset(C,(0,-8.0+1.6*x,3.05),(0,0,3.12),focus=(0,-.6,3))
    return p
def I(S):
    S(world='#1b1030',ws=.5); box((40,.3,30),(0,4,8),clay('#2a1a4a',.8,.6,0),None,.01,wob=0); box((40,40,.2),(0,0,-.1),clay('#24163e',.6,.6,0),None,.01,wob=0)
    box((7.2,1.4,1.0),(0,-.4,.5),clay('#3a2a5a',.6,.5,0),None,.06)
    PH=[];RR=[];TX=[];SP=[]
    for i in range(3):
        x=(i-1)*1.2; p_=phone(None,(x,-.5,1.75),(-.08,0,0),.28); TX.append(bar(p_,'',1.4)); card(p_,.3,"Leon's Barbers",'Barber shop','',None,False); PH.append(p_)
        r=ray((x,.25,1.0),0,'smug',s=.33,arms={'R':[(-.85,-.1,2.3),(-1.0,-.15,2.95)],'L':[(.85,-.1,2.3),(1.0,-.15,2.95)]}); RR.append(r)
        SP.append(tube([(x,.25,1.0),(x+.1,.25,1.3),(x-.1,.25,1.6),(x+.1,.25,1.9),(x,.25,2.2)],.04,gloss('#c9ccd2',.2),None))
    light('AREA',(-3,-7,6),700,'#ffe6c8',3,(0,0,2.4)); light('AREA',(4,2,6),500,'#ff8ac0',2,(0,0,3)); light('AREA',(-4,2,5),300,'#7f8fff',2,(0,0,3))
    C=cam((0,-8.6,3.0),(0,0,2.4),40,(0,-.5,2.2),3.5); a=ST['I']; w=Z("whenever anyone searches for Leon.")
    def p(t):
        x=frac('I',t)
        for i in range(3):
            t0=a+.35+i*(w-a-.6)/3; typed(TX[i],'leon',t,t0-.3,t0); q=pop(t,t0+.05,.35) if t>t0 else .001; on=t>t0; r=RR[i]; k=min(1,q)
            r['root'].scale=(.33*max(.001,q),)*3 if on else (.001,)*3; r['root'].location=((i-1)*1.2,.25,.8+1.25*k+.08*math.sin((t-t0)*14)*on); SP[i].scale=(1,1,max(.01,k*1.3)) if on else (.001,)*3
            r['armR'].rotation_euler=(0,.3*math.sin(t*10+i),0); r['armL'].rotation_euler=(0,-.3*math.sin(t*10+i),0); talk(r,.6 if on else 0); r['head'].rotation_euler=(0,.08*math.sin(t*7+i),0); PH[i].location.z=1.75-.06*math.exp(-(t-t0)*9)*(t>t0)
        cset(C,(0,-7.7+.5*x,3.0),(0,0,2.65),focus=(0,-.5,2.2))
    return p
def J(S):
    leonshop(S,night=True); lamps(1,.5,y=-.7); light('AREA',(-4,-6,5),240,'#9fbcff',3,(0,0,2.6)); light('AREA',(3,-4,3),160,'#ffc58a',2,(0,0,2.6))
    l=leon((1.25,-.6,.12),-.35,'happy',s=.9,arms={'R':[(-.85,-.35,1.6),(-.55,-.85,2.0)],'L':[(.85,-.35,1.6),(.55,-.85,2.0)]})
    ph=phone(None,(-.55,-2.2,2.9),(-.06,0,.12),.62,'#ffffff',.8); tx=bar(ph,"leon's barbers"); rc=card(ph,.6,"Ray's Barbers",'Walk-ins welcome','BOOK NOW','#c4322c'); lc=card(ph,.6,"Leon's Barbers",'Book a cut today','BOOK NOW','#1aa6a0')
    sts=[star(.12,(0,0,-9),clay('#f5b82e',.3,.2,.05)) for i in range(12)]; light('AREA',(-.5,-4,3),120,'#fff4ee',1,(-.5,-2,3))
    C=cam((0,-8.6,3.0),(0,0,3.1),40,(-.3,-1.5,3),3); o_=L("His own ad, on his own name.")+.15
    def p(t):
        x=frac('J',t); q=pop(t,o_,.4) if t>o_ else .001; lc.scale=(max(.001,q),)*3; rc.location.z=.6-1.2*e(t,o_-.1,o_+.25)
        for i,s in enumerate(sts): c=t-o_-.1; an=i*math.tau/12; s.location=(-.55+2.2*c*math.cos(an),-2.8,3.0+2.4*c*math.sin(an)-1.2*c*c); s.scale=(max(.001,1-c/.9),)*3 if c>0 else (.001,)*3; s.rotation_euler=(c*5,c*4+i,0)
        j=e(t,o_+.1,o_+.3); l['root'].location.z=.12+.25*abs(math.sin((t-o_)*9))*j*(1-e(t,o_+1,o_+1.4)); l['armL'].rotation_euler=(-1.2*j,(.55+.15*math.sin(t*10))*j,0); l['armR'].rotation_euler=(-1.2*j,-(.55+.15*math.sin(t*10))*j,0); talk(l,.7*j); look(l,-.7*(1-j),-.3*(1-j)); l['head'].rotation_euler=(0,0,.2*(1-j)); blink(l,bl(t,ST['J']+.6))
        ty=(t<o_)*abs(math.sin(t*20))
        if t<o_: l['armR'].rotation_euler=(.06*ty,0,0); l['armL'].rotation_euler=(.06*abs(math.sin(t*20+1)),0,0)
        cset(C,(.1-.2*x,-8.8+1.0*x,3.0),(0,0,3.1),focus=(-.3,-1.5,3))
    return p
def K(S):
    S(world='#ffe9b0',ws=.7); box((40,.3,30),(0,4,8),clay('#f6c86a',.8,.6,0),None,.01,wob=0); ph=phone(None,(0,0,2.55),(-.05,0,0),1.12)
    for i in range(9): a=i*pi/4.5; tube([(4.8*math.cos(a)*.3,3.7,3+4.8*math.sin(a)*.3),(4.8*math.cos(a)*2,3.7,3+4.8*math.sin(a)*2)],.18,clay('#ffd98a',.8,.6,.1),None)
    tx=bar(ph,''); rc=card(ph,.6,"Ray's Barbers",'Walk-ins welcome','BOOK NOW','#c4322c'); lc=card(ph,.6,"Leon's Barbers",'Book a cut today','BOOK NOW','#1aa6a0')
    l=leon((-1.6,-.7,.9),.35,'happy',s=.5,arms={'R':[(-.85,-.1,2.3),(-1.0,-.15,2.95)],'L':[(.85,-.1,2.3),(1.0,-.15,2.95)]})
    sts=[star(.16,(0,0,-9),clay('#f5b82e',.3,.2,.05)) for i in range(12)]
    light('AREA',(-3.5,-6,6),560,'#fff0d8',3,(0,0,3)); light('AREA',(4,1,6),420,'#45D9D1',2,(0,0,3)); C=cam((0,-8.6,3),(0,0,3.3),40,(0,-.3,3),3); a=ST['K']+.3; b=L("There's Leon, right at the top.")
    def p(t):
        x=frac('K',t); typed(tx,"leon's barbers",t,a,b-.35); q=pop(t,b-.25,.35) if t>b-.25 else .001; lc.scale=(max(.001,q),)*3; rc.scale=(1,1,1) if t>b-.45 else (.001,)*3; rc.location.z=.6-1.2*e(t,b-.3,b)
        w=pop(t,b+.1,.4); on=t>b+.05; l['root'].scale=(.5*w,)*3 if on else (.001,)*3; l['root'].location=(-2.1+.5*min(1,w),-.7,.75+.55*min(1,w)); l['armR'].rotation_euler=(0,.3*math.sin(t*10),0); l['armL'].rotation_euler=(0,-.3*math.sin(t*10),0); talk(l,.7 if on else 0); l['head'].rotation_euler=(0,.07*math.sin(t*7),-.2)
        for i,s in enumerate(sts): c=t-b-.1; an=i*math.tau/12; s.location=(3.0*c*math.cos(an),-.6,3.6+3.2*c*math.sin(an)-1.5*c*c); s.scale=(max(.001,1-c/.9),)*3 if c>0 else (.001,)*3; s.rotation_euler=(c*5,c*4+i,0)
        cset(C,(0,-9.4+.6*x,3.0),(0,0,3.0+.1*x),focus=(0,-.3,3))
    return p
def Lx(S):
    Sp=leonshop(S); lamps(3,.9); light('AREA',(-3.5,-6,5),340,'#fff0d8',3,(-.3,0,2.5)); light('AREA',(3.5,1.8,5.6),170,'#ffd9a0',1.5,(.4,.1,3))
    bchair((1.0,.0,0),-.2); l=leon((1.55,1.1,.12),-.3,'shock',arms={'R':[(-.9,-.3,1.5),(-.7,-.85,1.7)],'L':[(.9,-.3,1.5),(.75,-.8,1.75)]}); cl=clippers(l['handR'],(0,-.12,-.25),(pi,0,0))
    m=mum((-1.0,-.6,.1),.35,'sad',cut='ray',arms={'R':[(-.95,-.2,2.3),(-.55,-.35,3.15)],'L':[(.9,-.3,1.5),(.85,-.75,1.6)]})
    C=cam((.1,-8.6,3.05),(.15,0,3.0),40,(-.4,-.7,3),2.4); a=L("Can you fix what Ray did?")
    def p(t):
        x=frac('Lx',t); en=e(t,ST['Lx'],ST['Lx']+.55); u=t-ST['Lx']; m['root'].location=(-1.0-2.6*(1-en),-.6,.1+.14*abs(math.sin(u*11))*(1-en)); m['root'].rotation_euler=(0,.05*math.sin(u*11)*(1-en),.35)
        talk(m,flap(t,"Can you fix what Ray did?")*.9); g=e(t,a,a+.2); m['armR'].rotation_euler=(.15*math.sin(t*9)*g,0,0); m['head'].rotation_euler=(-.05+jit(t,1),.05*math.sin(t*5),.2-.15*g); look(m,.5,0); brows(m,.05,.15); blink(m,bl(t,a+.8))
        l['head'].rotation_euler=(.05,0,-.35*e(t,ST['Lx']+.2,ST['Lx']+.5)); look(l,-.7*e(t,ST['Lx']+.2,ST['Lx']+.4),.1); brows(l,.1); blink(l,bl(t,ST['Lx']+.15)); l['root'].location.z=.12+.06*abs(math.sin(t*3))
        Sp.rotation_euler[2]=t*2.2; cset(C,(.1-.2*x,-8.8+1.2*x,3.05),(.1,0,3.0),focus=(-.4,-.7,3))
    return p
def M(S):
    Sp=leonshop(S); lamps(3,.9); light('AREA',(-3.5,-6,5),360,'#fff0d8',3,(-.3,0,2.5)); light('AREA',(3.5,1.8,5.6),170,'#ffd9a0',1.5,(.4,.1,3))
    bchair((-.3,.0,0),0,'#1aa6a0'); m=mum((-.3,-.15,.42),0,'happy',cut='leon',arms={'L':[(.95,-.3,2.4),(1.05,-.75,3.05)],'R':[(-.85,-.45,1.6),(-.4,-.95,1.55)]}); sit(m); cape(m,'#2f6fb0')
    sp=minip(*held(m,'L',(1.05,-.75,3.05),(0,-.14,.25)),(.25,0,2.6),.36,'#ffffff')
    l=leon((1.35,.85,.12),-.45,'happy',arms={'R':[(-.9,-.3,2.3),(-.62,-.45,3.05)],'L':[(.9,-.3,1.5),(.7,-.8,1.75)]}); cl=clippers(l['handL'],(0,-.12,-.25),(pi,0,0))
    tube([(0,-.1,-.32),(0,-.16,-.55),(0,-.2,-.7)],.06,clay(LSKIN,.5,.3,.18),l['handR'])
    fl=flashlight((.7,-1.6,3.2),(-.3,0,3.2)); pl=plane((0,0,-9))
    C=cam((.1,-8.4,3.15),(.2,0,3.05),40,(0,-.5,3),2.4); f1=ST['M']+.45; s0=L("the selfie goes to Ray.")
    def p(t):
        x=frac('M',t); fz=0<t-f1<.12; fl.data.energy=1400 if fz else 0; m['head'].rotation_euler=(-.05+jit(t,1),-.12,.25); look(m,.7,.25); talk(m,.4); blink(m,bl(t,f1+.05))
        l['head'].rotation_euler=(0,-.15,.35+jit(t,2)); look(l,-.5,0); talk(l,.3*abs(math.sin(t*4))); l['armR'].rotation_euler=(0,.08*math.sin(t*6),0); Sp.rotation_euler[2]=t*2.2
        c=t-s0-.15
        if c>0: pl.location=(.75+1.3*c,-1.2-.9*c,3.6+.45*c+.15*math.sin(c*7)); pl.rotation_euler=(.3*math.sin(c*7),0,-1.1+.2*math.sin(c*5)); pl.scale=(min(1,c*4)*1.1,)*3
        else: pl.location=(0,0,-9)
        cset(C,(.1-.2*x,-8.6+1.0*x,3.15),(.1,0,3.1),focus=(0,-.5,3))
    return p
def O(S):
    S(world='#0e2f36',ws=.5); box((40,40,.2),(0,0,-.1),clay('#0f4a4a',.6,.6,0),None,.01,wob=0); box((40,.3,30),(0,7,10),clay('#0c3a3d',.8,.6,0),None,.01,wob=0)
    l=leon((-1.05,0,0),.12,'happy',arms={'L':[(.85,-.4,1.45),(.72,-1.0,1.5)]}); m=mum((1.1,.3,0),-.15,'happy',cut='leon',arms={'R':[(-.85,-.4,1.45),(-.6,-1.0,1.55)]},s=.97)
    mp=phone(*held(l,'L',(.72,-1.0,1.5),(.12,-.32,.35),.98),(-.05,.06,-.08),.32,'#ffffff',.8); bar(mp,"leon's barbers"); card(mp,.6,"Leon's Barbers",'Book a cut today','BOOK NOW','#1aa6a0'); card(mp,-.6,"Ray's Barbers",'Walk-ins welcome','BOOK NOW','#c4322c')
    light('AREA',(-3.5,-7,6),900,'#ffe6c8',3,(0,0,2)); light('AREA',(4,3,6),750,'#45D9D1',2,(0,0,2.6)); light('AREA',(-4.5,3,5),260,'#ffb870',2,(0,0,2.6)); C=cam((.1,-9.6,2.3),(.1,0,1.72),38,(0,-.5,2.6),4)
    def p(t):
        u=t-ST['O']; dc=math.exp(-u*.5); l['root'].location.z=.14*abs(math.sin(u*5.2))*dc; m['root'].location.z=.10*abs(math.sin(u*5.2+.8))*dc; l['head'].rotation_euler=(0,.07*math.sin(u*4),.05); m['head'].rotation_euler=(0,-.06*math.sin(u*4),.35-.35*e(u,.9,1.2)); look(m,-.6*(1-e(u,.9,1.1)),0); blink(l,bl(u,1.2,3.4)); blink(m,bl(u,.95,2.7)); talk(l,.6)
    return p
HF.SH=SH; HF.END=END; HF.FN=dict(A=A,B=B_,C=C_,D=D,E=E_,F=F,G=G,H=H,I=I,J=J,K=K,Lx=Lx,M=M,O=O)
if __name__=='__main__':
    m=sys.argv[1]; W=int(sys.argv[2]); spp=int(sys.argv[3]); out=os.path.abspath(sys.argv[4]); os.makedirs(out,exist_ok=True); NF=int(round(END*FPS))
    if m=='stills': HF.run([(int(round(float(x)*FPS)),round(float(x)*FPS)/FPS) for x in sys.argv[5].split(',')],W,spp,out+'/%04d.jpg')
    else:
        a,b=[int(x) for x in m.split('/')]; q=[(i,i/FPS) for i in range(NF)]; HF.run(q[NF*a//b:NF*(a+1)//b],W,spp,out+'/%04d.jpg')
