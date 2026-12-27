import sys,os,json,math,random
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(HERE,'..','clay-hassan'))
import film as HF, claylib as CL
from film import *
FB=HF.FB; HERE=os.path.dirname(os.path.abspath(__file__))
TL={o[0]:o[1:] for o in json.load(open(HERE+'/timing.json'))['lines']}; HF.TL=TL
def L(x): return TL[x][0]
def Z(x): return TL[x][1]
BL=[("A",None),("B","To attract a customer, he performs his display."),("C","First, the flour cloud."),("D","But the customer does not look up."),("E","Heads lowered, the herd grazes on its phones."),("F","Now, a desperate move."),("G","His only regular? A pigeon."),
 ("H","Then his daughter steps in."),("I","A small ad."),("J","The herd searches."),("K","And the herd turns. As one."),("Lx","Nature has never seen a queue like it."),("M","And the pigeon? It can't get in."),("O","Are your customers looking down too?")]
SH=[(n,0 if k is None else math.floor((L(k)-.12)*FPS)/FPS) for n,k in BL]; ST=dict(SH)
END=math.ceil((Z("and I'll DM you how to get started.")+1.0)*FPS)/FPS
def nxt(n): i=[a for a,_ in SH].index(n); return SH[i+1][1] if i+1<len(SH) else END
def frac(n,t): return (t-ST[n])/(nxt(n)-ST[n])
# ---------------------------------------------------------------- people
DSKIN='#b07850'
def doug(loc,rotz=0,mood='happy',costume=False,**k):
    P=person(loc,rotz=rotz,skin=DSKIN,top='#f6f1e6',apron='#d9a441',hair='short',haircol='#2c1a14',tache='#2c1a14',mood=mood,legs='#3a3f4a',fat=1.05,**k)
    H=P['head']; w=clay('#fbf8f1',.6,.5,.12)
    lathe([(.6,.95),(.64,1.05),(.64,1.32),(.6,1.36)],w,H,(0,.05,0)); ball(.8,(0,.05,1.62),w,H,(1,1,.62),wob=.05)
    for i in range(6): a=i*pi/3; ball(.3,(.55*math.cos(a),.05+.55*math.sin(a),1.62),w,H,wob=.04,seg=20)
    ball(.09,(.36,-.55,.38),clay('#fbf8f1',.9,.6,.1),H,(1,.3,.6),wob=.02,seg=12)    # flour on his cheek
    if costume:
        cr=clay('#d9963a',.45,.6,.12,1.2); dk=clay('#a8642a',.5,.6,.08); R=P['root']; C=empty((0,0,0),R)
        for x,z,r,sz in ((0,1.5,.95,1.15),(-.95,1.3,.68,1),(.95,1.3,.68,1),(-1.6,.95,.45,1),(1.6,.95,.45,1),(-1.95,.55,.26,1),(1.95,.55,.26,1)):
            ball(r,(x,-.05,z),cr,C,(1,.85,sz),wob=.03)
        for x,z,r in ((-.5,1.42,.92),(.5,1.42,.92),(-1.3,1.12,.6),(1.3,1.12,.6)):
            bpy.ops.mesh.primitive_torus_add(major_radius=r*.72,minor_radius=.045); o=bpy.context.object; o.parent=C; o.location=(x,-.05,z); o.rotation_euler=(0,pi/2-.2*(1 if x>0 else -1),0); o.scale=(1,.85,1.1); o.data.materials.append(dk)
            for p in o.data.polygons: p.use_smooth=True
        for g in ('armL','armR'): P[g].scale=(.001,.001,.001)
        P['cost']=C
    return P
def daughter(loc,rotz=0,mood='smug',**k):
    P=person(loc,rotz=rotz,skin=DSKIN,top='#7d4fb0',hair='short',long=True,haircol='#2c1a14',hat='beanie',mood=mood,legs='#2c3550',fat=.9,**k)
    for sx in (-1,1): ball(.05,(sx*.67,-.06,.38),gloss('#c9ccd2',.2),P['head'],wob=0,seg=12)
    return P
HERD=[dict(skin='#f1c9a5',top='#2f9c74',hair='quiff',haircol='#e0b04a'),dict(skin='#7a4a30',top='#e2902c',hair='curly',haircol='#1d1512'),dict(skin='#e8b48f',top='#d6456b',hair='short',long=True,haircol='#8a4a2c'),
      dict(skin='#c98b5e',top='#2f7fd0',hat='beanie',haircol='#1d1512',beard='#1d1512'),dict(skin='#f1c9a5',top='#7d8088',hair='short',haircol='#d9d6dc',glasses=True,bun=True),dict(skin='#9c6844',top='#e8c33c',hair='short',haircol='#141010')]
