import sys,os,json,math,random
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(HERE,'..','clay-hassan'))
import film as HF, claylib as CL
from film import *
FB=HF.FB; HERE=os.path.dirname(os.path.abspath(__file__)); CF=HERE+'/comic.ttf'
TL={o[0]:o[1:] for o in json.load(open(HERE+'/timing.json'))['lines']}; HF.TL=TL
def L(x): return TL[x][0]
def Z(x): return TL[x][1]
BL=[("A",None),("B","It started with one click."),("C","Then the music started."),("D","The menu was a PDF."),("E","Somewhere, a counter was watching."),("F","They tried to go back."),("G","Dad found the number."),("H","Mum, whispered the kid."),
 ("I","Down the road, Maureen fried chips for nobody."),("J","So she did something brave."),("K","A new website."),("Lx","The family escaped in ten seconds."),("M","Chips. Hot. On the table."),("N","But the music is still playing."),("O","Is your website haunted?")]
SH=[(n,0 if k is None else math.floor((L(k)-.12)*FPS)/FPS) for n,k in BL]; ST=dict(SH)
END=math.ceil((Z("and I'll DM you how to get started.")+1.0)*FPS)/FPS
def nxt(n): i=[a for a,_ in SH].index(n); return SH[i+1][1] if i+1<len(SH) else END
def frac(n,t): return (t-ST[n])/(nxt(n)-ST[n])
def hide(o): o.scale=(.001,.001,.001)
def show(o,on,s=1): o.scale=(s,s,s) if on else (.001,.001,.001)
# ---------------------------------------------------------------- text, screens, small props
def T3(x,sz,loc,col,par,ext=.006,em=None,font=None,**k):
    o=text(x,sz,loc,emit(col,em if em is not None else (.25 if col!='#ffffff' else 1.0)),par,font=font or FB,ext=ext,bev=0,**k); o.data.space_character=1.07; return o
def TC(x,sz,loc,col,par,**k): return T3(x,sz,loc,col,par,font=CF,**k)
def phone(par,loc,rot=(0,0,0),s=1,scr='#eef3f6',se=.55):
    p=empty(loc,par,rot=rot,s=s); box((2.2,.22,4.3),(0,0,0),gloss('#15171d',.2),p,.2,wob=0); p['scr']=box((1.98,.04,4.0),(0,-.11,0),emit(scr,se),p,.12,wob=0); return p
def held(P,k,hd,off,f=1.0):
    p0=((-1 if k=='R' else 1)*.42*f,0,1.98); return P['arm'+k],tuple(h+o-q for h,o,q in zip(hd,off,p0))
def note(par=None,col='#2a1d17'):
    E=empty((0,0,-9),par); m=clay(col,.5,.4,0); ball(.16,(0,0,0),m,E,(1.3,.6,1),rot=(0,-.4,0),wob=0); tube([(.17,0,.05),(.17,0,.4),(.17,0,.75)],.035,m,E); tube([(.17,0,.75),(.3,0,.6),(.35,0,.45)],.035,m,E); return E
def tick(par,loc,s=1,col='#ffffff'):
    E=empty(loc,par,s=s); tube([(-.35,0,0),(-.1,0,-.25),(.4,0,.35)],.09,emit(col,1.2),E); return E
def walk(P,t,ph=0,k=1,sp=7):
    s=math.sin(t*sp+ph); P['legL'].rotation_euler=(.45*s*k,0,0); P['legR'].rotation_euler=(-.45*s*k,0,0); P['armL'].rotation_euler=(-.35*s*k,0,0); P['armR'].rotation_euler=(.35*s*k,0,0); P['root'].location.z=.1+.07*abs(math.sin(t*sp+ph))*k
def tri(par,loc,s,col='#ffffff',em=2.0):
    me=bpy.data.meshes.new('tri'); me.from_pydata([(0,0,0),(0,0,-1),(.42,0,-.72),(0,.2,0),(0,.2,-1),(.42,.2,-.72)],[],[(0,1,2),(5,4,3),(0,3,4,1),(1,4,5,2),(2,5,3,0)]); me.materials.append(emit(col,em))
    o=bpy.data.objects.new('tri',me); bpy.context.collection.objects.link(o); o.parent=par; o.location=loc; o.scale=(s,s,s); return o
def chips_cone(loc,par=None,s=1,rot=(0,0,0)):
    E=empty(loc,par,rot=rot,s=s); lathe([(0,0),(.06,.02),(.32,.75),(.36,.8),(.0,.8)],clay('#f3ead6',.7,.5,.05),E,wob=.02)
    lathe([(.34,.62),(.37,.66),(.37,.8),(.34,.82)],clay('#2f5fb0',.6,.5,0),E,wob=.01)
    rr=random.Random(int(loc[0]*100+loc[1]*10))
    for i in range(11): a=i*2.4; r=.2*math.sqrt((i+1)/11); box((.07,.07,.42),(r*math.cos(a),r*math.sin(a),.85+.05*rr.random()),clay('#f2b84a',.5,.6,.05,1.5),E,.03,rot=(rr.uniform(-.35,.35),rr.uniform(-.35,.35),rr.random()*3),wob=.01)
    return E
def steam(n=6):
    return [ball(.07,(0,0,-9),clay('#ffffff',.9,.4,.3),None,wob=.05,seg=14) for i in range(n)]
def steam_at(S,t,base,k=1):
    for i,o in enumerate(S):
        c=((t*.8+i/len(S))%1); bx,by,bz=base[i%len(base)]; o.location=(bx+.15*math.sin(c*6+i),by,bz+1.1*c); o.scale=(max(.001,(.6+c)*(1-c)*1.4*k),)*3
# ---------------------------------------------------------------- people
def dad(loc,rotz=0,mood='happy',**k):
    k.setdefault('fat',1.1); return person(loc,rotz=rotz,skin='#f1c9a5',top='#7a2a3a',legs='#2c3550',hair='short',haircol='#6a4022',beard='#6a4022',glasses=True,mood=mood,**k)
def mum(loc,rotz=0,mood='happy',**k):
    k.setdefault('fat',.95); return person(loc,rotz=rotz,skin='#7a4a30',top='#e3a52f',legs='#3a3f4a',hair='curly',haircol='#1d1512',mood=mood,**k)
def kid(loc,rotz=0,mood='happy',**k):
    k.setdefault('s',.62); P=person(loc,rotz=rotz,skin='#a8704a',top='#3fae6a',legs='#3fae6a',hair='quiff',haircol='#1d1512',mood=mood,fat=1.05,**k)
    for i in range(4): ball(.12,(-.25+i*.17,-.55,1.45+.08*(i%2)),clay('#2f8a52',.7,.5,.03),P['root'],(1,.4,1))  # pyjama spots
    return P
def maureen(loc,rotz=0,mood='happy',**k):
    k.setdefault('fat',1.05); P=person(loc,rotz=rotz,skin='#f1c9a5',top='#f6f3ee',apron='#2f5fb0',legs='#2a2f3a',hair='short',haircol='#b8452a',bun=True,mood=mood,**k)
    H=P['head']; lathe([(.66,.95),(.7,1.0),(.66,1.18),(.6,1.2)],clay('#ffffff',.6,.5,.05),H,(0,.03,0),sy=.98)  # paper hat band
    return P
def ghost(loc,s=1,txt=None,col='#e23b3b',rotz=0,mood='boo'):
    E=empty(loc,rot=(0,0,rotz),s=s); R={'root':E}; w=clay('#f3f0fb',.6,.3,.28)
    lathe([(0,2.1),(.35,2.05),(.62,1.85),(.78,1.5),(.85,1.0),(.9,.5),(.98,.15)],w,E,wob=.03)
    for i in range(10): a=i*math.tau/10; ball(.21,(.93*math.cos(a),.93*math.sin(a),.13),w,E,(1,1,1.25),wob=.02,seg=18)
    for sx in (-1,1):
        ball(.15,(sx*.27,-.71,1.5),gloss('#111014',.15),E,(1,.45,1.45),wob=0,seg=18); ball(.035,(sx*.27-.04,-.78,1.6),emit('#ffffff',1.2),E,wob=0,seg=8)
    R['mouth']=ball(.14,(0,-.79,1.08),gloss('#111014',.15),E,(1.05,.4,1.25 if mood=='boo' else .5),wob=0,seg=18)
    R['arms']=[]
    for sx in (-1,1): a=empty((sx*.72,-.1,1.25),E); tube([(0,0,0),(sx*.25,-.12,.15),(sx*.42,-.2,.35)],.12,w,a,[1.1,1,.8]); R['arms'].append(a)
    if txt: TC(txt,.2,(0,-.94,.62),col,E,em=.6)
    return R
