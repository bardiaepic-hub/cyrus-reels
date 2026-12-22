import sys,math,os,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from claylib import *
HERE=os.path.dirname(os.path.abspath(__file__)); FB=HERE+'/font.ttf'; pi=math.pi; FPS=12
TL={o[0]:o[1:] for o in json.load(open(HERE+'/timing.json'))['lines']}
SH=[('A',0),('B',3.65),('C1',7.5),('C2',9.3),('D',12.1),('E',15.45),('F',17.3),('G',19.15),('H1',22.85),('H2',25.5),('H3',27.15),('I',29.45),('J1',35.4),('J2',38.05),('K',42.65)]
END=45.75
def e(t,a,b): 
    x=min(1,max(0,(t-a)/(b-a))); return x*x*(3-2*x)
def pop(t,a,d=.34):
    x=(t-a)/d
    if x<=0: return .001
    if x>=1: return 1
    return max(.001,1+2.2*(x-1)**3+1.2*(x-1)**2)
def jit(t,k,a=.012): return noise.noise(V((round(t*FPS)*.37+k,k*3.1,0)))*a
def said(t,x):
    a,b=TL[x]; return a-.02<=t<=b
def flap(t,*xs): 
    return (.35+.6*abs(math.sin(t*15.3)+.3*math.sin(t*31)))/1.2 if any(said(t,x) for x in xs) else 0
def bl(t,*ts): return any(0<=t-x<.13 for x in ts)
FACE=dict(skin='#c98b5e'); 
def hassan(loc,rotz=0,mood='happy',**k):
    k.setdefault('fat',1.12); return person(loc,rotz=rotz,skin='#c98b5e',top='#f4efe4',apron='#c4322c',hair='bald',haircol='#9a9691',tache='#7d7975',mood=mood,**k)
def karim(loc,rotz=0,mood='smug',apron='#e3a52f',top='#23242e',**k):
    return person(loc,rotz=rotz,skin='#c98b5e',top=top,apron=apron,hair='quiff',haircol='#15110f',beard='#1c1613',mood=mood,legs='#2b2d38',**k)
FOLK=[dict(skin='#f1c9a5',top='#7d4fb0',hair='short',haircol='#d9d6dc',bun=True,glasses=True,scarf='#e8c33c'),
   dict(skin='#7a4a30',top='#2f7fd0',hair='curly',haircol='#1d1512',phone=True,arms={'L':[(.62,-.35,1.5),(.35,-.68,1.75)]}),
   dict(skin='#f1c9a5',top='#e2902c',hat='beanie',haircol='#a4541f',beard='#a4541f'),
   dict(skin='#c98b5e',top='#d6456b',hair='short',long=True,haircol='#2c1a14',phone=True,arms={'L':[(.62,-.35,1.5),(.35,-.68,1.75)]}),
   dict(skin='#f1c9a5',top='#2f9c74',hair='quiff',haircol='#e0b04a',scarf='#c8384a'),
   dict(skin='#7a4a30',top='#d9d2c2',hat='beanie',haircol='#1d1512')]
def folk(i,loc,rotz=0,mood='happy',**k):
    q=dict(FOLK[i%6]); q.update(k); return person(loc,rotz=rotz,mood=mood,legs=['#3a3f4a','#2c3550','#5a4636'][i%3],**q)
def doner(par,loc,k=1):
    D=empty(loc,par,s=k); tube([(0,0,-.2),(0,0,1.2),(0,0,2.5)],.05,gloss('#c9ccd2',.2),D); S=empty((0,0,0),D)
    for i in range(13):
        r=.3+.32*(i/12)**.8; ball(r,(0,0,.1+i*.165),clay(['#8f4423','#a9572b','#7a351b'][i%3],.35,1,.1,1.6,.6,.3),S,(1,.93,.3),wob=.035,rot=(0,0,i))
    lathe([(0,-.25),(.62,-.25),(.66,-.18),(.6,-.14),(0,-.14)],gloss('#aeb3bb',.25),D); return S
def kebab(par,loc,rot=(0,0,0),s=1):
    E0=empty(loc,par,rot=rot,s=s); lathe([(.1,0),(.16,.25),(.22,.55),(.24,.62),(.0,.6)],clay('#efe0bd',.8,.8,.1),E0,wob=.03); lathe([(.11,-.02),(.18,.27),(.2,.33)],clay('#f7f7f4',.6,.6,.05),E0,thick=.01)
    for i in range(9): ball(.075,(.13*math.cos(i*2.1),.13*math.sin(i*2.1),.64+.03*(i%3)),clay(['#8f4423','#6fae3c','#d8412f'][i%3],.4,.8,.1),E0,(1.2,.8,.7),wob=.02,seg=16)
    return E0
def card(par,loc,rot=(0,0,0),s=1):
    c=empty(loc,par,rot=rot,s=s); box((.92,.05,1.2),(0,0,0),clay('#fbf7ee',.45,.25,.03),c,.05,wob=.004)
    text('REVIEW US',.135,(0,-.03,.4),clay('#20242a',.6,.2,0),c,font=FB,ext=.008,bev=.004)
    for i in range(5): star(.075,((i-2)*.155,-.035,.2),clay('#f5b82e',.35,.2,.05),c,d=.12)
    text('TAP HERE',.12,(0,-.03,-.30),clay('#1aa6a0',.6,.2,0),c,font=FB,ext=.008,bev=.004)
    for i,r in enumerate((.07,.14,.21)): tube([(r*math.cos(a),-.03,-.13+r*math.sin(a)) for a in (pi*.25,pi*.5,pi*.75)],.016,clay('#1aa6a0',.6,.2,0),c)
    return c