PH_ARMS={'L':[(.62,-.35,1.5),(.3,-.75,1.78)],'R':[(-.62,-.35,1.5),(-.25,-.78,1.72)]}
def walker(i,loc,rotz=0,mood='happy',phone=True,**k):
    q=dict(HERD[i%6]); q.update(k)
    if phone: q.setdefault('arms',PH_ARMS)
    P=person(loc,rotz=rotz,mood=mood,legs=['#3a3f4a','#2c3550','#5a4636'][i%3],**q)
    if phone:
        h=P['handL']; box((.26,.05,.46),(0,-.13,-.34),gloss('#111318',.2),h,.04,wob=0); P['scr']=box((.22,.01,.4),(0,-.158,-.34),emit('#9fd8ff',3),h,.01,wob=0)
    return P
def walk(P,t,ph=0,k=1,bow=.38):
    s=math.sin(t*7+ph); P['legL'].rotation_euler=(.35*s*k,0,0); P['legR'].rotation_euler=(-.35*s*k,0,0); P['root'].location.z=.1+.05*abs(math.sin(t*7+ph))*k
    P['head'].rotation_euler=(bow,0,0); look(P,0,-.9)
def pigeon(loc,rotz=0,s=1,par=None):
    E=empty(loc,par,rot=(0,0,rotz),s=s); R={'root':E}; g=clay('#8f95a2',.55,.5,.05); d=clay('#5e6472',.55,.5,.05)
    ball(.36,(0,.05,.55),g,E,(.9,1.35,.85),wob=.02); B=empty((0,.55,.55),E); ball(.25,(0,0,0),d,B,(.9,1.6,.5),rot=(.35,0,0),wob=.02)
    for sx in (-1,1): ball(.2,(sx*.3,.1,.62),d,E,(.35,1.1,.6),rot=(.1,0,sx*.15),wob=.02)
    ball(.2,(0,-.28,.82),clay('#5a8a7a',.35,.4,.05,1,.6,.3),E,(1,.9,1),wob=.01)
    H=empty((0,-.35,1.0),E); R['head']=H; ball(.19,(0,0,0),clay('#6c7280',.55,.5,.05),H,wob=.01)
    lathe([(0,0),(.055,.0),(.02,.18),(0,.2)],clay('#e8d6bf',.5,.3,.1),H,(0,-.16,-.02)).rotation_euler=(pi/2,0,0)
    for sx in (-1,1): ball(.05,(sx*.11,-.12,.05),clay('#e07b2a',.4,.2,0),H,(.6,1,1),wob=0,seg=12); ball(.025,(sx*.125,-.15,.05),gloss('#0c0a0a',.1),H,wob=0,seg=8)
    for sx in (-1,1):
        for j in range(3): tube([(sx*.12,0,.25),(sx*.12,-.05,.08),(sx*.12+(j-1)*.07,-.18,.02)],.022,clay('#e0607e',.5,.3,.05),E)
    return R
def bush(loc,s=1):
    E=empty(loc,s=s)
    for k in range(7): ball(.35+.1*(k%3),(.45*math.cos(k*2.1),.25*math.sin(k*1.7),.25*(k%3)),clay(['#4f8f3e','#5da04c','#3f7a34'][k%3],.85,1,.03),E,wob=.06,seg=20)
    return E
def grass(x0,x1,y,n=40,h=.5):
    for i in range(n): x=x0+(x1-x0)*i/n+random.uniform(-.05,.05); tube([(x,y,0),(x+random.uniform(-.1,.1),y,h*.5),(x+random.uniform(-.2,.2),y-.05,h*random.uniform(.7,1.2))],.035,clay(['#4f8f3e','#5da04c','#6fb35a'][i%3],.8,.8,.05),None,res=3)
# ---------------------------------------------------------------- props
def T3(x,sz,loc,col,par,ext=.006,em=None,**k):
    o=text(x,sz,loc,emit(col,em if em is not None else (.25 if col!='#ffffff' else 1.0)),par,font=FB,ext=ext,bev=0,**k); o.data.space_character=1.07; return o
def phone(par,loc,rot=(0,0,0),s=1,scr='#eef3f6',se=.55):
    p=empty(loc,par,rot=rot,s=s); box((2.2,.22,4.3),(0,0,0),gloss('#15171d',.2),p,.2,wob=0); box((1.98,.04,4.0),(0,-.11,0),emit(scr,se),p,.12,wob=0); return p