def boo(R,t,i=0,k=1):
    R['root'].location.z=R.setdefault('z0',R['root'].location.z)+.25*math.sin(t*2.2+i)*k; R['root'].rotation_euler=(0,.08*math.sin(t*1.7+i)*k,R.setdefault('r0',R['root'].rotation_euler[2])+.15*math.sin(t*1.3+i)*k)
    for j,a in enumerate(R['arms']): a.rotation_euler=(0,(1 if j else -1)*.35*math.sin(t*3+i+j),0)
# ---------------------------------------------------------------- the laptop and the old site
def site_old(Sc):
    box((1.54,.01,.98),(0,0,0),emit('#1a0e5a',.9),Sc,.01,wob=0); rr=random.Random(2)
    for i in range(34): ball(.011,(rr.uniform(-.74,.74),-.008,rr.uniform(-.46,.46)),emit('#ffe14a',2.5),Sc,wob=0,seg=8)
    TC("Maureen's Fish Bar",.12,(0,-.014,.34),'#ffe14a',Sc,em=1.4)
    box((1.54,.008,.095),(0,-.008,.2),emit('#ff2fb0',1.1),Sc,.005,wob=0); mq=empty((0,0,0),Sc); TC("WELCOME TO OUR WEBSITE!!!",.058,(0,-.018,.2),'#ffffff',mq,em=1.6)
    B=empty((-.36,-.012,-.05),Sc); box((.64,.02,.2),(0,0,0),emit('#3d63d6',1.0),B,.02,wob=0); box((.6,.01,.03),(0,-.012,.085),emit('#9fb6ff',1.2),B,.005,wob=0); TC("ORDER CHIPS",.064,(0,-.022,-.005),'#ffffff',B,em=1.8)
    TC("You are visitor",.045,(.38,-.014,.08),'#3bff6a',Sc,em=1.4); box((.54,.012,.15),(.38,-.01,-.05),emit('#020202',.1),Sc,.01,wob=0); T3("0000006",.08,(.38,-.02,-.05),'#3bff6a',Sc,em=2.0)
    for i in range(16): box((.1,.008,.07),(-.75+.05+i*.1,-.008,-.38),emit('#ffd21f' if i%2 else '#111111',.9),Sc,.003,wob=0)
    box((.82,.009,.075),(0,-.012,-.38),emit('#ffd21f',.9),Sc,.003,wob=0); TC("UNDER CONSTRUCTION",.042,(0,-.02,-.38),'#111111',Sc,em=.15)
    TC("Best viewed at 800 x 600",.034,(0,-.014,-.22),'#9fb6ff',Sc,em=1.2)
    return dict(btn=B,mq=mq)
def laptop(loc,rotz=pi,ang=.38,par=None,site=True,on=True,s=1):
    E=empty(loc,par,rot=(0,0,rotz),s=s); g=clay('#8e949e',.35,.3,.03,1,.6)
    box((1.7,1.15,.07),(0,0,.035),g,E,.03); box((1.5,.5,.012),(0,.17,.075),clay('#2a2d33',.6,.3,0),E,.01,wob=0); box((.52,.3,.01),(0,-.36,.073),clay('#7d838c',.3,.2,0),E,.01,wob=0)
    Hg=empty((0,.57,.07),E,rot=(-ang,0,0)); box((1.7,.06,1.12),(0,0,.56),g,Hg,.03)
    Sc=empty((0,-.045,.57),Hg); R={'root':E,'hinge':Hg,'scr':Sc}
    if site: R.update(site_old(Sc))
    elif on: box((1.54,.01,.98),(0,0,0),emit('#1a0e5a',.9),Sc,.01,wob=0)
    else: box((1.54,.01,.98),(0,0,0),gloss('#0c0d10',.15),Sc,.01,wob=0)
    return R
# ---------------------------------------------------------------- the lounge
def lounge(night=True):
    wp,st=('#2b3646','#334156') if night else ('#d9b48a','#e3c39c')
    box((16,.3,10),(0,3.3,5),clay(wp,.8,.6,0),None,.02,wob=0)
    for i in range(10): box((.5,.12,10),(-7.2+i*1.6,3.12,5),clay(st,.8,.6,0),None,.02,wob=.01)
    box((16,16,.2),(0,-4,-.1),clay('#5a3d2a' if night else '#8a5a3a',.45,.6,0),None,.01,wob=0)
    box((16,.2,.5),(0,3.05,.25),clay('#e8e2d6',.6,.4,0),None,.04)
    # window, rain, curtains
    W=empty((-3.7,3.0,4.3)); fr=clay('#e8e2d6',.6,.4,0)
    box((2.6,.12,3.0),(0,.05,0),emit('#16245a',.7) if night else emit('#bfe3ff',1.2),W,.02,wob=0)
    for x in (-1.35,0,1.35): box((.14,.25,3.2),(x,-.02,0),fr,W,.04)
    for z in (-1.55,0,1.55): box((2.84,.25,.14),(0,-.02,z),fr,W,.04)
    if night: ball(.35,(.6,.2,.9),emit('#fff1c8',2.2),W,wob=.02)
    rain=[box((.02,.02,.42),(0,-.12,0),emit('#9fb8ff',1.4),W,.008,wob=0) for i in range(22)] if night else []
    for sx in (-1,1): box((.8,.3,4.4),(sx*1.7,-.2,-.3),clay('#6a1f2a',.85,1.2,.03,1.6),W,.15,wob=.05)
    # picture, lamp, plant
    box((1.3,.1,1.0),(2.6,3.08,4.7),clay('#c49a64',.5,.5,0),None,.04); box((1.1,.08,.8),(2.6,3.03,4.7),clay('#4f8f3e' if night else '#7cc067',.8,.8,0),None,.03); ball(.18,(2.85,2.98,4.85),clay('#f5d76e',.6,.4,.05),None,(1,.4,1))
    tube([(4.6,2.3,0),(4.6,2.3,2.5),(4.6,2.3,4.6)],.05,gloss('#2a2a2a',.3),None); lathe([(0,0),(.25,0),(.3,.08),(0,.1)],gloss('#2a2a2a',.3),None,(4.6,2.3,0))
    lathe([(.35,.0),(.55,-.8),(.6,-.85)],clay('#e9d9b8',.7,.6,.15),None,(4.6,2.3,5.2),thick=.03); bulb=ball(.2,(4.6,2.3,4.65),emit('#ffd59a',.3 if night else 14),wob=0)
    # table
    tc=clay('#7a4a2c',.5,.6,0); box((4.8,2.4,.14),(0,-.3,1.5),tc,None,.06)
    for x in (-2.1,2.1):
        for y in (-1.3,.7): box((.18,.18,1.45),(x,y,.72),tc,None,.04)
    return dict(rain=rain,bulb=bulb,W=W)
def rainfall(R,t):
    for i,r in enumerate(R['rain']): c=((t*1.6+i*.37)%1); r.location=(-1.2+2.4*((i*.618)%1),-.12,1.5-3.0*c)
def nightlights(glow=150):
    light('AREA',(-6,-4,6),260,'#6f8cff',3,(0,1,3)); light('AREA',(-3.7,1.5,4.5),180,'#7f9fff',2.5,(0,1,2.5)); light('AREA',(4,-5,5),70,'#ffb870',3,(0,1,3))
    sc=light('AREA',(0,-.6,2.3),glow,'#9fe0ff',1.4,(0,1.2,3.1)); fl=light('AREA',(-4,7,6),0,'#e6ecff',3,(0,1,3)); return sc,fl
def family_table(moods=('shock','shock','shock'),**kw):
    D=dad((0,1.05,0),0,moods[0],arms=kw.get('da',{'R':[(-.78,-.45,1.62),(-.55,-.95,1.62)],'L':[(.78,-.45,1.62),(.55,-.95,1.62)]}))
    M=mum((-1.38,1.25,0),.32,moods[1],arms=kw.get('ma',{'L':[(.75,-.4,1.65),(.55,-.85,1.66)]}))
    box((1.3,1.1,.5),(1.2,.75,.25),clay('#7a4a2c',.5,.6,0),None,.06); K=kid((1.2,.55,.5),-.35,moods[2],arms=kw.get('ka',{'R':[(-.8,-.45,1.6),(-.55,-.95,2.05)],'L':[(.8,-.45,1.6),(.55,-.95,2.05)]}))
    return D,M,K