def store(loc,rotz,name,frame,trim,neon,wall,day,sg=.93,glow=1):
    K=empty(loc,rot=(0,0,rotz)); dk=clay(frame,.5,.6,0); gold=clay(trim,.4,.4,.05); cr=clay('#fbf3e0',.6,.5,.05); bw=7.6
    box((bw,.5,6),(0,.62,6.9),clay('#3a3550' if not day else '#a08478',.7,.9,0),K)
    for r in range(9):
        for c in range(12): box((.6,.12,.26),(-3.62+c*.645+(r%2)*.16,.3,5.75+r*.32),clay(random.choice(wall),.8,.8,0),K,.04,wob=.02)
    for x in (-1.9,1.9):
        box((1.5,.2,1.6),(x,.14,7.1),cr,K); box((1.2,.1,1.3),(x,.03,7.1),emit('#ffcf7a',1.6) if not day else gloss('#6fa4c4',.15),K,.03); box((.07,.16,1.3),(x,-.02,7.1),cr,K); box((1.2,.16,.07),(x,-.02,7.1),cr,K)
    box((bw,.7,.5),(0,.1,.35),dk,K)
    for x in (-3.7,-.95,.95,3.7): box((.3,.6,4),(x,.1,2),dk,K)
    B=empty((0,-.05,4.75),K); box((bw+.3,.8,1.35),(0,0,0),dk,B,.1)
    text(name,sg,(0,-.47,0),emit(neon,(4.2 if not day else 1.5)*glow) if neon else clay('#fbe9c4',.5,.3,.05),B,font=FB,ext=.05,bev=.02)
    fr=[(-3.6,-.45,-.55),(3.6,-.45,-.55),(3.6,-.45,.55),(-3.6,-.45,.55)]
    for i in range(4): tube([fr[i],tuple((a+b)/2 for a,b in zip(fr[i],fr[(i+1)%4])),fr[(i+1)%4]],.035,emit('#ff4326',5 if not day else 1.8) if neon else gold,B)
    for i in range(12):
        x=-3.55+i*.645; m=gold if i%2 else cr; box((.63,1.35,.1),(x,-.75,3.82),m,K,.04,rot=(.42,0,0)); ball(.3,(x,-1.37,3.5),m,K,(1,.25,.75))
    box((bw,.2,4),(0,3,2),clay('#d98a3a',.7,.5,0),K); box((bw,3,.2),(0,1.6,0),clay('#7a4a2c',.6,.5,0),K)
    for i in range(5): ball(.2,(-3+i*1.5,.8,3.45),emit('#ffd58a',16 if glow else .3),K)
    return K,B
def ground():
    road=clay('#343845',.32,.8,0,.6,.6); pave=clay('#7d7f8c',.6,.7,0,.8)
    box((40,9,.4),(0,4.5,-.38),road,None,.02,wob=0)
    for i in range(-9,10): box((1.55,2.6,.3),(i*1.6,9.9,-.05),pave,None,.06); box((1.55,2.3,.3),(i*1.6,-1.2,-.05),pave,None,.06)
    for i in range(-6,7): box((1.3,.2,.04),(i*2.6,4.6,-.17),clay('#efe9d8',.6,.6),None,.02)
WALL=['#8a4a44','#7d413f','#96544a']
def karims(day,glow=1): return store((2.15,11.2,0),0,"KARIM'S GRILL",'#23242e','#f0b43c','#ff9d1c',WALL,day,glow=glow)
def nightsky():
    for i in range(70): ball(.035+.03*random.random(),(random.uniform(-14,16),26,random.uniform(8,22)),emit('#dfe8ff',3),seg=8,wob=0)
    ball(1.1,(-4.6,25,15.6),emit('#ffe9b8',1.15),wob=.04)
def blocks(day,y=12.8):
    for x,h,c in ((-6.0,7.4,'#2f3a68'),(9.4,8.4,'#2b3562'),(-13,9,'#28315a')):
        if day: c={'#2f3a68':'#d9a27c','#2b3562':'#8fb0a0','#28315a':'#c98f8f'}[c]
        box((6.6,2,h),(x,y,h/2),clay(c,.8,.8,0),None,.12); f=-1 if y>0 else 1
        for i in range(3):
            for j in range(3): box((.8,.1,1),(x-1.9+i*1.9,y+f*1.05,2.2+j*2),emit('#ffc46b',1.4) if (not day and (i*3+j*2+int(h))%4==0) else (gloss('#6fa4c4',.15) if day else clay('#1c2447',.4,.4,0)),None,.05)
def clouds(y=24):
    w=clay('#ffffff',.9,.6,.2)
    for x,z,k in ((-5,14,1),(5.2,16.5,1.3),(0,19,.8)):
        for dx,dz,r in ((-1.1,0,.7),(0,.35,1),(1.1,0,.75),(.5,-.1,.7)): ball(r*k,(x+dx*k,y,z+dz*k),w,None,(1,.5,.8),wob=.06)
def daylight(tgt,side=-1,e_=1):
    sd=bpy.data.lights.new('S','SUN'); sd.energy=3.4*e_; sd.angle=.09; sd.color=hexc('#ffe2b8')[:3]; o=bpy.data.objects.new('S',sd); bpy.context.collection.objects.link(o); o.rotation_euler=(math.radians(48),0,math.radians(38*side)); return o
def interior(who):
    H=who=='H'; W1,W2,CT,TP=('#f1dfc2','#d9493b','#b5392f','#f3e4c8') if H else ('#2a2b38','#33343f','#1f2029','#e3a52f')
    box((12,.3,8),(0,2.6,4),clay(W1,.8,.6,0),None,.02,wob=0)
    for r in range(5):
        for c in range(15): box((.76,.1,.56),(-5.6+c*.8,2.42,.3+r*.6),clay('#fbf4e4' if (r+c)%2 else W2,.3,.3,.03) if H else clay('#2f3140' if (r+c)%2 else '#383a4a',.3,.3,.02),None,.05,wob=.01)
    box((14,16,.2),(0,-5,-.1),clay('#8a5a3a' if H else '#3a3038',.45,.6,0),None,.01,wob=0)
    box((9,1.0,1.35),(0,-1.15,.7),clay(CT,.5,.5,.02),None,.08); box((9.2,1.25,.14),(0,-1.18,1.42),clay(TP,.35,.4,.05),None,.06)
    for i in range(12): box((.05,.05,1.1),(-4.4+i*.8,-1.67,.68),clay(TP,.4,.4,.03),None,.02)
def lamps(n=3,e_=1,col='#ffd08a',y=-.6,z=5.2):
    for i in range(n):
        x=(i-(n-1)/2)*2.1; tube([(x,y,8),(x,y,7),(x,y,z+.35)],.02,gloss('#222222'),None); lathe([(.08,.42),(.2,.38),(.42,.02),(.45,0)],clay('#c4322c' if col!='#ffb347' else '#e3a52f',.4,.4,.02),None,(x,y,z),thick=.02); ball(.15,(x,y,z+.02),emit(col,18*e_ if e_>.2 else 1.5),wob=0)
        light('SPOT',(x,y,z),260*e_,col,.35,(x,y,0),spot=120)
def cset(c,loc,tgt,lens=None,focus=None):
    c.location=loc; c.rotation_euler=(V(tgt)-V(loc)).to_track_quat('-Z','Y').to_euler()
    if lens: c.data.lens=lens
    if focus is not None: c.data.dof.focus_distance=(V(focus)-V(loc)).length
def mix(a,b,x): return tuple(p+(q-p)*x for p,q in zip(a,b))
def crowd(Q,t,k=1):
    for i,q in enumerate(Q):
        ph=t*5.2+i*1.7; b=max(0,math.sin(ph)); q['root'].location.z=.1+.11*b*k; q['root'].rotation_euler[1]=.05*math.sin(ph*.5+i)*k; q['head'].rotation_euler[2]=[.2,-.3,.3,-.2,.35,-.3][i%6]+.3*math.sin(t*2.1+i*2)*k