def held(P,k,hd,off,f=1.0):
    p0=((-1 if k=='R' else 1)*.42*f,0,1.98); return P['arm'+k],tuple(h+o-q for h,o,q in zip(hd,off,p0))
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
def bun(loc=(0,0,-9),s=1): return ball(.2*s,loc,clay('#c98a3e',.45,.6,.1),None,(1,1,.75),wob=.03,seg=20)
def board(loc,rotz=0):
    E=empty(loc,rot=(0,0,rotz));
    for sy in (-1,1): box((1.2,.06,1.6),(0,sy*.25,.8),clay('#2a2b33',.6,.5,0),E,.04,rot=(sy*.16,0,0))
    T3('FRESH',.24,(0,-.36,1.15),'#ffffff',E,rot=(pi/2-.16,0,0)); T3('BREAD',.24,(0,-.32,.85),'#f2c14e',E,em=.6,rot=(pi/2-.16,0,0)); return E
# ---------------------------------------------------------------- sets
DAWN=dict(world='#ffd2b8',ws=.7)
def bakery(glow=0):
    K,B=store((0,11.2,0),0,"DOUG'S BAKES",'#7a3f2a','#f2c14e',None,['#e8d6bf','#dcc7ad','#f0e0c8'],True,sg=.8,glow=glow)
    for i in range(14): ball(.22+.05*(i%3),(-3.2+i*.5,11.6,1.0+.25*(i%2)),clay(['#c98a3e','#b5752e','#e0a85a'][i%3],.45,.6,.1),None,(1.3,1,.7),wob=.03,seg=20)
    box((7.2,.8,.12),(0,11.6,.78),clay('#b77c4c',.5,.4,0),None,.03); board((2.6,9.3,0),.3)
    return K,B
def street():
    ground(); clouds(); blocks(True); daylight(0,-1,.9)
# ---------------------------------------------------------------- shots
def A(S):
    S(**DAWN); street(); bakery(); d=doug((0,9.6,.1),0,'sad',arms={'R':[(-.8,-.3,2.2),(-.6,-.2,3.1)],'L':[(.8,-.4,1.5),(.6,-.6,1.2)]})
    bush((-1.05,0,1.3),.9); bush((1.15,.3,1.2),.8); bg=empty((0,0,-9)); box((.4,.3,.5),(0,0,.25),clay('#d9b98a',.8,.8,0),bg,.04)
    light('AREA',(-4,2,6),600,'#ffd9b8',3,(0,9.6,2.6)); light('AREA',(4,4,4),300,'#ffe9cf',3,(0,9.6,2.6))
    C=cam((.5,-2.5,2.7),(0,9.6,2.7),50,(0,9.4,3.0),2.0); a2=L("And still, not one customer.")
    def p(t):
        yw=1-e(t,1.2,1.6); talk(d,1.2*yw); d['head'].rotation_euler=(-.25*yw+jit(t,1),0,.05*math.sin(t*2)); d['armR'].rotation_euler=(-.3*yw,0,0); blink(d,yw>.5 or bl(t,2.2)); brows(d,.05*yw)
        g=e(t,a2,a2+.3); look(d,-.5*g,0); d['head'].rotation_euler[2]=.05*math.sin(t*2)-.35*g+.7*e(t,a2+.6,a2+1.0); d['root'].scale=(1,1,1-.03*g)
        bg.location=(-3.5+2.2*t,7.6,.05+.25*abs(math.sin(t*5))); bg.rotation_euler=(t*3,t*2,t)
        x=t/max(.1,nxt('A')); cset(C,(.5-.2*x,-2.5+.8*x,2.7),(0,9.6,2.75),focus=(0,9.4,3.0))
    return p
def B_(S):
    S(**DAWN); street(); bakery(); d=doug((0,8.4,.1),0,'smug',arms={'R':[(-1.05,-.2,2.1),(-1.7,-.25,2.6)],'L':[(1.05,-.2,2.1),(1.7,-.25,2.6)]})
    bush((-1.4,2.6,.2),1.0); light('AREA',(-4,2,6),600,'#ffd9b8',3,(0,8.4,2.6)); light('AREA',(4,4,4),300,'#ffe9cf',3,(0,8.4,2.6))
    C=cam((.3,.2,2.9),(0,8.4,3.0),45,(0,8.2,3.0),2.2); a=ST['B']
    def p(t):
        u=t-a; f=math.sin(u*9); d['armL'].rotation_euler=(0,.35*f,0); d['armR'].rotation_euler=(0,-.35*f,0); ch=e(t,a+.2,a+.6); d['root'].scale=(1+.1*ch,1+.05*ch,1+.03*ch)
        d['root'].location.z=.1+.18*abs(math.sin(u*4.5)); d['head'].rotation_euler=(-.15*ch,0,.15*math.sin(u*4.5)); look(d,0,.3); blink(d,bl(t,a+1.2)); brows(d,.08)
        x=frac('B',t); cset(C,(.3-.4*x,.2+1.0*x,2.9),(0,8.4,3.0),focus=(0,8.2,3.0))
    return p