# ---------------------------------------------------------------- inside the website
def void(nghost=4,tiles=True,bright=1.0):
    box((80,80,.2),(0,10,-.1),clay('#2a1840',.35,.6,0,.6,.5),None,.01,wob=0)
    if tiles:
        rr=random.Random(4); cols=['#ff2fb0','#3bff6a','#ffe14a','#2ad3ff']
        for r in range(18):
            for c in range(22):
                b=rr.random(); m=emit(cols[(r*7+c*3)%4],.5*bright) if b<.12 else emit('#2e1660' if (r+c)%2 else '#1f0e45',.55*bright)
                box((1.15,.2,1.15),(-12.6+c*1.2,15,.6+r*1.2),m,None,.06,wob=.01)
        for i in range(34): star(.18,(rr.uniform(-12,12),14.8,rr.uniform(1,21)),emit('#ffe14a',2.5*bright))
    G=[]; spots=[((-5.2,8,4.4),1.0,'CLICK HERE!','#e23b3b',.3),((5.0,9,5.0),1.05,'NEW!!!','#ff2fb0',-.3),((-2.6,11,7.2),.8,'WELCOME!','#3d63d6',.1),((3.0,12,2.4),.85,'SIGN UP!','#2f9c74',-.1)]
    for (p,s,tx,c,r) in spots[:nghost]: G.append(ghost(p,s,tx,c,r))
    return G
def voidlights(e_=1,torch=None):
    light('AREA',(-6,-3,8),700*e_,'#a07fff',4,(0,4,2)); light('AREA',(6,4,7),500*e_,'#2ad3ff',3,(0,4,2)); light('AREA',(0,-8,3),160*e_,'#ffb0e0',4,(0,2,2.5))
    if torch: light('SPOT',torch[0],torch[2],'#fff3d6',.25,torch[1],spot=40,blend=.5)
def torchphone(P,k='L',hd=(.62,-.75,2.2)):
    arm,lc=held(P,k,hd,(0,-.15,.25),P['root'].scale[0] and 1.1); ph=phone(arm,lc,(0,0,0),.16,'#ffffff',1.0); ball(.1,(.6,.12,1.6),emit('#fffbe8',4),ph,wob=0,seg=10); return ph
# ---------------------------------------------------------------- the chip shop
def chippy(dim=1.0):
    box((14,.3,9),(0,2.8,4.5),clay('#f4f1ea',.8,.6,0),None,.02,wob=0)
    for r in range(6):
        for c in range(17): box((.72,.1,.5),(-6.1+c*.76,2.62,.3+r*.55),clay('#ffffff' if (r+c)%2 else '#bcd3ef',.3,.3,.03),None,.05,wob=.01)
    box((14,.15,.3),(0,2.6,3.6),clay('#2f5fb0',.5,.4,0),None,.04)
    box((14,16,.2),(0,-5,-.1),clay('#d9d2c2',.45,.6,0),None,.01,wob=0)
    for i in range(-6,7):
        for j in range(-4,2): box((.98,.98,.04),(i*1.0+.5*(j%2),j*1.0-.5,.02),clay('#2a2d33' if (i+j)%2 else '#e8e2d6',.4,.4,0),None,.02,wob=0)
    mb=empty((-2.1,2.55,4.75),s=.62); box((5.6,.12,1.8),(0,0,0),clay('#1c2230',.6,.4,0),mb,.06)
    T3("MAUREEN'S",.36,(0,-.08,.55),'#ffd34a',mb,em=.9)
    for i,(a,b) in enumerate((('Cod','Haddock'),('Chips','Mushy peas'),('Sausage','Curry sauce'))): T3(a,.22,(-1.3,-.08,.1-.32*i),'#ffffff',mb,em=.8); T3(b,.22,(1.3,-.08,.1-.32*i),'#ffffff',mb,em=.8)
    # counter, fryer, warmer
    box((9,1.0,1.4),(0,-.9,.7),clay('#2f5fb0',.5,.5,.02),None,.08); box((9.2,1.25,.14),(0,-.92,1.45),clay('#c7ccd4',.25,.3,.03,1,.6),None,.06)
    st=gloss('#b9c0c8',.2); box((2.6,1.2,1.5),(2.6,1.3,.75),st,None,.06); box((2.4,1.0,.1),(2.6,1.3,1.52),gloss('#5a4a2a',.1),None,.04)
    bk=[]
    for x in (2.0,3.2): b=empty((x,1.3,1.6)); box((.8,.7,.45),(0,0,.1),clay('#3a3d44',.5,.6,0),b,.04); tube([(0,-.35,.25),(0,-.8,.45),(0,-1.1,.5)],.05,clay('#1c1c1c',.5,.4,0),b); bk.append(b)
    wm=empty((-2.2,-.9,1.52)); box((2.6,.9,.08),(0,0,.0),st,wm,.03); [box((.06,.9,.5),(x,0,.25),st,wm,.02) for x in (-1.3,1.3)]
    ch=[]
    for i in range(18): ch.append(box((.07,.07,.34),(-1.0+i*.11,.05*(i%3),.22),clay('#f2b84a',.5,.6,.05,1.5),wm,.03,rot=(.3*((i%2)*2-1),.2,0),wob=.01))
    for i in range(2): ball(.42,(.55+i*.0,-.0,.25+.25*i),clay('#c47a2c',.6,1,.05,1.4),wm,(1.3,.6,.32),wob=.03)
    lathe([(0,0),(.08,.25),(.22,.32),(.24,.34)],clay('#c4322c',.5,.5,0),None,(-3.9,-.9,1.52),wob=.01); [tube([(-3.9+.05*i,-.9,1.7),(-3.9+.05*i,-.9,1.95)],.03,clay('#f2f2f2',.5,.4,0)) for i in range(3)]
    HF.lamps(2,.75*dim,'#ffe0b0',y=-.6,z=5.6)
    return dict(baskets=bk)
# ---------------------------------------------------------------- shots
def A(S):
    S(world='#0c1430',ws=.35); R=lounge(); lp=laptop((0,-.15,1.57),s=.88); D,M,K=family_table(('shock','shock','sad'))
    sc,fl=nightlights(170); w=L("One website from 2009.")
    C=cam((.15,-7.6,3.85),(0,1,3.0),38,(0,.9,3.1),2.4)
    def p(t):
        rainfall(R,t); f=(w+.25<=t<w+.4) or (w+.5<=t<w+.58); fl.data.energy=5200 if f else 0; sc.data.energy=170+25*math.sin(t*23)*(t%1.3<.2)
        for i,P in enumerate((D,M,K)):
            P['head'].rotation_euler=(.12+jit(t,1+i),0,[0,-.25,.25][i]+.05*math.sin(t*1.4+i)); look(P,[0,.35,-.35][i],-.6+.6*e(t,w+.3,w+.5)); blink(P,bl(t,1.1+i*.3)); brows(P,.06+.06*e(t,w+.25,w+.45))
            P['root'].location.z=(.05 if (w+.25<t<w+.6) else 0)
        talk(K,.0); x=t/max(.1,nxt('A')); cset(C,(.15-.1*x,-7.6+1.6*x,3.85-.05*x),(0,1,3.0),focus=(0,.9,3.1))
    return p
def B_(S):
    S(world='#0c1430',ws=.3); R=lounge(); lp=laptop((0,-.5,1.57)); sc,fl=nightlights(60)
    light('AREA',(0,2.5,3.4),60,'#ffd0a0',2,(0,-1.1,2.1))
    # dad's arm comes in from the right
    arm=empty((0,0,0)); sk=clay('#f1c9a5',.5,.3,.18); tp=clay('#7a2a3a',.7,.45,.05)
    tube([(1.7,1.8,1.9),(.9,.9,1.75),(.35,.15,1.68)],.17,tp,arm,[1.2,1.1,1]); hd=ball(.16,(.25,.02,1.67),sk,arm,(1,1.1,.6)); tube([(.2,-.05,1.67),(.12,-.22,1.65),(.08,-.32,1.6)],.05,sk,arm)
    cur=tri(lp['scr'],(.35,-.03,.2),.09,'#ffffff',2.5)
    C=cam((.25,1.9,2.55),(0,-1.05,2.08),40,(0,-1.0,2.1),3.2); a=ST['B']; ck=L("Order chips.")-.05
    def p(t):
        rainfall(R,t); u=t-a; m=e(t,a+.15,ck-.1); cur.location=(.35+(-.36+.08-.35)*m,-.03,.2+(-.05-.2)*m)
        pr=1-.12*(ck<=t<ck+.15); lp['btn'].scale=(pr,pr,pr); arm.location=(.6*(1-e(t,a,a+.5))+.05*math.sin(u*3)*(t<ck), 0, -.04*(ck-.08<=t<ck+.12))
        lp['mq'].location.x=.9-((u*.35)%1.8)
        g=t>ck+.35; sc.data.energy=60 if not g else (60 if round(t*12)%2 else 10); lp['scr'].scale=(1,1,1) if (not g or round(t*12)%3) else (1,1,.02)
        x=frac('B',t); cset(C,(.25-.15*x,1.9-.4*x,2.55-.05*x),(0,-1.05,2.08),focus=(0,-1.0,2.1))
    return p