def neon(B,k):
    for o in B.children:
        for m in o.data.materials:
            n=m.node_tree.nodes['Principled BSDF'] if m else None
            if n and n.inputs['Emission Strength'].default_value>0:
                m.setdefault('b0',n.inputs['Emission Strength'].default_value) if hasattr(m,'setdefault') else None
                if 'b0' not in m: m['b0']=n.inputs['Emission Strength'].default_value
                n.inputs['Emission Strength'].default_value=m['b0']*k
# ------------------------------------------------------------------ shots: build() returns pose(t) with absolute t
def A(S):
    S(world='#16224f',ws=.55); ground(); K,B=karims(False); doner(K,(2.3,1.2,1.15),.95); light('AREA',(1.5,11,3.6),420,'#ffb45e',6,(1.5,6,0),2)
    pos=[(2.2,9.6),(3.4,9.3),(4.95,9.0),(.95,9.05),(-.3,8.75),(-1.6,8.6)]
    Q=[folk(i,(x,y,.1),rotz=[-.3,.5,-.5,.35,-.35,.45][i],s=.98+.05*((i*7)%3-1)) for i,(x,y) in enumerate(pos)]
    H=hassan((-.72,-1.35,.1),.30,'sad',arms={'R':[(-.86,-.05,1.45),(-.74,-.3,.98)],'L':[(.9,-.12,1.45),(.52,-.62,1.32)]}); kebab(None,(-.12,-2.12,1.16),(.35,.25,.2))
    a=empty((1.35,-1.05,.1),rot=(0,0,-.35)); box((1.05,.08,1.5),(0,0,.78),clay('#a23a2a',.6,.6,0),a,.05,rot=(-.14,0,0)); box((.9,.05,1.3),(0,-.06,.8),clay('#20242a',.8,.6,0),a,.03,rot=(-.14,0,0))
    for x,z,sz,c in (("HASSAN'S",1.17,.2,'#ffd98a'),("KEBABS",.93,.2,'#ffffff'),("OPEN",.56,.27,'#45D9D1')): text(x,sz,(0,-.11+(z-.8)*.14,z),clay(c,.7,.3),a,rot=(pi/2-.14,0,0),font=FB,ext=.012,bev=.006)
    nightsky(); blocks(False)
    light('AREA',(-4.2,2.2,6.2),760,'#7fa4ff',2.2,(-.6,-1.3,2.4)); light('AREA',(3.6,-5,4.6),430,'#ffc58a',2.6,(-.5,-1.4,2.4)); light('AREA',(-5,-6,3),150,'#9fbcff',4,(-.5,-1.4,2.2)); light('AREA',(2,6,8.5),420,'#ffb870',4,(1.4,9.4,1.2))
    C=cam((.55,-9.3,2.55),(.42,2,3.35),43,(-.6,-2,2.9),1.6)
    def p(t):
        g=e(t,.5,.95); sl=e(t,1.6,2.2); h=H['head']; h.rotation_euler=(.03+.16*sl+jit(t,1)-.05*math.sin(g*pi),.02+.08*g+jit(t,2),-.22+.42*g-.36*e(t,2.7,3.05))
        h.location.z=2.42-.05*sl; look(H,-.25+1.1*e(t,.35,.6)-.9*e(t,2.6,2.9),-.8*e(t,1.6,1.9)+.9*e(t,2.6,2.9)); blink(H,bl(t,.42,2.62))
        H['root'].scale=(1+.01*sl,1,1-.022*sl); H['root'].rotation_euler[2]=.3+jit(t,3,.006); brows(H,.05*e(t,2.7,3)); crowd(Q,t); neon(B,.35 if round(t*12) in (3,5) else 1)
        x=t/3.65; cset(C,(.55-.12*x,-9.3+.9*x,2.55),(.42-.1*x,2,3.35),focus=(-.6,-2,2.9))
    return p
def shopH(S,e_=1,ws=.5,world='#ffe9cf'):
    S(world=world,ws=ws); interior('H'); bd=box((3.6,.14,.8),(0,2.3,5.05),clay('#7a2a22',.5,.5,0),None,.08); text("HASSAN'S",.56,(0,2.18,5.05),clay('#fbe9c4',.5,.3,.05),font=FB)
    box((3.6,.5,.12),(-1.0,2.1,4.05),clay('#8a5a3a',.6,.6,0),None,.03)
    for i in range(5):
        g=clay('#f0b43c',.25,.25,.05,1,.6,.4); x=-2.45+i*.62; lathe([(0,0),(.14,0),(.14,.06),(.04,.1),(.04,.2),(.17,.32),(.19,.5),(.16,.5),(0,.3)],g,None,(x,2.02,4.11),wob=.01)
def B_(S):
    shopH(S); lamps(3,.9); D=doner(None,(1.12,-.85,1.75),.95); light('AREA',(2.6,-1.4,3),60,'#ff7a30',.8,(1.1,-.8,2.4))
    H=hassan((-.5,.15,.12),.18,'happy',arms={'R':[(-.95,-.25,1.5),(-.78,-.85,1.62)],'L':[(.85,-.45,1.65),(.86,-.95,2.0)]})
    kn=empty((0,0,0),H['handL']); box((.04,.12,.75),(0,-.42,-.12),gloss('#dfe3ea',.12),kn,.02,rot=(1.35,0,0)); box((.09,.14,.3),(0,-.02,-.2),clay('#2a1a14',.5,.4,0),kn,.04,rot=(1.35,0,0))
    bits=[ball(.07,(0,0,0),clay('#8f4423',.4,.9,.1),None,(1.5,.6,.5),wob=.02,seg=14) for i in range(9)]
    light('AREA',(-3.5,-6,5),330,'#fff0d8',3,(-.3,0,2.5)); light('AREA',(3.5,1.8,5.6),160,'#ffd9a0',1.5,(-.4,.1,3))
    C=cam((.1,-8.6,3.0),(.25,0,3.0),40,(-.5,-.4,3),2)
    def p(t):
        u=t-3.65; w=math.sin(u*7); D.rotation_euler[2]=u*1.6; H['armL'].rotation_euler=(.13*w,.05*w,0); H['handL'].rotation_euler[1]=.12*w
        pr=e(t,5.9,6.3); H['head'].rotation_euler=(-.02-.10*pr+jit(t,1),.05*math.sin(u*3.5),.16-.32*pr+jit(t,2)); look(H,.75*(1-pr),-.1*(1-pr)); blink(H,bl(t,4.7,5.95,7.1)); brows(H,.04+.05*pr); H['root'].location.z=.12+.03*abs(math.sin(u*3.5)); H['root'].scale=(1+.03*pr,1,1+.02*pr)
        for i,b in enumerate(bits):
            c=((u*1.35+i/9)%1); b.location=(.78+.12*math.sin(i*5),-1.25+.05*math.cos(i*3),2.7-1.2*c*c); b.rotation_euler=(c*5+i,i,0)
        x=u/3.85; cset(C,(.35-.35*x,-8.9+1.5*x,3.0),(.25-.25*x,0,3.05),focus=(-.5,-.4,3))
    return p