def C_(S):
    S(**DAWN); street(); bakery(); d=doug((0,8.4,.1),0,'happy',arms={'R':[(-.9,-.35,1.8),(-.35,-.9,2.3)],'L':[(.9,-.35,1.8),(.35,-.9,2.3)]})
    fl=[ball(.3,(0,0,-9),clay('#fbf8f1',.95,.8,.3),None,wob=.08,seg=20) for i in range(14)]; bn=[bun() for i in range(4)]
    light('AREA',(-4,2,6),600,'#ffd9b8',3,(0,8.4,2.6)); light('AREA',(4,4,4),300,'#ffe9cf',3,(0,8.4,2.6))
    C=cam((0,.8,3.0),(0,8.4,3.05),45,(0,8.0,3.0),2.4); f0=L("First, the flour cloud.")+.45; b0=L("Then, the bun toss.")
    def p(t):
        cl=e(t,f0-.15,f0)*(1-e(t,f0+.05,f0+.2)); d['armL'].rotation_euler=(0,0,-.4*(1-cl)); d['armR'].rotation_euler=(0,0,.4*(1-cl))
        for i,o in enumerate(fl):
            c=t-f0; an=i*2.4; r=.15+1.1*(1-math.exp(-c*3)); o.location=(r*math.cos(an)*1.3,7.5-.3*(i%3),2.2+r*math.sin(an)*.7-.25*c) if c>0 else (0,0,-9); o.scale=(max(.001,(.25+.55*(1-math.exp(-c*2.5)))*(1-e(c,1.6,2.4))),)*3;
        jg=t>b0
        for i,o in enumerate(bn):
            c=(t-b0)*1.6+i/4; ph=c%1; x=(-.7+1.4*ph) if int(c)%2==0 else (.7-1.4*ph); o.location=(x*1.3,7.7,3.5+.8*math.sin(pi*ph)) if jg else (0,0,-9); o.rotation_euler=(c*4,c*3,0)
        if jg: d['armL'].rotation_euler=(-.25*abs(math.sin((t-b0)*10)),0,0); d['armR'].rotation_euler=(-.25*abs(math.sin((t-b0)*10+1.6)),0,0)
        cough=e(t,f0+.5,f0+.7)*(1-e(t,f0+1.1,f0+1.3)); d['head'].rotation_euler=(.15*cough*math.sin(t*30)+(-.3*jg),0,0); blink(d,cough>.3 or bl(t,ST['C']+.3)); look(d,0,.8*jg); talk(d,.3*cough)
        x=frac('C',t); cset(C,(0,.8+.6*x,3.0),(0,8.4,3.05+.1*jg),focus=(0,8.0,3.0))
    return p
def D(S):
    S(**DAWN); street(); bakery(); d=doug((.6,10.0,.1),0,'happy',arms={'R':[(-.9,-.35,1.8),(-.35,-.9,2.3)],'L':[(.9,-.35,1.8),(.35,-.9,2.3)]}); bn=[bun() for i in range(3)]
    W=[walker(i,(0,7.0+.25*(i%2),.1),-pi/2,'happy',head_rot=(.38,0,0)) for i in range(4)]
    light('AREA',(-4,0,6),700,'#ffd9b8',3,(0,8.4,2.6)); light('AREA',(4,2,4),320,'#ffe9cf',3,(0,8.4,2.6))
    C=cam((0,-.6,7.2),(0,8.4,2.4),40,(0,7.5,2.9),3.2); a=ST['D']; lu=L("It only looks down.")
    def p(t):
        u=t-a
        for i,o in enumerate(bn): c=u*1.6+i/3; ph=c%1; x=(-.5+1.0*ph) if int(c)%2==0 else (.5-1.0*ph); o.location=(.6+x,9.4,4.0+1.1*math.sin(pi*ph)); o.rotation_euler=(c*4,c*3,0)
        d['armL'].rotation_euler=(-.25*abs(math.sin(u*10)),0,0); d['armR'].rotation_euler=(-.25*abs(math.sin(u*10+1.6)),0,0); look(d,0,.8)
        for i,P in enumerate(W): P['root'].location.x=-6.0+i*2.6+1.3*u; walk(P,t,i*1.3)
        x=frac('D',t); cset(C,(0,-.6+.8*x,7.2),(0,8.4,2.4),focus=(0,7.5,2.9))
    return p