def C_(S):
    S(world='#0c1430',ws=.3); R=lounge(); lp=laptop((0,-.15,1.57),s=.88); D,M,K=family_table(('shock','shock','shock'),ma={'L':[(.8,-.3,1.9),(.75,-.5,2.3)]},ka={'R':[(-.8,-.35,1.9),(-.55,-.6,2.6)],'L':[(.8,-.35,1.9),(.55,-.6,2.6)]})
    sc,fl=nightlights(180); cols=['#ff2fb0','#3bff6a','#ffe14a','#2ad3ff','#ff2fb0','#ffe14a','#3bff6a','#2ad3ff']
    NT=[note(None,c) for c in cols]; st=L("Then the music started.")+.45; bi=L("By itself.")
    C=cam((.2,-7.2,3.85),(0,1,3.0),38,(0,.8,3.0),2.4)
    def p(t):
        rainfall(R,t); k=e(t,st,st+.25); R['bulb'].data.materials[0].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=.3+(9 if round(t*12)%5==0 and t>st else 0)
        for i,n in enumerate(NT):
            c=((t-st)*.55+i/len(NT))%1 if t>st else -1
            if c<0: n.location=(0,0,-9); continue
            a=i*.8+c*4; n.location=(1.6*c*math.cos(a)*1.2,-.9-1.5*c,2.0+3.4*c); n.rotation_euler=(0,.5*math.sin(c*9+i),0); n.scale=(min(1,c*6)*1.1,)*3
        sc.data.energy=180*(1+.5*math.sin(t*16)*k)
        D['head'].rotation_euler=(.05-.1*k+jit(t,1),0,0); look(D,0,-.5+.9*k); brows(D,.1*k); talk(D,.5*e(t,bi,bi+.2)); D['root'].location.y=1.05+.25*k
        M['head'].rotation_euler=(-.05*k,0,-.25*(1-k)); look(M,.4,.4*k); brows(M,.1*k); M['root'].location.x=-1.38+.3*k
        K['root'].location.z=.5-.55*e(t,bi,bi+.35); K['head'].rotation_euler=(-.1*k,0,.3*(1-k)); look(K,-.3,.5); brows(K,.1*k); blink(K,bl(t,st+.1,bi+.6))
        x=frac('C',t); cset(C,(.2,-7.2+.9*x,3.85),(0,1,3.0),focus=(0,.8,3.0))
    return p
def D_(S):
    S(world='#120a24',ws=.3); G=void(3)
    doc=empty((.3,7.5,0)); box((5.2,.2,6.8),(0,0,3.9),clay('#f4f2ee',.6,.3,.03),doc,.08); box((5.2,.26,.62),(0,-.03,7.05),clay('#c4322c',.5,.4,0),doc,.06); T3("menu.pdf",.4,(0,-.18,7.05),'#ffffff',doc,em=.9)
    for i in range(7): box((3.8-.6*(i%3),.06,.18),(-.5+.3*(i%3),-.12,6.2-.42*i),clay('#d9dce2',.7,.4,0),doc,.04,wob=0)
    box((4.4,.3,.6),(0,-.12,1.7),clay('#2a2d33',.5,.4,0),doc,.08); fe=empty((-2.05,-.3,1.7),doc); box((4.1,.1,.4),(2.05,0,0),emit('#3bff6a',1.2),fe,.04,wob=0); fe.scale=(.03,1,1)
    pc=T3("3%",.5,(0,-.32,2.35),'#2a2d33',doc,em=.05); sp=empty((0,-.25,3.6),doc); [ball(.16,(.75*math.cos(i*pi/4),0,.75*math.sin(i*pi/4)),emit('#8a909a',.4+.3*i),sp,wob=0,seg=14) for i in range(8)]
    web=empty((1.9,-.4,2.0),doc)
    for i in range(6): a=pi/2+i*pi/10; tube([(0,0,0),(.6*math.cos(a)*-1,0,.6*math.sin(a)),(1.1*math.cos(a)*-1,0,1.1*math.sin(a))],.012,clay('#e8e8ee',.8,.1,.1),web)
    for r in (.35,.65,.95): tube([(-r*math.cos(pi/2+i*pi/10),0,r*math.sin(pi/2+i*pi/10)) for i in range(6)],.01,clay('#e8e8ee',.8,.1,.1),web)
    D=dad((-1.05,3.2,.1),pi,'sad'); M=mum((-2.3,3.6,.1),pi+.25,'sad'); K=kid((1.75,3.0,.1),pi-.2,'sad'); ph=torchphone(D,'L',(.55,-.9,2.6))
    voidlights(1,((-.85,4.0,2.9),(.3,7.5,3.5),900)); light('AREA',(.3,3,6),500,'#fff8e8',4,(.3,7.5,3.5))
    C=cam((.4,-7.4,2.0),(.2,7.5,3.9),34,(.2,3,2.6),3.5); a=ST['D']; nf=L("It never finished loading.")
    def p(t):
        u=t-a; sp.rotation_euler=(0,-u*4,0); fe.scale=(.03+.01*e(t,a+.6,a+2.0),1,1); show(web,t>nf+.3,max(.001,pop(t,nf+.3,.35)))
        for i,g in enumerate(G): boo(g,t,i)
        sd=e(t,nf+.1,nf+.5); K['root'].location.z=.1-.75*sd; K['legL'].rotation_euler=(-1.4*sd,0,0); K['legR'].rotation_euler=(-1.4*sd,0,0)
        D['head'].rotation_euler=(-.35+.3*e(t,nf,nf+.4),0,.1*math.sin(u*2)); M['head'].rotation_euler=(-.3,0,-.1); K['head'].rotation_euler=(-.4+.2*sd,0,0)
        D['armR'].rotation_euler=(0,0,0)
        x=frac('D',t); cset(C,(.4,-7.4+.9*x,2.0),(.2,7.5,3.9),focus=(.2,3,2.6))
    return p
def E_(S):
    S(world='#120a24',ws=.3); G=void(2)
    oc=empty((0,10,6.4)); box((6.6,1.0,1.7),(0,0,0),clay('#3a3d44',.5,.6,0),oc,.15); TC("VISITORS",.45,(0,-.55,1.25),'#3bff6a',oc,em=1.2)
    dg=[]
    for i in range(7):
        x=-2.7+i*.9; box((.8,.2,1.25),(x,-.45,0),clay('#0c0c10',.5,.4,0),oc,.06)
        if i<6: T3('0',.85,(x,-.6,-.02),'#ffffff',oc,em=1.0)
        else: dg=[T3(str(d),.85,(x,-.6,-.02),'#ffffff',oc,em=1.0) for d in (4,5,6,7)]
    ey=[]
    for sx in (-1,1):
        ball(.75,(sx*1.3,-.2,1.9),clay('#fbf8f1',.3,.05,.05),oc,(1,.6,1.1),wob=0); pu=empty((0,0,0),oc); ball(.38,(sx*1.3,-.62,1.9),gloss('#0c0a0a',.08),pu,(1,.4,1),wob=0); ey.append(pu)
    D=dad((.05,0,.1),.05,'shock',arms={'L':[(.75,-.45,1.8),(.62,-.9,2.3)]}); ph=torchphone(D,'L',(.62,-.9,2.3)); M=mum((-1.3,.6,.1),.25,'shock',arms={'R':[(-.8,-.3,1.8),(-.55,-.7,2.2)]}); K=kid((1.2,-.2,.1),-.25,'shock')
    voidlights(.9); sp=light('SPOT',(0,-2,10),0,'#ffffff',.3,(0,.2,2),spot=28,blend=.25)
    C=cam((.1,-9.4,2.2),(0,6,5.0),36,(0,0,3),3.2); a=ST['E']; vn=L("Visitor number seven."); seven=vn+(Z("Visitor number seven.")-vn)*.75
    def p(t):
        u=t-a; k=min(3,int(max(0,t-a-.3)/.45)) if t<seven else 3
        for j,o in enumerate(dg): show(o,j==k)
        for i,pu in enumerate(ey): pu.location=(.25*math.sin(u*1.5)*(t<seven),0,-.15*(t<seven)-.25*(t>=seven))
        sp.data.energy=4200 if t>=seven else 0
        for i,g in enumerate(G): boo(g,t,i)
        fr=t>=seven
        for i,P in enumerate((D,M,K)):
            P['head'].rotation_euler=(-.15*(not fr)+jit(t,i,.02),0,([.6,-.5,.5][i]*math.sin(u*1.2+i))*(not fr)); look(P,0 if fr else .5*math.sin(u*1.2+i),.6*(not fr)); brows(P,.04+.08*fr); blink(P,bl(t,a+.7+i*.3))
            P['root'].location.z=.1+.08*(seven<t<seven+.15)
        x=frac('E',t); cset(C,(.1,-9.4+.8*x,2.2),(0,6,5.0),focus=(0,0,3))
    return p