def C1(S):
    shopH(S); lamps(3,.9); light('AREA',(-3.5,-6,5),330,'#fff0d8',3,(-.3,0,2.5)); light('AREA',(3.5,1.8,5.6),160,'#ffd9a0',1.5,(.4,.1,3))
    H=hassan((-1.0,.15,.12),.25,'happy',arms={'L':[(.85,-.2,1.95),(1.05,-.45,2.25)]}); K=karim((1.0,.15,.12),-.2,'smug',apron='#c4322c',top='#f4efe4',arms={'L':[(.92,-.3,1.5),(.7,-.8,1.75)]})
    kebab(None,(1.62,-.85,1.7),(.1,.1,0),.95)
    C=cam((0,-8.6,3.0),(0,0,3.0),40,(-.2,-.4,3),2)
    def p(t):
        u=t-7.5; pat=max(0,math.sin(u*9)); H['armL'].rotation_euler=(0,.10*pat,0); K['root'].rotation_euler[1]=.035*pat; K['root'].location.z=.12-.03*pat
        H['head'].rotation_euler=(.0,.07,.55+jit(t,1)); look(H,.8,0); s=e(t,8.45,8.7); K['head'].rotation_euler=(0,.06*s,-.35+.75*s+jit(t,2)); look(K,-.6+1.4*s,0); brows(K,.03+.05*s); blink(K,bl(t,8.42)); blink(H,bl(t,8.0)); x=u/1.8; cset(C,(0+.3*x,-8.6+.8*x,3),(.1*x,0,3.0))
    return p
def C2(S):
    S(world='#7cc3ee',ws=.9); ground(); K,B=karims(True); clouds(); blocks(True); daylight(0,-1); light('AREA',(1.5,11,3.6),250,'#ffb45e',6,(1.5,6,0),2)
    k=karim((2.1,8.7,.1),-.1,'happy',arms={'R':[(-.85,-.1,2.3),(-1.05,-.15,2.95)],'L':[(.85,-.1,2.3),(1.05,-.15,2.95)]})
    H=hassan((-.2,-1.6,.1),pi-.18,'sad')
    bn=empty((2.15,9.55,3.55)); 
    fl=[box((.42,.05,.42),((i-5)*.62,0,-.28-.10*(1-((i-5)/5)**2)*3),clay(['#c4322c','#f0b43c','#1aa6a0','#fbf3e0'][i%4],.7,.4,.03),bn,.03,rot=(0,pi/4,0)) for i in range(11)]
    C=cam((.7,-7.6,3.3),(1.1,6,3.4),40,(2.1,8.7,2.5),2.2)
    def p(t):
        u=t-9.3; dr=pop(t,9.95,.4); B.location.z=4.75+5*(1-min(1,dr)) if dr<1 else 4.75; B.rotation_euler[1]=.06*math.sin((t-10.3)*16)*math.exp(-4*max(0,t-10.3)) if t>10.3 else 0
        j=abs(math.sin(u*6)); k['root'].location.z=.1+.28*j*e(t,10.2,10.4); k['armL'].rotation_euler=(0,.2*math.sin(u*12),0); k['armR'].rotation_euler=(0,-.2*math.sin(u*12),0); k['head'].rotation_euler=(0,.08*math.sin(u*6),0); talk(k,.7*e(t,10.2,10.4))
        H['head'].rotation_euler=(jit(t,1)-.05,.0,.12-.3*e(t,9.5,9.8)); H['root'].rotation_euler[2]=pi-.18+.06*e(t,11,11.3); H['head'].location.z=2.42-.07*e(t,11.05,11.4)
        x=u/2.8; cset(C,(.7,-7.9+2.0*x,3.35),(1.0+.2*x,6,3.4),focus=(2.1,8.7,2.5))
    return p
def D(S):
    S(world='#7cc3ee',ws=.9); ground(); K,B=karims(True); clouds(); blocks(True); daylight(0,-1); light('AREA',(1.5,11,3.6),250,'#ffb45e',6,(1.5,6,0),2); doner(K,(2.6,1.2,1.15),.95)
    k=karim((2.15,9.7,.1),0,'sad',arms={'R':[(-.75,-.35,1.55),(-.2,-.62,1.6)],'L':[(.75,-.35,1.5),(.2,-.68,1.42)]})
    L=[]
    for s,c in (('WEEK 1','#c4322c'),('WEEK 3','#1aa6a0')):
        W=empty((2.15,6.9,-.1)); text(s,.98,(0,0,.4),clay(c,.45,.4,.05),W,font=FB,ext=.16,bev=.045); L.append(W)
    tw=empty((-3,7.4,.45)); 
    for i in range(16):
        a=i*2.4; b=i*1.3; tube([(.42*math.cos(a+q)*math.cos(b),.42*math.sin(a+q),.42*math.cos(a+q)*math.sin(b)) for q in (0,.9,1.8,2.7,3.6)],.03,clay('#b98d4f',.8,.6,.02),tw)
    pos=[(1.05,9.1),(3.3,9.1),(-.05,8.9),(4.4,8.9),(.45,8.1),(3.95,8.1),(-.75,8.1),(5.1,8.0)]
    Q=[folk(i,(x,y,.1),rotz=(2.15-x)*-.1+[.3,-.3][i%2]*.7) for i,(x,y) in enumerate(pos)]
    k2=empty((0,0,0)); C=cam((2.1,-2.2,2.9),(2.15,9,3.6),40,(2.15,8.6,2.4),3)
    def p(t):
        w3=t>=13.62; L[0].scale=(1,1,1) if not w3 else (.001,)*3; s=pop(t,13.62,.34); L[1].scale=(s,s,s); L[0].location.z=-.1; L[1].location.z=-.1+.5*max(0,math.sin(min(1,max(0,(t-13.62)/.3))*pi))
        tx=-3+(t-12.1)*5.2; tw.location=(tx,7.4,.45+.35*abs(math.sin(tx*1.6))); tw.rotation_euler=(0,tx*2,0)
        if w3: tw.location.z=-20
        for i,q in enumerate(Q): z=pop(t,13.72+i*.17,.3); q['root'].scale=(z*(2-z if z>0 else 1) if z<1 else 1,z if z<1 else 1,z)
        if w3: crowd(Q,t,.9)
        k['head'].rotation_euler=(.1*(not w3),0,.35*math.sin((t-12.1)*3.5) if not w3 else .12*math.sin(t*8)); look(k,.7*math.sin((t-12.1)*3.5) if not w3 else 0,0); brows(k,.09 if w3 else 0); talk(k,.8 if w3 else 0); k['root'].location.z=.1+(.14*abs(math.sin(t*9)) if w3 else 0)
        x=(t-12.1)/3.35; cset(C,(2.1,-2.7+.8*x,2.9),(2.15,9,3.15),focus=(2.15,8.4,2.4))
    return p