def E_(S):
    S(world='#ffd2b8',ws=.6); ground(); clouds(); blocks(True); daylight(0,-1,.7)
    W=[walker(i,(x,y,.1),r,'happy',head_rot=(.5,0,0)) for i,(x,y,r) in enumerate(((-1.6,1.2,.3),(.0,.6,-.1),(1.7,1.4,-.35)))]
    grass(-3,3,-1.3,60,.7); grass(-3,3,-1.0,40,.5)
    light('AREA',(-3,-5,5),500,'#ffe6c8',3,(0,1,2.6)); light('AREA',(0,-2,1.2),220,'#9fd8ff',2,(0,1,3.0))
    C=cam((0,-6.4,1.3),(0,1,2.7),40,(0,.6,3.0),2.0); a=ST['E']
    def p(t):
        u=t-a
        for i,P in enumerate(W): P['head'].rotation_euler=(.5+.08*math.sin(u*3+i*2),0,.05*math.sin(u*2+i)); look(P,0,-.9); P['root'].location.z=.1+.015*math.sin(u*3+i); talk(P,.15*abs(math.sin(u*6+i))); blink(P,bl(t,a+.6+i*.7))
        x=frac('E',t); cset(C,(-.6+1.2*x,-6.4,1.3),(0,1,2.7),focus=(0,.6,3.0))
    return p
def F(S):
    S(**DAWN); street(); bakery(); d=doug((0,7.8,.1),0,'happy',costume=True)
    W=[walker(i,(0,9.2,.1),-pi/2,'happy',head_rot=(.38,0,0)) for i in range(3)]
    light('AREA',(-4,0,6),700,'#ffd9b8',3,(0,7.8,2.6)); light('AREA',(4,2,4),320,'#ffe9cf',3,(0,7.8,2.6))
    C=cam((0,-1.0,2.9),(0,7.8,2.7),40,(0,7.6,2.6),2.6); rv=L("The giant croissant costume.")
    def p(t):
        u=t-ST['F']; q=pop(t,rv,.4) if t>rv else .001; d['cost'].scale=(max(.001,q),)*3; on=t>rv
        d['root'].location.z=.1+.25*abs(math.sin(u*5))*on; d['root'].rotation_euler=(0,.15*math.sin(u*5)*on,.2*math.sin(u*2.5)*on); d['head'].rotation_euler=(0,.1*math.sin(u*5),0); talk(d,.5*on); blink(d,bl(t,ST['F']+.3))
        if not on: d['head'].rotation_euler=(-.1,0,0); look(d,.4,.2); brows(d,.1,.1)
        for i,P in enumerate(W): P['root'].location.x=-4.5+i*2.2+1.2*u; walk(P,t,i*1.3)
        x=frac('F',t); cset(C,(0,-1.0+.6*x,2.9),(0,7.8,2.7),focus=(0,7.6,2.6))
    return p
def G(S):
    S(**DAWN); street(); bakery(); box((3,1.2,.4),(0,10.3,.2),clay('#a9a6a0',.7,.7,0),None,.05)
    d=doug((-.9,10.3,.4),0,'sad',costume=True); pg=pigeon((.6,7.6,.12),-.5,1.15); cb=bun((.5,7.0,.18),.9); cr=[ball(.04,(.5+.3*math.cos(i),7.1+.25*math.sin(i*1.3),.15),clay('#c98a3e',.5,.6,.1),None,wob=0,seg=8) for i in range(6)]
    light('AREA',(-4,2,6),600,'#ffd9b8',3,(0,9,2)); light('AREA',(4,4,3),360,'#ffe9cf',3,(.8,8.5,1))
    C=cam((.2,1.4,2.0),(.1,9.0,1.7),45,(.6,7.6,1.0),2.4); pa=L("And it doesn't pay.")+.2
    def p(t):
        u=t-ST['G']; pk=abs(math.sin(u*7))*(t<pa); pg['head'].location=(0,-.35-.1*pk,1.0-.45*pk); pg['head'].rotation_euler=(.6*pk,0,0)
        f=e(t,pa,pa+.8); pg['root'].location=(.6+3.2*f,7.6-.6*f,.12+1.6*f*f); pg['root'].rotation_euler=(0,0,-.5-1.0*e(t,pa,pa+.2)); cb.location=(.5+3.2*f,7.0-.4*f,.18+1.6*f*f) if t>pa else (.5,7.0,.18)
        d['head'].rotation_euler=(.15+jit(t,1),0,-.2+.6*f); look(d,.6,-.4); blink(d,bl(t,ST['G']+.5)); brows(d,.05,.15); d['root'].scale=(1,1,1-.03*math.sin(u*1.5))
        x=frac('G',t); cset(C,(.2+.3*x,1.4+.6*x,2.0),(.1+.5*f,9.0,1.7+.3*f),focus=(.6+2*f,7.6,1.0+.8*f))
    return p