def digger(loc):
    E=empty(loc); y=clay('#f2b81e',.45,.5,.03); k=clay('#1c1c22',.6,.6,0)
    box((1.6,1.0,.7),(0,0,.75),y,E,.12); box((.8,.9,.8),(-.3,0,1.45),y,E,.1); box((.6,.92,.5),(-.3,-.02,1.55),gloss('#9fd8ff',.1),E,.06)
    for x in (-.55,.55):
        for yy in (-.5,.5): lathe([(0,-.12),(.32,-.12),(.35,0),(.32,.12),(0,.12)],k,E,(x,yy,.35),seg=20).rotation_euler=(pi/2,0,0)
    Ar=empty((.6,0,1.1),E); tube([(0,0,0),(.6,0,.6),(1.2,0,.3)],.09,y,Ar); box((.4,.5,.3),(1.3,0,.1),clay('#5a5d66',.5,.5,0),Ar,.05); ball(.1,(-.3,0,2.0),emit('#ff8a1c',6),E,wob=0)
    return E,Ar
def F_(S):
    S(world='#120a24',ws=.3); G=void(2)
    bb=empty((0,9,1.4),s=1.3); box((4.4,.6,1.8),(0,0,3.2),clay('#8a90a0',.5,.5,0),bb,.3); box((4.2,.2,1.6),(0,-.25,3.25),clay('#c9cdd6',.4,.4,0),bb,.25)
    TC("BACK",.75,(.45,-.4,3.2),'#2a2d33',bb,em=.05); ar=empty((-1.3,-.42,3.2),bb); me=bpy.data.meshes.new('ar'); me.from_pydata([(-.45,0,0),(.2,0,.45),(.2,0,-.45),(-.45,-.08,0),(.2,-.08,.45),(.2,-.08,-.45)],[],[(0,1,2),(3,5,4),(0,3,4,1),(1,4,5,2),(2,5,3,0)]); me.materials.append(clay('#2a2d33',.5,.4,0)); o=bpy.data.objects.new('ar',me); bpy.context.collection.objects.link(o); o.parent=ar
    BR=empty((0,4.6,0)); yk=clay('#ffd21f',.5,.5,.03); bk=clay('#16161a',.5,.5,0)
    for x in (-2.6,2.6): box((.25,.25,1.8),(x,0,.9),clay('#f2f2f2',.5,.5,0),BR,.05)
    for i in range(10): box((.52,.22,.4),(-2.35+i*.52,0,1.45),yk if i%2 else bk,BR,.04)
    box((3.6,.15,.8),(0,-.05,2.35),yk,BR,.06); TC("UNDER CONSTRUCTION",.27,(0,-.16,2.35),'#16161a',BR,em=.05)
    for x in (-3.4,3.4): lathe([(0,0),(.45,0),(.4,.1),(.12,1.1),(0,1.12)],clay('#ff6a1c',.5,.5,.03),BR,(x,-.3,0),seg=24); lathe([(.32,.4),(.27,.6)],clay('#ffffff',.5,.5,0),BR,(x,-.3,0),seg=24,thick=.02)
    dgg,arm=digger((-6,3.2,0))
    FM=[dad((-.2,-1.0,.1),pi,'shock'),mum((-1.4,-.6,.1),pi,'shock'),kid((.9,-1.2,.1),pi,'shock')]
    voidlights(1); light('AREA',(0,6,6),500,'#fff0d8',3,(0,8,3))
    C=cam((.6,-9.0,7.2),(0,6,3.8),36,(0,3,2.5),4); a=ST['F']; uc=L("Under construction.")
    def p(t):
        u=t-a; up=pop(t,uc-.05,.4) if t>uc-.05 else .001; BR.scale=(1,1,max(.001,up)); BR.location.z=0
        dgg.location=(-6+7.5*e(t,uc+.2,nxt('F')),3.2,0); arm.rotation_euler=(0,.25*math.sin(t*6),0)
        for i,g in enumerate(G): boo(g,t,i)
        for i,P in enumerate(FM):
            run=e(t,a,a+.2)*(1-e(t,uc+.05,uc+.25)); P['root'].location.y=[-1.0,-.6,-1.2][i]+2.6*e(t,a,uc+.15)
            walk(P,t*1.6,i,run,9); P['root'].rotation_euler=(-.25*e(t,uc+.05,uc+.2)*(1-e(t,uc+.6,uc+.9)),0,pi)
            P['head'].rotation_euler=(-.15,0,0)
        x=frac('F',t); cset(C,(.6,-9.0+.8*x,7.2),(0,6,3.8),focus=(0,3,2.5))
    return p
def pixphoto(loc,s=1,rotz=0):
    E=empty(loc,rot=(0,0,rotz),s=s); box((4.6,.25,3.4),(0,0,0),clay('#c9a24a',.4,.5,.05),E,.12); box((4.2,.1,3.0),(0,-.1,0),clay('#1c1a26',.5,.4,0),E,.04)
    rows=['NNNNNNNNNNNNNN','NNNNNNNNNNNNNN','RWRWRWRWRWRWRW','BBYYYBBBBYYYBB','BBYYYBDDBYYYBB','BBYYYBDDBYYYBB','GGGGGGGGGGGGGG','WWWWWWWWWWWWWW','WgWgGgWgWgGWgW','WWWWWWWWWWWWWW']
    cm={'N':'#1f2a5a','R':'#c4322c','W':'#e8e2d6','B':'#3d5a8a','Y':'#f5c84a','D':'#5a3b24','G':'#6a6d77','g':'#9aa0aa'}
    for r,row in enumerate(rows):
        for c,ch in enumerate(row): box((.29,.06,.29),(-1.885+c*.29,-.16,1.305-r*.29),emit(cm[ch],.55) ,E,.01,wob=0)
    return E
def G_(S):
    S(world='#120a24',ws=.3); Gh=void(2); ph=pixphoto((-1.15,3.2,4.0),1.0,.35)
    D=dad((1.25,.4,.1),-1.15,'shock',arms={'R':[(-.85,-.45,2.1),(-.4,-.85,2.9)],'L':[(.8,-.2,1.5),(.65,-.3,1.0)]})
    mg=empty((0,0,0),D['handR']); bpy.ops.mesh.primitive_torus_add(major_radius=.32,minor_radius=.05); o=bpy.context.object; o.parent=mg; o.location=(0,-.1,-.6); o.rotation_euler=(pi/2,0,0); o.data.materials.append(gloss('#2a2420',.3))
    ball(.3,(0,-.1,-.6),gloss('#cfefff',.02),mg,(1,.15,1),wob=0); tube([(0,-.1,-.28),(0,-.1,0),(0,-.1,.2)],.06,clay('#5a3b24',.5,.5,0),mg)
    voidlights(1,((1.6,-1.5,3.4),(-1.15,3.2,4.0),700)); light('AREA',(2,-4,4),300,'#ffe6c8',2,(1.2,.4,3))
    C=cam((.6,-6.6,3.4),(.4,2,3.8),36,(1.1,.3,3.3),3); a=ST['G']; ib=L("Inside a blurry photo.")
    def p(t):
        u=t-a; lean=e(t,ib-.2,ib+.4); D['root'].location=(1.25-.25*lean,.4+.2*lean,.1); D['root'].rotation_euler=(.12*lean,0,-1.15); D['head'].rotation_euler=(.05+jit(t,1),0,.55-.1*lean); look(D,-.7,.3); brows(D,.03,.25*lean); blink(D,bl(t,a+.6))
        D['armR'].rotation_euler=(.06*math.sin(u*2),0,0)
        for i,g in enumerate(Gh): boo(g,t,i)
        x=frac('G',t); cset(C,(.6+.2*x,-6.6+1.2*x,3.4),(.4,2,3.8),focus=(1.1,.3,3.3))
    return p