def E_(S):
    shopH(S,ws=.22,world='#5f7bc0'); lamps(1,.55,y=-.7); doner(None,(1.35,-.55,1.75),.85)
    H=hassan((-.35,-.12,.0),.0,'sad',arms={'R':[(-.85,-.55,1.42),(-.36,-.98,1.9)],'L':[(.85,-.55,1.42),(.36,-.98,1.9)]})
    wd=clay('#9a6a42',.5,.6,0); rd=clay('#c4322c',.5,.4,.03)
    for x in (-1.75,-.15,1.5): lathe([(0,.86),(.42,.86),(.46,.95),(.42,1.05),(0,1.07)],rd,None,(x,-2.6,0)); [tube([(x+.2*math.cos(a),-2.6+.2*math.sin(a),.85),(x+.27*math.cos(a),-2.6+.27*math.sin(a),.45),(x+.33*math.cos(a),-2.6+.33*math.sin(a),.02)],.045,wd) for a in (.8,2.4,3.9,5.5)]
    f=empty((0,0,0)); ball(.05,(0,0,0),clay('#15151a',.4,.2,0),f,(1.4,1,1)); wg=[ball(.05,(sx*.05,0,.05),clay('#dfe8f5',.3,.1,.2),f,(1.2,.5,.2),rot=(0,sx*.6,0)) for sx in (-1,1)]
    web=clay('#e8e8ee',.8,.1,.1); 
    light('AREA',(-4.5,-6,5.5),330,'#9fbcff',2.5,(-.3,-.3,2.6)); light('AREA',(3,-5,3),190,'#ffc58a',2,(-.2,-.3,2.6))
    C=cam((0,-9.0,2.9),(0,0,2.85),40,(-.35,-.8,2.8),2.2)
    def p(t):
        u=t-15.45; H['head'].rotation_euler=(.12+jit(t,1),-.10+.06*e(t,16.6,16.9),0); H['head'].location.z=2.42-.12*e(t,16.6,17.0); f.location=(.75*math.sin(u*4.2),-1.0+.2*math.cos(u*5),3.55+.4*math.sin(u*6.1)); look(H,math.sin(u*4.2)*.9,.8+.2*math.sin(u*6)); blink(H,bl(t,16.5,17.0))
        for i,w in enumerate(wg): w.rotation_euler[1]=(1 if i else -1)*(.2+.7*(round(t*12)%2))
        x=u/1.85; cset(C,(0,-9.2+.5*x,2.9),(0,0,2.85),focus=(-.35,-.8,2.8))
    return p
def F(S):
    shopH(S,ws=.06,world='#2a3a80'); H=hassan((0,.1,0),0,'shock'); a=light('AREA',(3.2,-3.6,3.6),300,'#ff6a1e',1.4,(0,-.3,3)); light('AREA',(-3,1.6,5),260,'#6a90ff',1.5,(0,0,3)); fl=light('AREA',(-1.5,-6,5),40,'#cfe0ff',2,(0,-.3,3))
    C=cam((0,-6.2,3.0),(0,0,3.45),50,(0,-.6,3),1.8)
    def p(t):
        u=t-17.3; a.data.energy=300*(1 if (round(t*12)%7) not in (2,4) else .25); fl.data.energy=40+(900 if 17.5<=t<17.66 or 17.78<=t<17.87 else 0); H['head'].rotation_euler=(-.02+jit(t,1,.05),jit(t,2,.05),.25-.25*e(t,17.45,17.65)); look(H,.6-.6*e(t,17.45,17.6),0); brows(H,.0+.1*e(t,17.5,17.65)); talk(H,.75*e(t,17.55,17.75)); 
        for q in H['pup']: q.scale=(1,1,1)
        x=u/1.85; cset(C,(0,-6.4+1.5*x,3.0),(0,0,3.5-.12*x),focus=(0,-.6,3))
    return p
def shopK(S):
    S(world='#2a2440',ws=.35); interior('K'); text("KARIM'S",.72,(0,2.1,5.0),emit('#ff9d1c',4),font=FB); tube([(-1.9,2.15,4.5),(0,2.15,4.5),(1.9,2.15,4.5)],.035,emit('#ff4326',5)); lamps(3,.8,'#ffb347')
def G(S):
    shopK(S); K=karim((1.3,.2,.12),-.1,'happy'); 
    N=person((-.35,-3.1,.0),rotz=.12,s=.92,skin='#c98b5e',top='#b08c5a',haircol='#1d1512',hat='spy',mood='smug',tache='#241a14',scarf='#8f6f45',legs='#2c3550',fat=.98,arms={'R':[(-.85,-.1,1.5),(-.55,-.6,1.72)],'L':[(.88,-.15,1.75),(.70,-.38,2.72)]})
    bt=clay('#6d5233',.5,.3,0); [ball(.05,(sx*.13,-.5+.03*i,1.75-.32*i),bt,N['root'],(1,.5,1),wob=0,seg=14) for sx in (-1,1) for i in range(3)]; lathe([(.6,1.08),(.63,1.1),(.63,1.2),(.6,1.22)],bt,N['root'],sy=.84)
    ph=box((.16,.09,.55),(.03,-.02,-.22),gloss('#111318',.2),N['handL'],.04); kb=kebab(N['root'],(-.52,-.78,1.62),(.15,-.1,0),.95)
    light('AREA',(-3.5,-8,5),480,'#ffe2c0',2.5,(-.3,-3,2.4)); light('AREA',(3.2,-1.5,5.2),260,'#ff9a50',1.4,(-.3,-3,3)); light('AREA',(-3.4,-1.5,4.5),130,'#7f8fff',1.4,(-.3,-3,2.7))
    C=cam((0,-10.6,2.9),(0,-3,2.95),40,(-.35,-3.6,2.8),1.8)
    def p(t):
        u=t-19.15; ent=e(t,19.15,19.7); N['root'].location=(-.35-2.6*(1-ent),-3.1,.12*abs(math.sin(u*11))*(1-e(t,19.7,19.8))); H=N['head']
        s=t<21.3; H.rotation_euler=(0,.05,.55*math.sin((t-19.7)*4.2) if 19.7<t<21.2 else .15); dn=e(t,20.75,20.95); N['tache'].rotation_euler=(0,.38*dn,0); N['tache'].location=(-.06*dn,0,.10*dn-.03*dn)
        talk(N,flap(t,"Food's average, Dad.")*.8); brows(N,.05*e(t,20.6,20.8)); H.rotation_euler[0]=.05*math.sin(t*9)*(not s); N['armR'].rotation_euler=(0,0,.05*math.sin(t*6))
        K['head'].rotation_euler=(0,0,.3*math.sin(t*2)); K['root'].location.z=.12+.05*abs(math.sin(t*5)); blink(K,bl(t,20.2,22.0)); x=u/3.7; cset(C,(0,-10.8+1.5*x,2.9),(-.05,-3,2.95),focus=(-.35,-3.6,2.8))
    return p