def H(S):
    S(**DAWN); street(); bakery(); d=doug((-.9,8.6,.1),.25,'sad',costume=True)
    g=daughter((3.6,8.2,.1),-.3,'smug',arms={'R':[(-.85,-.3,1.6),(-.45,-.8,1.9)],'L':[(.85,-.3,1.6),(.45,-.8,1.9)]})
    ph=empty((0,0,0)); box((.26,.05,.46),(0,0,0),gloss('#111318',.2),ph,.04,wob=0); box((.22,.01,.4),(0,-.03,0),emit('#9fd8ff',3),ph,.01,wob=0)
    light('AREA',(-4,0,6),700,'#ffd9b8',3,(0,8.4,2.6)); light('AREA',(4,2,4),320,'#ffe9cf',3,(0,8.4,2.6))
    C=cam((.4,-.2,2.9),(.3,8.4,3.0),40,(.5,8.3,2.9),2.6); a=ST['H']
    def p(t):
        u=t-a; en=e(t,a,a+.8); g['root'].location=(3.6-2.6*en,8.2,.1+.06*abs(math.sin(u*9))*(en<1)); g['root'].rotation_euler=(0,0,-.3-.2*en); g['head'].rotation_euler=(0,.08*(en>=1)*math.sin(u*3),.2); look(g,-.6,0); brows(g,0,-.1); talk(g,.2*e(t,a+.8,a+1.0))
        hp=g['root'].location; ph.location=(hp.x+.45,hp.y-.85,2.1+.4*e(t,a+.8,a+1.1)); ph.rotation_euler=(0,0,-.2)
        d['head'].rotation_euler=(0,0,-.5*e(t,a+.3,a+.7)); look(d,.8*e(t,a+.3,a+.6),0); brows(d,.1); blink(d,bl(t,a+1.2))
        x=frac('H',t); cset(C,(.4-.2*x,-.2+.6*x,2.9),(.3,8.4,3.0),focus=(.5,8.3,2.9))
    return p
def I(S):
    S(world='#0f4a4a',ws=.6); box((40,.3,30),(0,4,8),clay('#1aa6a0',.8,.6,0),None,.01,wob=0); ph=phone(None,(0,0,2.55),(-.05,0,0),1.12)
    tx=bar(ph,"fresh bread near me"); dc=card(ph,.6,"Doug's Bakes",'Baked this morning, 2 min walk','DIRECTIONS','#d9963a'); oc=card(ph,-.6,"Bread Barn",'Bakery, 4 miles','',None,False)
    g=daughter((-1.6,-.7,.9),.35,'smug',s=.5,arms={'R':[(-.85,-.1,2.3),(-1.0,-.15,2.95)]})
    light('AREA',(-3.5,-6,6),560,'#fff0d8',3,(0,0,3)); light('AREA',(4,1,6),420,'#ffb870',2,(0,0,3)); C=cam((0,-8.6,3),(0,0,3.3),40,(0,-.3,3),3); a=ST['I']+.25
    def p(t):
        x=frac('I',t); q=pop(t,a,.35) if t>a else .001; dc.scale=(max(.001,q),)*3; oc.location.z=.6-1.2*e(t,a-.1,a+.2)
        w=pop(t,a+.3,.4); on=t>a+.25; g['root'].scale=(.5*max(.001,w),)*3 if on else (.001,)*3; g['root'].location=(-2.1+.5*min(1,w),-.7,.75+.55*min(1,w)); g['armR'].rotation_euler=(0,.3*math.sin(t*8),0); talk(g,.4 if on else 0); g['head'].rotation_euler=(0,.07*math.sin(t*6),-.2)
        cset(C,(0,-9.4+.6*x,3.0),(0,0,3.0+.1*x),focus=(0,-.3,3))
    return p