def H_(S):
    S(world='#120a24',ws=.3); Gh=void(3)
    K=kid((0,0,.1),.15,'sad',arms={'L':[(.8,-.3,1.8),(1.05,-.45,2.45)]}); M=mum((1.75,.55,.1),-.35,'sad')
    voidlights(.8,((.2,-1.8,.6),(0,0,2.0),900)); light('AREA',(-2,-3,3),200,'#ffe0c0',2,(0,0,1.8))
    C=cam((-.25,-4.6,1.95),(.15,2,2.0),40,(0,-.3,2.0),1.6); a=ST['H']; ta=L("Is it toast again?")
    def p(t):
        u=t-a; tg=math.sin(u*9)*(t<ta); K['armL'].rotation_euler=(.12*tg,0,0); K['head'].rotation_euler=(.08+jit(t,1),0,-.35*(1-e(t,ta-.1,ta+.2))+.2*e(t,ta-.1,ta+.2)); look(K,.8*(1-e(t,ta-.1,ta+.2)),.2); brows(K,.06,.25); talk(K,flap(t,"Is it toast again?")*.7); blink(K,bl(t,a+.4,ta+.9))
        M['head'].rotation_euler=(.25*e(t,ta+.2,ta+.5),0,.25); look(M,-.4,-.6*e(t,ta+.2,ta+.5)); brows(M,.03,.3*e(t,ta+.2,ta+.5))
        for i,g in enumerate(Gh): boo(g,t,i)
        x=frac('H',t); cset(C,(-.25,-4.6+.6*x,1.95),(.15,2,2.0),focus=(0,-.3,2.0))
    return p
def I_(S):
    S(world='#fff0e0',ws=.35); R=chippy(.8)
    Mo=maureen((.9,.5,.1),0,'sad',arms={'L':[(.85,-.2,1.6),(1.05,.1,1.75)]}); bkx=R['baskets'][0]
    tw=empty((0,0,-9)); [tube([(.45*math.cos(a+q)*math.cos(b),.45*math.sin(a+q),.45*math.cos(a+q)*math.sin(b)) for q in (0,.9,1.8,2.7,3.6)],.03,clay('#b98d4f',.8,.6,.02),tw) for a,b in [(i*2.4,i*1.3) for i in range(16)]]
    for x in (-3.0,-1.5,0,1.5): lathe([(0,0),(.35,0),(.06,.05),(.06,1.2),(.4,1.25),(.42,1.38),(0,1.4)],clay('#c4322c' if x!=0 else '#2f5fb0',.5,.5,0),None,(x,-2.5,0),seg=24)
    light('AREA',(-3.5,-7,6),500,'#fff0d8',3,(0,0,2.4)); light('AREA',(3.5,-2,5.6),220,'#ffd9a0',1.5,(1,0,3))
    C=cam((.1,-9.8,3.0),(.1,0,2.75),38,(.9,0,2.8),2.8); a=ST['I']; ch=L("Down the road, Maureen fried chips for nobody.")
    def p(t):
        u=t-a; sh=math.sin(u*10); bkx.location.z=1.6+.06*sh; bkx.rotation_euler=(.04*sh,0,0)
        Mo['head'].rotation_euler=(.12+jit(t,1),0,-.15*math.sin(u*1.1)); look(Mo,-.5*math.sin(u*1.1),-.3); brows(Mo,.04,.2); blink(Mo,bl(t,a+.8,a+2.3)); Mo['armL'].rotation_euler=(.06*sh,0,0)
        tx=5.5-(t-a)*3.2; tw.location=(tx,-2.0,.45+.35*abs(math.sin(tx*1.6))); tw.rotation_euler=(0,tx*2,0)
        x=frac('I',t); cset(C,(.1+.3*x,-9.8+1.2*x,3.0),(.1+.2*x,0,2.8),focus=(.9,0,2.8))
    return p
def J_(S):
    S(world='#1a1420',ws=.25)
    box((14,.3,9),(0,2.6,4.5),clay('#4a5a6a',.8,.6,0),None,.02,wob=0); box((14,16,.2),(0,-5,-.1),clay('#6a5a4a',.45,.6,0),None,.01,wob=0)
    for i in range(9): box((1.5,.12,9),(-6+i*1.5,2.42,4.5),clay('#52627a' if i%2 else '#4a5a6a',.8,.6,0),None,.02,wob=.01)
    box((1.4,.12,1.0),(2.6,2.4,4.6),clay('#c49a64',.5,.5,0),None,.04); T3('STAFF ONLY',.16,(2.6,2.3,4.6),'#20242a',None,em=.05)
    dk=empty((-1.0,.6,0)); box((3.0,1.5,.12),(0,0,1.5),clay('#7a4a2c',.5,.6,0),dk,.05); [box((.14,.14,1.45),(x,y,.72),clay('#5a3a22',.5,.6,0),dk,.04) for x in (-1.35,1.35) for y in (-.6,.6)]
    bg=clay('#d9cfb2',.6,.5,.03); box((1.7,1.3,1.4),(-.3,.15,2.28),bg,dk,.18); box((1.36,.1,1.04),(-.3,-.52,2.3),clay('#bfb495',.6,.5,.03),dk,.06)
    crt=empty((-.3,-.6,2.3),dk); site=empty((0,0,0),crt); box((1.14,.02,.84),(0,0,0),emit('#1a0e5a',1.4),site,.05,wob=0); TC("Maureen's",.17,(0,-.03,.22),'#ffe14a',site,em=1.6); box((1.14,.01,.11),(0,-.02,.02),emit('#ff2fb0',1.4),site,.01,wob=0); box((.5,.01,.15),(-.22,-.025,-.22),emit('#3d63d6',1.4),site,.01,wob=0); T3("0000006",.09,(.25,-.03,-.22),'#3bff6a',site,em=2)
    dead=box((1.14,.015,.84),(0,.005,0),gloss('#101214',.15),crt,.05,wob=0)
    line=box((1.14,.03,.025),(0,-.04,0),emit('#ffffff',8),crt,.005,wob=0)
    box((.6,1.3,1.5),(1.05,.15,2.3),bg,dk,.08); ball(.05,(1.05,-.52,2.6),emit('#3bff6a',4),dk,wob=0)
    sk=empty((2.4,2.42,1.0)); box((.7,.1,.7),(0,0,0),clay('#f2f2f2',.5,.4,0),sk,.08); [box((.06,.04,.16),(x,-.06,.05),clay('#2a2a2a',.5,.4,0),sk,.01,wob=0) for x in (-.12,.12)]
    pl=empty((2.4,2.22,1.0)); box((.36,.34,.36),(0,0,0),clay('#f2f2f2',.5,.4,0),pl,.06)
    cu=bpy.data.curves.new('rope','CURVE'); cu.dimensions='3D'; cu.bevel_depth=.06; cu.bevel_resolution=4; cu.use_fill_caps=True; sp_=cu.splines.new('POLY'); sp_.points.add(23); cu.materials.append(clay('#2a2a2a',.5,.4,0)); cb=bpy.data.objects.new('rope',cu); bpy.context.collection.objects.link(cb)
    Mo=maureen((1.0,-.3,.1),-.3,'smug',arms={'L':[(.8,-.15,1.6),(.95,-.35,1.25)],'R':[(-.8,-.2,1.5),(-.6,-.3,1.0)]})
    gh=ghost((-1.3,0,2.3),.3,None)
    spk=[ball(.05,(0,0,-9),emit(['#ffe14a','#ffffff','#ff8a1c'][i%3],12),None,wob=0,seg=8) for i in range(16)]
    light('AREA',(4,-3,6),700,'#ffb870',2.5,(1,.5,2.6)); light('AREA',(-4,-6,5),300,'#8f9fff',3,(0,0,2.6)); rim=light('AREA',(2,4,5),400,'#ff9a5a',2,(1,0,3)); scl=light('AREA',(-1.3,-1.6,2.4),140,'#9f8fff',1.2,(-1.3,.5,2.3))
    C=cam((.85,-8.4,3.0),(.85,.8,2.6),38,(.8,0,2.7),2.6); a=ST['J']; yk=a+(nxt('J')-a)*.42
    def p(t):
        u=t-a; gr=e(t,a+.15,yk-.15); pul=e(t,yk-.12,yk+.1)
        Mo['armL'].rotation_euler=(.25*pul,-1.15*pul-.15*gr,0); Mo['root'].rotation_euler=(.05*gr-.1*pul,.08*pul,-.3); Mo['root'].location.x=1.0-.2*pul
        Mo['head'].rotation_euler=(-.05+jit(t,1),0,.35*(1-gr)+.1); look(Mo,.6*(1-gr)-.3*pul,.1); brows(Mo,.04,.25*gr*(1-pul)); talk(Mo,.4*pul)
        bpy.context.view_layer.update(); hw=Mo['handL'].matrix_world.translation.copy()
        pp=V((2.4,2.22,1.0)).lerp(hw+V((.45,.25,-.35)),pul)+V((0,0,.5*math.sin(pi*pul))); pl.location=pp; pl.rotation_euler=(0,0,1.4*pul)
        a0=V((.3,1.4,1.55)); a1=V((.8,1.3,.08)); kk=[a0,a1,hw,pp]
        for j in range(24):
            q=j/23*3; i0=min(2,int(q)); f=q-i0; P0=kk[max(0,i0-1)]; P1=kk[i0]; P2=kk[i0+1]; P3=kk[min(3,i0+2)]
            v=.5*((2*P1)+(-P0+P2)*f+(2*P0-5*P1+4*P2-P3)*f*f+(-P0+3*P1-3*P2+P3)*f**3); sp_.points[j].co=(v.x,v.y,v.z,1)
        off=t>yk; site.scale=(1,1,1) if not off else (.001,)*3; c=min(1,max(0,(t-yk)/.3)); line.scale=(max(.001,1-c),1,max(.2,1-c)) if off and c<1 else (.001,)*3
        scl.data.energy=140 if not off else 0
        for i,sp in enumerate(spk):
            c2=t-yk
            if c2<0 or c2>.6: sp.location=(0,0,-9); continue
            an=i*2.39; sp.location=(2.4+1.4*math.cos(an)*c2,2.2-1.0*c2,1.0+1.3*math.sin(an)*c2-2*c2*c2)
        g=e(t,yk+.05,yk+.8); gh['root'].location=(-1.3-4.5*g,-.4-1.0*g,2.3+2.2*g); gh['root'].scale=(.3*(1+g),)*3 if t>yk else (.001,)*3
        x=frac('J',t); cset(C,(.85,-8.4+.8*x,3.0),(.85,.8,2.6),focus=(.8,0,2.7))
    return p