def H1(S,part=1):
    shopK(S); K=karim((-.15,.05,.12),.05,'smug',arms={'R':[(-.9,-.3,1.4),(-.6,-.85,1.62)],'L':[(.95,-.4,1.6),(.72,-1.0,2.15)]}); cd=card(K['root'],(.72,-1.2,2.62),(.05,.08,-.12),.95)
    cd.parent=K['armL']; cd.location=(.88-.42,-1.16,2.80-1.98)
    light('AREA',(-3.2,-7,4.6),330,'#ffe6c8',2.4,(0,0,2.8)); light('AREA',(3.3,1.6,5),260,'#ff8a3a',1.2,(0,0,3)); light('AREA',(-3.3,1.6,4.6),160,'#7f8fff',1.2,(0,0,3))
    N=None
    if part==3: N=folk(0,(1.62,-2.7,.0),rotz=pi-.55,s=.86); 
    sp=[star(.13,(0,0,0),clay('#f5b82e',.3,.2,.05)) for i in range(8)]
    C=cam((0,-8.2,3.0),(0,0,3.0),42,(0,-.9,3),2)
    def p(t):
        if part==1:
            u=t-22.85; up=pop(t,23.85,.45); K['armL'].rotation_euler=(1.1*(1-min(1,up)),0,0); K['head'].rotation_euler=(0,.06,-.15+.35*e(t,23.8,24.1)+jit(t,1)); look(K,.75*e(t,23.75,23.95)-.75*e(t,24.7,24.85),.2); brows(K,.08*e(t,23.9,24.1)); 
            for i,b in enumerate(K['blink']): b.scale=(1,1,1) if (24.95<=t<25.25 and i==1) or bl(t,23.3) else (.001,)*3
            for i,s in enumerate(sp):
                a=i*pi/4; r=.75+.25*e(t,24.2,24.6); q=pop(t,24.2+.02*i,.25)*(1-e(t,24.7,25.0)); s.scale=(max(.001,q),)*3; s.location=(.57+r*math.cos(a),-1.1,2.75+r*1.15*math.sin(a)); s.rotation_euler=(0,t*3+i,0)
            x=u/2.65; cset(C,(0+.2*x,-8.4+1.7*x,3.0),(.0+.12*x,0,3.0+.1*x),focus=(.1,-.9,3))
        else:
            u=t-27.15; K['armL'].rotation_euler=(.05*math.sin(t*7),0,.05*math.sin(t*5)); talk(K,flap(t,"Leave us a review,","takes five seconds.")); K['head'].rotation_euler=(.04*math.sin(t*9),.04,.38+jit(t,1)); look(K,.8,-.4); brows(K,.05+.03*math.sin(t*6)); blink(K,bl(t,28.1)); N['head'].rotation_euler=(.12*max(0,math.sin((t-28.2)*8))*(t>28.2),0,-.1); 
            for i,s in enumerate(sp):
                q=pop(t,28.3+.14*i,.25) if i<5 else .001; s.scale=(q*1.45,)*3; s.location=(-1.1+i*.46,-1.4,4.62+.05*math.sin(t*8+i)); s.rotation_euler=(0,.12*math.sin(t*7+i),0)
            x=u/2.3; cset(C,(-.15,-8.8+.8*x,3.0),(.12,0,3.05),focus=(0,-.8,3))
    return p
def H3(S): return H1(S,3)
def H2(S):
    shopK(S); PH=[]; cols=['#c4322c','#2f7fd0','#7d4fb0']; sk=['#f1c9a5','#7a4a30','#c98b5e']
    for i in range(3):
        P=empty(((i-1)*1.25,-1.45,1.52),rot=(-.95,0,(1-i)*.06)); box((.72,.1,1.28),(0,0,.5),gloss('#111318',.2),P,.09,wob=0); box((.63,.02,1.16),(0,-.055,.5),emit('#dff3ff',.9),P,.05,wob=0); PH.append(P)
        for q in range(5): star(.055,((q-2)*.12,-.07,.62),clay('#f5b82e',.35,.2,.05),P,d=.12)
        box((.46,.02,.12),(0,-.07,.38),clay('#1aa6a0',.5,.2,0),P,.03,wob=0)
        sl=tube([(0,-.12,-.35),(0,-.42,-1.1),(0,-.7,-2.0)],.2,clay(cols[i],.7,.4,.03),P,[1,1.2,1.3]); ball(.26,(0,-.02,-.2),clay(sk[i],.5,.3,.18),P,(1.1,.7,1)); [ball(.075,(sx*.38,.0,.12+.0),clay(sk[i],.5,.3,.18),P,(.8,1.1,2.2),seg=20) for sx in (-1,1)]
    A_=empty((0,0,0)); cd=card(A_,(0,0,0),(0,0,0),.85); hs=clay('#c98b5e',.5,.3,.18); ball(.24,(.28,.10,.62),hs,A_,(1.1,.8,1)); [tube([(.12+.14*i,.08,.62),(.05+.14*i,-.05,.45),(.02+.14*i,-.07,.3)],.065,hs,A_) for i in range(3)]; tube([(.32,.12,.75),(.6,.6,1.5),(.9,1.4,2.4)],.2,clay('#23242e',.7,.4,.03),A_,[1,1.2,1.4])
    sts=[[star(.12,(0,0,0),clay('#f5b82e',.3,.2,.05)) for q in range(9)] for i in range(3)]
    light('AREA',(-3,-5,6),360,'#ffe6c8',2,(0,-1.5,1.6)); light('AREA',(3.5,-1,4.5),240,'#ff8a3a',1.2,(0,-1.5,1.6))
    C=cam((0,-6.0,5.2),(0,-1.35,2.1),44,(0,-1.7,1.9),2.4); T=[25.78,26.18,26.62]
    def p(t):
        xs=[-1.25,0,1.25]; k=0
        if t>=T[0]+.1: k=min(1,(t-T[0]-.1)/.3)
        if t>=T[1]+.1: k=1+min(1,(t-T[1]-.1)/.3)
        x=xs[0]+1.25*(lambda q:int(q)+(q%1)**2*(3-2*(q%1)))(k) if k<2 else 1.25
        d=min(abs(t-q) for q in T); hop=min(1,d/.16); A_.location=(x,-2.02-.12*hop,2.45+.55*hop); A_.rotation_euler=(-.95+.3*hop,.05*math.sin(t*9),0)
        for i,P in enumerate(PH):
            c=t-T[i]; P.location.z=1.52-(.07*math.exp(-c*9) if c>=0 else 0)
            for q,s in enumerate(sts[i]):
                if c<0 or c>1.1: s.scale=(.001,)*3; continue
                a=q*.7+i; s.scale=(max(.001,min(1.2,c*9)*(1-e(c,.6,1.1))),)*3; s.location=(xs[i]+1.0*c*1.3*math.cos(a),-2.0+.7*c*math.sin(a),2.2+3.4*c-3.2*c*c); s.rotation_euler=(c*6+q,c*7,q)
        u=(t-25.5)/1.65; cset(C,(-.25+.5*u,-6.0,5.2),(-.12+.24*u,-1.35,2.1),focus=(0,-1.7,1.9))
    return p