def J(S):
    S(world='#ffd2b8',ws=.6); box((40,.3,30),(0,4,8),clay('#f6c3a8',.8,.6,0),None,.01,wob=0); box((40,40,.2),(0,0,-.1),clay('#e8b090',.6,.6,0),None,.01,wob=0)
    PH=[];TX=[];DC=[];DD=[]
    for i in range(3):
        x=(i-1)*1.25; p_=phone(None,(x,-.5,1.85),(-.06,0,0),.29); TX.append(bar(p_,'',1.4)); DC.append(card(p_,.3,"Doug's Bakes",'2 min walk','DIRECTIONS','#d9963a')); PH.append(p_)
        dd=doug((x,.3,1.1),0,'happy',s=.3); DD.append(dd)
    light('AREA',(-3,-7,6),700,'#ffe6c8',3,(0,0,2.4)); light('AREA',(4,2,6),400,'#ffb870',2,(0,0,3))
    C=cam((0,-8.6,3.0),(0,0,2.4),40,(0,-.5,2.2),3.5); a=ST['J']; w=Z("Fresh bread near me.")
    def p(t):
        x=frac('J',t)
        for i in range(3):
            t0=a+.3+i*(w-a-.4)/3; typed(TX[i],'fresh bread near me',t,t0-.5,t0); q=pop(t,t0+.05,.35) if t>t0 else .001; DC[i].scale=(max(.001,q),)*3
            dd=DD[i]; on=t>t0+.15; k=min(1,pop(t,t0+.15,.35)) if on else .001; dd['root'].scale=(.3*max(.001,k),)*3; dd['root'].location=((i-1)*1.25,.3,1.0+1.45*k+.06*math.sin((t-t0)*14)*on); talk(dd,.6 if on else 0)
            dd['armL'].rotation_euler=(0,.3*math.sin(t*10+i),0); dd['armR'].rotation_euler=(0,-.3*math.sin(t*10+i),0); PH[i].location.z=1.85-.05*math.exp(-(t-t0)*9)*(t>t0)
        cset(C,(0,-7.9+.5*x,3.0),(0,0,2.6),focus=(0,-.5,2.2))
    return p
def K(S):
    S(**DAWN); street(); bakery(); d=doug((0,10.4,.1),0,'shock',costume=True)
    W=[walker(i,(-4.0+i*1.6,7.4+.3*(i%2),.1),-pi/2,'happy',head_rot=(.38,0,0)) for i in range(6)]
    light('AREA',(-4,0,6),700,'#ffd9b8',3,(0,8.4,2.6)); light('AREA',(4,2,4),320,'#ffe9cf',3,(0,8.4,2.6))
    C=cam((0,-3.6,3.4),(0,8.4,3.1),36,(0,7.5,2.9),3.6); tn=L("And the herd turns. As one.")+.55
    def p(t):
        u=t-ST['K']; tr=e(t,tn,tn+.15)
        for i,P in enumerate(W):
            P['root'].location.x=-4.0+i*1.6+1.2*min(u,tn-ST['K'])
            if t<tn: walk(P,t,i*1.3)
            else: P['legL'].rotation_euler=(0,0,0); P['legR'].rotation_euler=(0,0,0); P['root'].location.z=.1+.05*math.exp(-(t-tn)*8); P['head'].rotation_euler=(.38*(1-tr),0,0); look(P,0,0); brows(P,.1); blink(P,bl(t,tn+.4))
            P['root'].rotation_euler=(0,0,-pi/2-pi/2*tr+.08*math.sin(i*2.3)*tr)
        d['root'].scale=(1,1,1); d['head'].rotation_euler=(0,0,.1*math.sin(t*20)*e(t,tn+.2,tn+.4)); talk(d,.8*e(t,tn+.2,tn+.4))
        x=frac('K',t); cset(C,(0,-3.6+.6*x,3.4),(0,8.4,3.1),focus=(0,7.5,2.9))
    return p
def Lx(S):
    S(**DAWN); street(); bakery(); d=doug((-1.6,10.2,.1),.3,'happy',costume=True)
    pts=[(-.2,9.4),(.9,9.0),(1.9,8.3),(2.6,7.3),(2.9,6.2),(2.8,5.1),(2.3,4.1),(1.6,3.2),(.8,2.4),(.2,1.5),(-.1,.5),(-.2,-.5),(-.1,-1.5),(.2,-2.5)]
    Q=[walker(i,(x,y,.1),math.atan2(-(pts[max(0,i-1)][0]-x),(pts[max(0,i-1)][1]-y))+pi if i else pi*.62,'happy',phone=False) for i,(x,y) in enumerate(pts)]
    light('AREA',(-4,0,7),800,'#ffd9b8',3,(2,8,2.6)); light('AREA',(6,0,5),400,'#ffe9cf',3,(5,7,2.6))
    C=cam((-4.5,-6.5,9.5),(1.0,4.5,1.4),32,(1.0,4.5,2.0),6); a=ST['Lx']
    def p(t):
        u=t-a; crowd(Q,t,1.0); d['root'].location.z=.1+.3*abs(math.sin(u*6)); d['root'].rotation_euler=(0,.15*math.sin(u*6),.3); talk(d,.7)
        x=frac('Lx',t); cset(C,(-4.5-.6*x,-6.5-1.4*x,9.5+1.0*x),(1.0,4.6,1.4),focus=(1.0,4.5,2.0))
    return p