def site_new(ph):
    G=empty((0,-.16,0),ph); box((1.98,.05,.6),(0,.02,1.7),emit('#1c2a5a',.6),G,.1,wob=0); T3("MAUREEN'S",.26,(0,-.05,1.76),'#ffd34a',G,em=1.2); T3('FISH BAR',.16,(0,-.05,1.5),'#ffffff',G,em=1.2)
    T3('Fish and chips',.22,(0,-.05,1.05),'#20242a',G,em=.08); cn=chips_cone((0,-.25,-.62),G,.9,(0,0,0))
    B=empty((0,-.05,-1.05),G); box((1.6,.1,.6),(0,0,0),emit('#1AA6A0',.9),B,.2,wob=0); T3('ORDER NOW',.26,(0,-.07,0),'#ffffff',B,em=1.2)
    T3('Collection or delivery',.15,(0,-.05,-1.6),'#5a6068',G,em=.08); return G,B
def K_(S):
    S(world='#0f4a4a',ws=.6); box((40,.3,30),(0,4,8),clay('#1aa6a0',.8,.6,0),None,.01,wob=0); ph=phone(None,(.35,0,2.6),(-.05,0,0),1.1); G,B=site_new(ph)
    Mo=maureen((-1.75,-.9,.75),.3,'happy',s=.55,arms={'L':[(.85,-.3,2.0),(1.05,-.4,2.6)]})
    rays=[box((.06,.04,.5),(0,0,-9),emit('#fff6c8',2.5),None,.02,wob=0) for i in range(10)]
    light('AREA',(-3.5,-6,6),560,'#fff0d8',3,(0,0,3)); light('AREA',(4,1,6),420,'#ffb870',2,(0,0,3)); C=cam((0,-9.6,3),(0,0,3.2),40,(0,-.3,3),3); a=ST['K']; op=L("One page. One big order button.")
    bt=op+(Z("One page. One big order button.")-op)*.55
    def p(t):
        x=frac('K',t); g=pop(t,a+.2,.4) if t>a+.2 else .001; G.scale=(max(.001,g),)*3
        q=pop(t,bt,.45) if t>bt else .001; B.scale=(max(.001,q)*(1+.12*max(0,math.sin((t-bt)*6))*(t>bt+.45)),)*3
        for i,r in enumerate(rays):
            an=i*pi/5; c=(t-bt-.2)
            if c<0: r.location=(0,0,-9); continue
            rr=1.35+.12*math.sin(t*6); r.location=(.35+rr*1.25*math.cos(an),-.6,2.6-1.15+rr*.75*math.sin(an)); r.rotation_euler=(0,-an+pi/2,0)
        Mo['root'].location=(-1.75,-.9,.75+.08*abs(math.sin(t*6))); Mo['armL'].rotation_euler=(0,.15*math.sin(t*7),0); talk(Mo,.5*(t>a+.3)); Mo['head'].rotation_euler=(0,.06*math.sin(t*5),-.25)
        cset(C,(0,-9.6+.6*x,3.0),(0,0,3.2),focus=(0,-.3,3))
    return p
def Lx(S):
    S(world='#120a24',ws=.3); Gh=void(3)
    dr=empty((0,9,0)); box((3.0,.3,4.6),(0,0,2.3),emit('#e8fffd',8),dr,.1,wob=0); [box((.3,.5,5.0),(x,0,2.5),clay('#1aa6a0',.5,.4,0),dr,.08) for x in (-1.65,1.65)]; box((3.6,.5,.35),(0,0,4.95),clay('#1aa6a0',.5,.4,0),dr,.08)
    sg=empty((0,-.1,5.9),dr); box((2.8,.2,.8),(0,0,0),emit('#1AA6A0',1.2),sg,.2,wob=0); T3('ORDER NOW',.4,(0,-.15,0),'#ffffff',sg,em=1.4)
    dl=light('AREA',(0,8.4,2.4),0,'#d8fffb',3,(0,0,2),sy=4.4); dl.data.shape='RECTANGLE'
    FM=[dad((-.2,1.2,.1),pi,'happy'),mum((-1.3,1.6,.1),pi,'happy'),kid((.9,1.0,.1),pi,'happy')]
    clk=empty((0,0,0)); lathe([(0,0),(.9,0),(.95,.15),(0,.15)],emit('#fbf8f1',.9),clk,(0,0,0)).rotation_euler=(pi/2,0,0); T3('10s',.55,(0,-.25,0),'#1aa6a0',clk,ext=.05,em=.5)
    lathe([(.9,0),(1.0,.0),(1.0,.25),(.9,.25)],clay('#1aa6a0',.5,.4,0),clk,(0,.12,0)).rotation_euler=(pi/2,0,0); ball(.15,(0,0,1.1),clay('#1aa6a0',.5,.4,0),clk)
    voidlights(.8); C=cam((.3,-9.8,3.0),(0,6,3.2),36,(0,2,2.6),4); a=ST['Lx']; op=a+.25; go=a+.5
    def p(t):
        o=e(t,op-.1,op+.3); dr.scale=(max(.001,o),1,1); dl.data.energy=1500*o
        for i,P in enumerate(FM):
            r=e(t,go+.1*i,go+1.3+.1*i); P['root'].location.y=[1.2,1.6,1.0][i]+7.2*r; P['root'].location.x=[-.2,-1.3,.9][i]*(1-r*.8); walk(P,t*1.7,i,1 if 0<r<1 else 0,9)
            P['root'].scale=(max(.001,1-e(r,.85,1.0))*(.62 if i==2 else 1),)*3
        for i,g in enumerate(Gh): boo(g,t,i,1.5); g['root'].rotation_euler[1]=.4*e(t,go+.6,go+1.2)*(1 if i%2 else -1)
        c=pop(t,go+1.05,.35) if t>go+1.05 else .001; clk.scale=(max(.001,c)*1.0,)*3; clk.location=(-1.5,1.0,2.0); clk.rotation_euler=(-.2,0,.15)
        x=frac('Lx',t); cset(C,(.3,-9.8+1.0*x,3.0),(0,6,3.2),focus=(0,2,2.6))
    return p