def I(S):
    S(world='#141a3c',ws=.4); box((40,40,.2),(0,0,-.1),clay('#24306a',.6,.6,0),None,.01,wob=0); box((40,.3,30),(0,9,10),clay('#202a5e',.8,.5,0),None,.01,wob=0)
    gm=clay('#f5b82e',.32,.25,.05,1,.6,.3); base=star(.3,(0,0,-9),gm); me=base.data; ST=[]
    n=400
    for i in range(n):
        f=i/n; z=3.05*f**1.15; R=2.05*(1-f*.86); a=i*2.39996; r=R*(1 if i%4 else .8); ST.append((star(.3,(0,0,0),gm,me=me),V((r*math.cos(a),2.2+r*math.sin(a)*.85,.16+z)),Euler((random.uniform(-1.2,1.2),random.uniform(0,6),random.uniform(-1.5,1.5))),29.55+1.85*f+random.random()*.12))
    for i in range(60): a=i*2.4; r=2.2+.9*random.random(); star(.26,(r*math.cos(a),2.2+r*math.sin(a)*.85,.08),gm,rot=(pi/2+random.uniform(-.3,.3),random.random()*6,0),me=me)
    core=lathe([(1.75,0),(1.2,1.3),(.6,2.5),(.25,3.1),(0,3.12)],clay('#d99a1f',.5,.5,.03),None,(0,2.2,0))
    K=karim((0,2.2,3.1),0,'happy',s=.8,arms={'R':[(-.85,-.1,2.3),(-1.0,-.15,2.95)],'L':[(.85,-.1,2.3),(1.0,-.15,2.95)]}); 
    cd=card(K['armL'],(.58,-.28,1.38),(0,.1,0),.72)
    n4=empty((0,-.4,.0)); text('400',1.25,(0,0,.62),clay('#fbf3e0',.45,.35,.05),n4,font=FB,ext=.16,bev=.045)
    ox=7.2; H=hassan((ox-.55,1.2,0),.25,'sad'); pile=[]
    for i in range(31): 
        a=i*2.4; r=.62*math.sqrt((i%14)/14); pile.append(star(.24,(ox+1.0+r*math.cos(a),.6+r*math.sin(a)*.8,.12+.2*(i//10)),gm,rot=(pi/2+random.uniform(-.5,.5),random.random()*6,random.uniform(-.4,.4))))
    n3=empty((ox+.92,-.6,.0)); text('31',.85,(0,0,.42),clay('#ff6b5e',.45,.35,.05),n3,font=FB,ext=.13,bev=.04)
    last=star(.2,(0,0,0),gm)
    L1=light('SPOT',(-2.5,-6,11),6500,'#ffe2b0',1.2,(0,2,2.4),spot=42); L2=light('SPOT',(ox-1.5,-6,9),3600,'#ffe2c0',1,(ox,1,1.6),spot=34); light('AREA',(-5,6,7),900,'#6f8cff',3,(0,2,3)); light('AREA',(ox+4,5,6),800,'#6f8cff',3,(ox,1,2.4)); light('AREA',(ox-3,-6,3),300,'#ffc58a',3,(ox,1,2))
    C=cam((0,-11,3.6),(0,2,3.7),36,(0,1,3),3)
    def p(t):
        for o,q,r,a in ST:
            u=min(1,max(0,(t-a)/.4)); o.location=q+V((0,0,7*(1-u*u))) if u<1 else q; o.scale=(1,1,1) if t>a-.05 else (.001,)*3; o.rotation_euler=(r.x+3*(1-u),r.y+4*(1-u),r.z)
        g=e(t,29.5,31.4); core.scale=(max(.01,g**.5),)*2+(max(.01,g),); K['root'].location.z=.1+3.0*g+.12*abs(math.sin(t*8)); s=pop(t,30.7,.35); n4.scale=(s,)*3
        K['head'].rotation_euler=(-.08,.08*math.sin(t*6),0); talk(K,.85); K['armL'].rotation_euler=(0,.16*math.sin(t*10),0); K['armR'].rotation_euler=(0,-.16*math.sin(t*10),0)
        m=e(t,32.1,32.7); s=pop(t,33.05,.35); n3.scale=(s,)*3; look(H,.8-1.0*e(t,34.3,34.5),-.7+1.0*e(t,34.3,34.5)); H['head'].rotation_euler=(.16-.16*e(t,34.3,34.6)+jit(t,1),.05,.25-.35*e(t,34.3,34.6)); blink(H,bl(t,33.2,34.28)); brows(H,.0)
        u=min(1,max(0,(t-33.75)/.45)); last.location=(ox+1.0,.35,.55+5*(1-u*u)); last.rotation_euler=(pi/2*u+3*(1-u),4*(1-u),0)
        x=(t-29.45)/2.7; c0=(0,-8.6+.7*min(1,x),3.6); c1=(ox+.12,-6.0+.5*e(t,32.7,35.4),2.5); cset(C,mix(c0,c1,m),mix((0,2,3.75),(ox+.2,1,2.2),m),focus=mix((0,1,3),(ox-.4,.4,2.5),m))
    return p
def J1(S):
    S(world='#ffcf9a',ws=.75); ground(); store((0,-2.6,0),pi,"HASSAN'S",'#8f2a22','#c4322c',None,['#d9b48a','#cfa67a','#e2c09a'],True,sg=1.0,glow=0); blocks(True,-4.6); clouds(-20)
    H=hassan((.1,0,-.15),pi,'smug',arms={'R':[(-.88,-.05,1.45),(-.78,-.25,.98)],'L':[(.88,-.05,1.45),(.78,-.25,.98)]}); 
    light('AREA',(-5,12,6),1300,'#ffd9a0',3,(0,3,2)); light('AREA',(5,1,6),700,'#ff9a5a',2,(0,3,2.6)); light('AREA',(4,12,3),260,'#bcd0ff',4,(0,4,2))
    pg=[ball(.2,(x,y,.05),clay('#8a90a0',.7,.5,.02),None,(.8,1.2,.9)) for x,y in ((-1.7,3.6),(1.9,2.6))]; [ball(.11,(p.location.x,p.location.y+.2,.3),clay('#5f7f86',.6,.5,.02),None) for p in pg]
    C=cam((0,12.2,2.2),(0,0,3.2),42,(0,4,2.5),2.2)
    def p(t):
        u=t-35.4; y=-.3+u*1.75; w=u*8.2; H['root'].location=(.05,y,-.18+.10*abs(math.cos(w))); sw=math.sin(w); H['legL'].rotation_euler=(.62*sw,0,0); H['legR'].rotation_euler=(-.62*sw,0,0); H['armL'].rotation_euler=(-.55*sw,0,0); H['armR'].rotation_euler=(.55*sw,0,0); H['root'].rotation_euler=(-.05,.05*sw,pi); H['head'].rotation_euler=(.08,-.04*sw,0); brows(H,-.06,.22); look(H,0,.1)
        cset(C,(.0,11.6,1.7+.2*u),(0,0,3.35),focus=(0,y+.6,2.6))
    return p
def J2(S):
    S(world='#ffcf9a',ws=.7); ground(); K_,B=karims(True); blocks(True); clouds(); light('AREA',(1.5,11,3.6),200,'#ffb45e',6,(1.5,6,0),2)
    H=hassan((1.05,6.4,-.18),.95,'smug',arms={'R':[(-.88,-.05,1.45),(-.78,-.25,.98)],'L':[(.85,-.35,1.45),(.55,-.95,1.55)]}); K=karim((3.15,6.4,-.18),-.95,'shock',arms={'R':[(-.88,-.3,1.5),(-.55,-.9,1.95)]})
    cd=card(K['armR'],(-.55+.42,-1.12,.42),(.0,0,-.0),.72); cd.rotation_euler=(0,0,.95); cc=cd.scale.copy()
    light('AREA',(-2,-1,6),760,'#ffe0b0',3,(2,6.4,2.6)); light('AREA',(6.5,8.5,5.5),520,'#ff9a5a',2,(2,6.4,3)); light('AREA',(-2.5,8.6,5),300,'#ffd9a0',2,(1,6.4,3))
    sw=ball(.05,(0,0,0),gloss('#bfe6ff',.05),K['head'],(1,.6,1.6),wob=0,seg=16)
    C=cam((2.1,-1.8,2.8),(2.1,6.4,2.9),42,(2.1,5.8,2.9),2.4)
    def p(t):
        q=t>=40.0; a=e(t,40.05,40.4); H['root'].rotation_euler=(0,.05*a+.03,.95); H['head'].rotation_euler=(.04-.03*a,.0,.12+jit(t,1)); K['head'].rotation_euler=(-.03,.0,-.12+jit(t,2,.03)); look(H,.55,0); look(K,-.55,0)
        brows(H,-.06+.14*e(t,40.7,40.95),.22*(1-e(t,40.7,40.95))); talk(H,flap(t,"And asks him...","where he got that card.")*.85); up=pop(t,41.75,.4); K['armR'].rotation_euler=(1.25*(1-min(1,up)),0,0); brows(K,.03+.08*e(t,40.9,41.1)); blink(K,bl(t,38.7,39.0,40.95)); blink(H,bl(t,40.72)); K['head'].location.z=2.42-(.05 if 39.2<t<39.45 else 0)
        cd.scale=cc if t>41.6 else (.001,)*3
        z=e(t,38.8,39.75); sw.location=(-.42,-.52,1.05-.35*z); sw.scale=(1,1,1) if 38.75<t<41 else (.001,)*3
        x=(t-38.05)/1.95
        if not q: cset(C,(2.1,-2.6+1.5*x,2.75),(2.1,6.4,3.0),focus=(2.1,5.8,2.9))
        else: y=(t-40)/2.65; cset(C,(2.1,-.7+.5*y,2.95),(2.1,6.4,3.08),lens=44,focus=(2.1,5.8,3))
    return p
def K(S):
    S(world='#0e2f36',ws=.5); box((40,40,.2),(0,0,-.1),clay('#0f4a4a',.6,.6,0),None,.01,wob=0); box((40,.3,30),(0,7,10),clay('#0c3a3d',.8,.6,0),None,.01,wob=0)
    H=hassan((-.75,0,0),.12,'happy',arms={'L':[(.95,-.35,1.7),(.72,-.85,2.3)]}); k=karim((1.05,.25,0),-.15,'happy',arms={'R':[(-.85,-.05,1.45),(-.72,-.2,1.0)]}); cd=card(H['armL'],(.3,-1.05,.82),(.05,.06,-.1),.85)
    light('AREA',(-3.5,-7,6),900,'#ffe6c8',3,(0,0,2)); light('AREA',(4,3,6),750,'#45D9D1',2,(0,0,2.6)); light('AREA',(-4.5,3,5),260,'#ffb870',2,(0,0,2.6))
    C=cam((.1,-9.6,2.3),(.1,0,1.72),38,(0,-.5,2.6),4)
    def p(t):
        u=t-42.65; j=abs(math.sin(u*5.2))*math.exp(-u*.6); H['root'].location.z=.14*j; k['root'].location.z=.14*abs(math.sin(u*5.2+.8))*math.exp(-u*.6); H['armL'].rotation_euler=(0,0,.08*math.sin(u*7)); H['head'].rotation_euler=(0,.07*math.sin(u*4),.05); k['head'].rotation_euler=(0,-.07*math.sin(u*4),.35-.35*e(t,43.6,43.9)); look(k,-.6*(1-e(t,43.6,43.8)),0); blink(H,bl(t,43.8)); blink(k,bl(t,43.62,45)); talk(H,.6)
    return p
FN=dict(A=A,B=B_,C1=C1,C2=C2,D=D,E=E_,F=F,G=G,H1=H1,H2=H2,H3=H3,I=I,J1=J1,J2=J2,K=K)
def shot(t): return [n for n,a in SH if t>=a-1e-6][-1]
def run(ts,W,spp,name):
    cur=None
    for i,t in ts:
        fn=name%i
        if os.path.exists(fn): continue
        n=shot(t)
        if n!=cur:
            reset(); random.seed(7); s=[None]
            def S(world,ws): s[0]=setup(W,W*16//9,spp,world,ws); s[0].render.image_settings.file_format='JPEG'; s[0].render.image_settings.quality=96
            pose=FN[n](S); cur=n; s=s[0]
        pose(t); s.render.filepath=fn; bpy.ops.render.render(write_still=True)
if __name__=='__main__':
    m=sys.argv[1]; W=int(sys.argv[2]); spp=int(sys.argv[3]); out=sys.argv[4]; os.makedirs(out,exist_ok=True); N=int(round(END*FPS))
    if m=='stills': run([(int(round(float(x)*FPS)),round(float(x)*FPS)/FPS) for x in sys.argv[5].split(',')],W,spp,os.path.abspath(out)+'/%04d.jpg')
    else:
        a,b=[int(x) for x in m.split('/')]; q=[(i,i/FPS) for i in range(N)]; lo=N*a//b; hi=N*(a+1)//b; run(q[lo:hi],W,spp,os.path.abspath(out)+'/%04d.jpg')