def M(S):
    S(**DAWN); street(); bakery()
    Q=[walker(i,(x,y,.1),pi*.62,'happy',phone=False) for i,(x,y) in enumerate(((-1.6,9.0),(-.3,8.6),(1.0,8.2)))]
    pg=pigeon((2.2,7.4,.12),.9,1.0)
    light('AREA',(-4,0,6),700,'#ffd9b8',3,(1,7.6,1.2)); light('AREA',(5,3,3),400,'#ffe9cf',3,(2.2,7.4,.8))
    C=cam((3.0,1.6,1.0),(1.6,8.6,1.4),40,(2.2,7.4,.9),2.0); a=ST['M']
    def p(t):
        u=t-a; crowd(Q,t,.6); hop=abs(math.sin(u*6))*(u<1.6); pg['root'].location=(2.2,7.4,.12+.6*hop); pg['root'].rotation_euler=(0,0,.9-1.3*e(t,a+1.7,a+2.0))
        pg['head'].location=(0,-.35,1.0+.15*hop); pg['head'].rotation_euler=(-.3*hop,0,0)
        x=frac('M',t); cset(C,(3.0-.5*x,1.6+1.2*x,1.0),(1.6+.4*x,8.6,1.3),focus=(2.2,7.4,.9))
    return p
def O(S):
    S(world='#0e2f36',ws=.5); box((40,40,.2),(0,0,-.1),clay('#0f4a4a',.6,.6,0),None,.01,wob=0); box((40,.3,30),(0,7,10),clay('#0c3a3d',.8,.6,0),None,.01,wob=0)
    d=doug((-1.05,0,0),.12,'happy',arms={'L':[(.85,-.4,1.45),(.72,-1.0,1.5)]}); g=daughter((1.1,.3,0),-.15,'smug',s=.95,arms={'R':[(-.85,-.4,1.45),(-.6,-1.0,1.55)]})
    mp=phone(*held(d,'L',(.72,-1.0,1.5),(.12,-.32,.35),1.05),(-.05,.06,-.08),.32,'#eef3f6',.8); bar(mp,"fresh bread near me"); card(mp,.6,"Doug's Bakes",'Baked this morning','DIRECTIONS','#d9963a')
    pg=pigeon((.1,-1.2,0),.2,.8)
    light('AREA',(-3.5,-7,6),900,'#ffe6c8',3,(0,0,2)); light('AREA',(4,3,6),750,'#45D9D1',2,(0,0,2.6)); light('AREA',(-4.5,3,5),260,'#ffb870',2,(0,0,2.6)); C=cam((.1,-9.6,2.3),(.1,0,1.72),38,(0,-.5,2.6),4)
    def p(t):
        u=t-ST['O']; dc=math.exp(-u*.5); d['root'].location.z=.14*abs(math.sin(u*5.2))*dc; g['root'].location.z=.10*abs(math.sin(u*5.2+.8))*dc; d['head'].rotation_euler=(0,.07*math.sin(u*4),.05); g['head'].rotation_euler=(0,-.06*math.sin(u*4),.3-.3*e(u,.9,1.2)); look(g,-.6*(1-e(u,.9,1.1)),0); blink(d,bl(u,1.2,3.4)); blink(g,bl(u,.95,2.7)); talk(d,.6)
        pk=abs(math.sin(u*6)); pg['head'].location=(0,-.35-.06*pk,1.0-.25*pk)
    return p
HF.SH=SH; HF.END=END; HF.FN=dict(A=A,B=B_,C=C_,D=D,E=E_,F=F,G=G,H=H,I=I,J=J,K=K,Lx=Lx,M=M,O=O)
if __name__=='__main__':
    m=sys.argv[1]; W=int(sys.argv[2]); spp=int(sys.argv[3]); out=os.path.abspath(sys.argv[4]); os.makedirs(out,exist_ok=True); NF=int(round(END*FPS))
    if m=='stills': HF.run([(int(round(float(x)*FPS)),round(float(x)*FPS)/FPS) for x in sys.argv[5].split(',')],W,spp,out+'/%04d.jpg')
    else:
        a,b=[int(x) for x in m.split('/')]; q=[(i,i/FPS) for i in range(NF)]; HF.run(q[NF*a//b:NF*(a+1)//b],W,spp,out+'/%04d.jpg')