def M_(S):
    S(world='#2a2030',ws=.4); R=lounge(False); lp=laptop((-1.5,-.95,1.57),pi+.3,ang=-(pi/2-.04),site=False,on=False)
    D,M,K=family_table(('happy','happy','happy'),ma={'L':[(.8,-.4,1.6),(.45,-.9,1.95)]},ka={'L':[(.8,-.4,1.6),(.45,-.9,1.95)]})
    cs=[chips_cone((.45,-1.0,1.95),None,.6,(.1,0,0)),chips_cone((.45,-1.0,1.95),None,.75,(.1,0,0))]
    for c,P in zip(cs,(M,K)): c.parent=P['root']
    for x in (-.2,.55): chips_cone((x,-1.15,1.57),None,.65)
    sm=steam(8); light('AREA',(-4,-6,6),600,'#ffe6c8',3,(0,1,3)); light('AREA',(4.6,1.5,5),300,'#ffd59a',2,(0,1,3)); light('AREA',(0,4,5),200,'#ffcf9a',3,(0,1,3))
    C=cam((.1,-7.4,3.4),(0,1,2.95),38,(0,.9,3.0),2.6); a=ST['M']
    def p(t):
        u=t-a; steam_at(sm,t,[(-.2,-1.15,2.3),(.55,-1.15,2.3),(.45,.15,2.8),(-.95,.4,2.8)])
        for i,P in enumerate((D,M,K)):
            ch=max(0,math.sin(u*7+i*1.3)); P['head'].rotation_euler=(.05+.06*ch,0,[0,.15,-.15][i]); talk(P,.5*ch); P['root'].location.z=.06*abs(math.sin(u*4+i)); blink(P,bl(t,a+.5+i*.4)); look(P,[0,.3,-.3][i],0)
        x=frac('M',t); cset(C,(.1,-7.4+.8*x,3.4),(0,1,2.95),focus=(0,.9,3.0))
    return p
def N_(S):
    S(world='#0c1430',ws=.5); R=lounge(); lp=laptop((-1.0,-1.1,1.57),pi+.3,ang=-(pi/2-.04),site=False,on=True)
    D,M,K=family_table(('shock','shock','shock'),ma={'L':[(.8,-.4,1.6),(.45,-.9,1.95)]},ka={'L':[(.8,-.4,1.6),(.45,-.9,1.95)]})
    cs=[chips_cone((.45,-1.0,1.95),None,.6,(.1,0,0))]
    for c,P in zip(cs,(M,)): c.parent=P['root']
    kc=chips_cone((.45,-1.0,1.95),None,.75,(.1,0,0)); kc.parent=K['root']
    for x in (-.2,.55): chips_cone((x,-1.15,1.57),None,.65)
    sc,fl=nightlights(0); sc.location=(-.8,-.6,2.3); sc.rotation_euler=(V((0,1.2,3.0))-V((-.8,-.6,2.3))).to_track_quat('-Z','Y').to_euler()
    cols=['#ff2fb0','#3bff6a','#ffe14a','#2ad3ff','#ff2fb0','#ffe14a']; NT=[note(None,c) for c in cols]
    C=cam((.8,-7.0,3.3),(.2,.8,2.8),38,(0,.9,3.0),2.2); a=ST['N']; op=a+.25; pl=L("But the music is still playing.")
    def p(t):
        rainfall(R,t); o=e(t,op,op+1.1); lp['hinge'].rotation_euler=((pi/2-.04)-(pi/2-.04+.3)*o,0,0); sc.data.energy=25+200*o*(1+.25*math.sin(t*14))
        for i,n in enumerate(NT):
            c=((t-op-.6)*.5+i/len(NT))%1 if t>op+.6 else -1
            if c<0: n.location=(0,0,-9); continue
            q=i*1.1+c*3; n.location=(-1.0+1.2*c*math.cos(q),-1.0-.6*c,2.4+2.6*c); n.rotation_euler=(0,.4*math.sin(c*8+i),0); n.scale=(min(1,c*6),)*3
        tn=e(t,op+.5,op+1.4)
        for i,P in enumerate((D,M,K)):
            P['head'].rotation_euler=(.05,0,[.45,.75,.35][i]*tn+jit(t,i,.01)); look(P,.9*tn,-.3*tn); brows(P,.1*tn); blink(P,False)
        kc.location=(.45,-1.0-.3*e(t,op+1.2,op+1.5),1.95-.6*e(t,op+1.2,op+1.5))
        fl.data.energy=4800 if (nxt('N')-.45<=t<nxt('N')-.33) else 0
        x=frac('N',t); cset(C,(.8,-7.0+1.0*x,3.3),(.2,.8,2.8),focus=(0,.9,3.0))
    return p
def O_(S):
    S(world='#0e2f36',ws=.5); box((40,40,.2),(0,0,-.1),clay('#0f4a4a',.6,.6,0),None,.01,wob=0); box((40,.3,30),(0,7,10),clay('#0c3a3d',.8,.6,0),None,.01,wob=0)
    Mo=maureen((-1.55,.4,0),.2,'happy',arms={'R':[(-.85,-.05,1.45),(-.72,-.2,1.0)],'L':[(.8,-.4,1.6),(.45,-.9,1.95)]}); chips_cone((.45,-1.0,1.95),Mo['root'],.7,(.1,0,0))
    D=dad((.25,.9,0),-.05,'happy',arms={'L':[(.8,-.4,1.6),(.45,-.9,1.95)]}); chips_cone((.45,-1.0,1.95),D['root'],.7,(.1,0,0)); M=mum((1.75,.5,0),-.25,'happy'); K=kid((.95,-.6,0),-.1,'happy',arms={'L':[(.8,-.35,2.0),(.6,-.5,2.7)]})
    gh=ghost((2.9,2.2,1.4),.55,None,mood='smile'); gc=chips_cone((.62,-.35,1.45),gh['root'],.5,(0,-.4,0))
    light('AREA',(-3.5,-7,6),900,'#ffe6c8',3,(0,0,2)); light('AREA',(4,3,6),750,'#45D9D1',2,(0,0,2.6)); light('AREA',(-4.5,3,5),260,'#ffb870',2,(0,0,2.6)); C=cam((.1,-10.4,2.3),(.1,0,1.75),38,(0,-.2,2.6),4)
    def p(t):
        u=t-ST['O']; dc=math.exp(-u*.5)
        for i,P in enumerate((Mo,D,M,K)): P['root'].location.z=.12*abs(math.sin(u*5.2+i*.8))*dc; P['head'].rotation_euler=(0,.07*math.sin(u*4+i),0); blink(P,bl(u,1.0+i*.5,3.2+i*.3))
        talk(D,.5*max(0,math.sin(u*7))); boo(gh,t,0,.5); gh['root'].location.x=2.9-.35*e(t,ST['O']+.6,ST['O']+1.0)
    return p
HF.SH=SH; HF.END=END; HF.FN=dict(A=A,B=B_,C=C_,D=D_,E=E_,F=F_,G=G_,H=H_,I=I_,J=J_,K=K_,Lx=Lx,M=M_,N=N_,O=O_)
if __name__=='__main__':
    m=sys.argv[1]; W=int(sys.argv[2]); spp=int(sys.argv[3]); out=os.path.abspath(sys.argv[4]); os.makedirs(out,exist_ok=True); NF=int(round(END*FPS))
    if m=='stills': HF.run([(int(round(float(x)*FPS)),round(float(x)*FPS)/FPS) for x in sys.argv[5].split(',')],W,spp,out+'/%04d.jpg')
    else:
        a,b=[int(x) for x in m.split('/')]; q=[(i,i/FPS) for i in range(NF)]; HF.run(q[NF*a//b:NF*(a+1)//b],W,spp,out+'/%04d.jpg')
