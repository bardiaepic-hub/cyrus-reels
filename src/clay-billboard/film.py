import sys,os,json,math,random
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(HERE,'..','clay-hassan'))
import film as HF, claylib as CL
from film import *
FB=HF.FB; HERE=os.path.dirname(os.path.abspath(__file__))
TL={o[0]:o[1:] for o in json.load(open(HERE+'/timing.json'))['lines']}; HF.TL=TL
def L(x): return TL[x][0]
def Z(x): return TL[x][1]
BL=[("A",None),("B","This is Big Barry."),("C","He even sold his van"),("D","This is Tina."),("E","Barry thinks that's hilarious."),("F","Then, right under Barry's massive face,"),("G","The whole street's getting soaked."),
 ("H","Emergency plumber, near me."),("I","She turns up."),("J","Barry's phone?"),("K","Then Barry gets home."),("Lx","No van. No tools."),("M","And guess who turns up."),("N","Want to be the one they find?")]
SH=[(n,0 if k is None else math.floor((L(k)-.12)*FPS)/FPS) for n,k in BL]; ST=dict(SH)
END=math.ceil((Z("and I'll DM you how to get started.")+1.0)*FPS)/FPS
def nxt(n): i=[a for a,_ in SH].index(n); return SH[i+1][1] if i+1<len(SH) else END
def frac(n,t): return (t-ST[n])/(nxt(n)-ST[n])
WAT='#3fb2ea'
def water(): return clay(WAT,.12,.25,.05,.6,.7,.5)
def barry(loc,rotz=0,mood='smug',**k):
    k.setdefault('fat',1.28); return person(loc,rotz=rotz,skin='#f1c9a5',top='#d8402f',apron='#2a4f94',hair='quiff',haircol='#c4622a',tache='#b85722',mood=mood,legs='#2a4f94',**k)
def tina(loc,rotz=0,mood='happy',**k):
    return person(loc,rotz=rotz,skin='#7a4a30',top='#f2bd2c',apron='#1f7d78',hair='short',bun=True,haircol='#1d1512',mood=mood,legs='#1f7d78',fat=.95,**k)
def wrench(par,loc,rot=(0,0,0),s=1):
    w=empty(loc,par,rot=rot,s=s); m=gloss('#c3c9d2',.2); r=clay('#d8402f',.4,.3,.02); box((.16,.12,1.05),(0,0,0),r,w,.05); box((.2,.14,.5),(0,0,.66),m,w,.04); box((.46,.16,.16),(.1,0,.98),m,w,.05); box((.42,.16,.14),(.09,0,.66),m,w,.05); box((.12,.16,.12),(.27,0,.86),m,w,.03); return w
def phone(par,loc,rot=(0,0,0),s=1):
    p=empty(loc,par,rot=rot,s=s); box((2.2,.22,4.3),(0,0,0),gloss('#15171d',.2),p,.2,wob=0); box((1.98,.04,4.0),(0,-.11,0),emit('#cfe2ec',.42),p,.12,wob=0); return p
def held(P,k,hd,off,f=1.0):
    p0=((-1 if k=='R' else 1)*.42*f,0,1.98); return P['arm'+k],tuple(h+o-q for h,o,q in zip(hd,off,p0))
def T3(x,sz,loc,col,par,ext=.006,**k):
    o=text(x,sz,loc,emit(col,.25) if col!='#ffffff' else emit(col,1.0),par,font=FB,ext=ext,bev=0,**k); o.data.space_character=1.07; return o
def adcard(par,z,k=1):
    c=empty((0,-.16,z),par); box((1.8,.1,1.16),(0,0,0),emit('#ffffff',.8),c,.08,wob=.003); T3('Sponsored',.13,(-.47,-.06,.40),'#5a6068',c); T3("Tina's Plumbing",.205,(0,-.06,.15),'#1a4fb8',c); T3('Emergency plumber',.15,(0,-.06,-.1),'#20242a',c)
    box((1.2,.07,.27),(0,-.05,-.37),clay('#1aa6a0',.5,.2,0),c,.08,wob=0); T3('CALL NOW',.15,(0,-.10,-.37),'#ffffff',c); return c
def board(loc,rotz=0,s=1,h0=2.5):
    B=empty(loc,rot=(0,0,rotz),s=s); dk=clay('#2b2f3d',.5,.5,0); gold=clay('#f0b43c',.4,.4,.05); bz=h0
    for x in (-2.4,2.4): box((.42,.5,bz+4),(x,.3,(bz+4)/2),dk,B)
    box((7.6,.3,5.6),(0,.25,bz+5.5),clay('#45c1d6',.7,.8,0,.6),B,.1)
    for i in range(14): 
        a=i*math.tau/14; r=clay('#8fe0ea' if i%2 else '#5fcfe0',.7,.6,0); 
        if i%2: box((.55,.08,2.5),(1.45*math.sin(a),.07,bz+5.8+1.45*math.cos(a)),r,B,.05,rot=(0,a,0))
    box((8.1,.55,.4),(0,.1,bz+8.35),gold,B,.1)
    for x in (-3.9,3.9): box((.4,.55,5.7),(x,.1,bz+5.5),gold,B,.1)
    box((8.1,2.7,2.7),(0,-.75,bz+1.35),clay('#c4322c',.55,.5,.02),B,.14); box((8.3,2.9,.22),(0,-.75,bz+2.7),gold,B,.08); box((8.3,2.9,.22),(0,-.75,bz+.05),gold,B,.08)
    cr=clay('#fff4dc',.45,.3,.04); text('BIG BARRY',1.18,(0,-2.14,bz+1.75),cr,B,font=FB,ext=.09,bev=.03); text('PLUMBER',.72,(0,-2.14,bz+.75),clay('#ffd25a',.45,.3,.04),B,font=FB,ext=.07,bev=.025)
    P=barry((0,-.30,bz-.35),0,'happy',s=1.95,arms={'R':[(-1.0,-.25,1.75),(-1.02,-.5,2.35)],'L':[(1.0,-.25,1.75),(1.02,-.5,2.35)]}); P['root'].parent=B
    for k in ('legL','legR'):
        for o in P[k].children: o.hide_render=True
    for i in range(5): x=-3+i*1.5; tube([(x,.1,bz+8.5),(x,-1.2,bz+8.95),(x,-1.7,bz+8.7)],.05,dk,B); ball(.16,(x,-1.75,bz+8.6),emit('#ffe6b0',3),B,wob=0)
    return B,P
def house(loc,w,h,col,roof,rz=0):
    H=empty(loc,rot=(0,0,rz)); d=w*.85; box((w,d,h),(0,0,h/2),clay(col,.8,.8,0),H,.06); r=.62*w
    me=bpy.data.meshes.new('r'); a=w/2+.12; b=d/2+.12; me.from_pydata([(-a,-b,0),(a,-b,0),(a,b,0),(-a,b,0),(-a,0,r),(a,0,r)],[],[(0,1,5,4),(2,3,4,5),(0,4,3),(1,2,5),(3,2,1,0)]); me.materials.append(clay(roof,.8,.9,0)); o=bpy.data.objects.new('r',me); bpy.context.collection.objects.link(o); o.parent=H; o.location.z=h; q=o.modifiers.new('b','BEVEL'); q.width=.05; q.segments=3
    box((.2*w,.06,.42*h),(0,-d/2,.21*h),clay('#5a3a2a',.6,.4,0),H,.02)
    for x in (-.3,.3): box((.2*w,.06,.2*h),(x*w,-d/2,.68*h),emit('#ffd98a',.8),H,.02)
    box((.13*w,.13*w,.5*w),(.28*w,.1,h+.5*r),clay('#96544a',.8,.6,0),H,.02); return H
def tree(loc,s=1):
    T=empty(loc,s=s); tube([(0,0,0),(0,0,.5),(0,0,.9)],.1,clay('#6b4a30',.8,.6,0),T); [ball(r,(x,y,z),clay('#5da04c',.85,1,.03),T,wob=.05,seg=24) for r,x,y,z in ((.5,0,0,1.2),(.36,.3,.1,.95),(.34,-.3,-.05,1.0),(.33,.05,-.1,1.6))]
def van(loc,rotz,col,name,s=1,face=False):
    N=empty(loc,rot=(0,0,rotz),s=s); c=clay(col,.4,.4,.02,1,.5,.3); gl=gloss('#28384a',.1); wh=[]
    box((4.3,2.0,2.3),(-.35,0,1.75),c,N,.22); box((1.7,1.96,1.35),(2.35,0,1.27),c,N,.25); box((1.0,1.8,1.0),(1.75,0,2.3),gl,N,.2); box((.12,1.6,.35),(3.2,0,.9),clay('#e9e5da',.5,.3,0),N,.05)
    for sy in (-1,1): box((.75,.06,.7),(1.72,sy*.96,2.28),gl,N,.08); text(name,.62,(-.5,sy*1.03,2.05),clay('#fff4dc',.5,.3,0),N,rot=(pi/2,0,0 if sy<0 else pi),font=FB,ext=.03,bev=.01); text('PLUMBER',.34,(-.5,sy*1.03,1.45),clay('#fff4dc',.5,.3,0),N,rot=(pi/2,0,0 if sy<0 else pi),font=FB,ext=.02,bev=.008); ball(.14,(3.22,sy*.7,1.35),emit('#fff0c0',1.5),N,(.5,1,1))
    for x in (-1.6,2.1):
        for sy in (-1,1): W=empty((x,sy*.92,.52),N); wh.append(W); bk=lathe([(0,-.17),(.4,-.17),(.52,-.1),(.52,.1),(.4,.17),(0,.17)],clay('#23242a',.7,.5,0),W); bk.rotation_euler=(pi/2,0,0); [box((.1,.4,.55),(0,0,0),gloss('#c3c9d2',.3),W,.03,rot=(0,a,0)) for a in (0,pi/2)]
    return N,wh
def fountain(org,n=46,sp=1.0,h=4.6,r=.16,par=None):
    rg=random.Random(3); m=water(); w2=clay('#a9e2fa',.12,.2,.05,1,.7,.5); D=[(ball(r*rg.uniform(.6,1.35),(0,0,-30),w2 if i%4==0 else m,par,wob=.02,seg=16),rg.uniform(0,math.tau),rg.uniform(.15,1),rg.random(),rg.uniform(.75,1.1)) for i in range(n)]
    col=[ball(r*2.1,(0,0,-30),m,par,(1,1,1.6),wob=.05,seg=20) for i in range(7)]
    def f(t,k):
        for o,a,q,ph,hh in D:
            u=((t/1.05)+ph)%1; 
            if k<.03: o.scale=(.001,)*3; continue
            z=h*hh*k*4*u*(1-u); o.location=(org[0]+sp*q*2.3*u*math.cos(a)*k,org[1]+sp*q*1.5*u*math.sin(a)*k,org[2]+z); o.scale=(1,1,1+.6*abs(1-2*u))
        for i,o in enumerate(col):
            o.location=(org[0]+.05*math.sin(t*20+i*2),org[1],org[2]+i*.42*h/4.6*k); s=k*(1-.07*i)*(1+.12*math.sin(t*25+i*1.7)); o.scale=(max(.001,s),)*3
    return f
def street(day=True):
    ground(); clouds(); daylight(0,-1)
def hole(loc): return [box((.5+.2*(i%3),.3,.12),(loc[0]+.75*math.cos(i*.9),loc[1]+.5*math.sin(i*.9),loc[2]+.08),clay('#6b6d79',.8,.8,0),None,.03,rot=(.5*math.sin(i),.4*math.cos(i*2),i*.9)) for i in range(7)]
def puddle(loc,r): return lathe([(0,.05),(r*.8,.045),(r,.0)],water(),None,loc,sy=.6,wob=.05)
# -------------------------------------------------------- shots
def A(S):
    S(world='#86cdf2',ws=.85); box((80,80,.4),(0,10,-.2),clay('#7fb35c',.9,1,.02,.5),None,.01,wob=0); box((40,2.6,.1),(0,-5.2,.02),clay('#4a4d5a',.7,.7,0),None,.02); [box((.9,.16,.04),(-12+i*2,-5.2,.09),clay('#efe9d8',.6,.5),None,.01) for i in range(13)]; clouds(34); daylight(0,-1)
    B,P=board((0,1.5,0),0,1,2.4); rg=random.Random(4); wc=['#f0dcb8','#e8b98f','#d9e4e0','#f3e9d6','#c98f7a']; rc=['#b4473a','#7d413f','#4f6a86','#a45c34']
    pos=[(-4.7,-2.2),(-2.6,-2.9),(-.3,-2.7),(2.0,-3.0),(4.4,-2.3),(-6.2,1),(6.3,1),(-5.6,-7.8),(-3.4,-8.2),(3.3,-8.1),(5.4,-7.7),(-7.5,4),(7.6,4.5)]
    for i,(x,y) in enumerate(pos): house((x,y,0),rg.uniform(1.35,1.7),rg.uniform(1.0,1.4),wc[i%5],rc[i%4],rg.uniform(-.1,.1))
    for i,(x,y) in enumerate(((-3.7,-3.4),(-1.45,-3.7),(.9,-3.8),(3.2,-3.6),(-4.5,-7),(4.4,-6.9),(-1.9,-7.6),(1.9,-7.5),(5.8,-3))): tree((x,y,0),.75+.12*(i%3))
    vs=[van((0,-4.7,.05),0,'#4f8fd0','',.33),van((0,-5.7,.05),pi,'#e2902c','',.33)]
    b=barry((0,-7.4,0),pi,'happy',s=.46,arms={'R':[(-.9,-.1,2.3),(-1.05,-.2,3.0)],'L':[(.9,-.1,2.3),(1.05,-.2,3.0)]})
    light('AREA',(-6,-9,9),1500,'#fff0d0',4,(0,0,8)); light('AREA',(9,3,12),900,'#bfe0ff',4,(0,1,7)); C=cam((0,-22,6),(0,0,6.6),40,(0,-1.5,8),5.6)
    def p(t):
        x=frac('A',t); b['root'].location.z=.14*abs(math.sin(t*8)); b['armL'].rotation_euler=(0,.2*math.sin(t*12),0); b['armR'].rotation_euler=(0,-.2*math.sin(t*12),0)
        vs[0][0].location.x=-6+t*2.3; vs[1][0].location.x=6-t*1.9; look(P,.0,-.9*e(t,1.2,1.5)); blink(P,bl(t,1.15)); brows(P,.07*e(t,1.9,2.1)); cset(C,(1.3-1.3*x,-23.5+4*x,4.2+1.2*x),(0,0,6.9+.4*x),focus=(0,-1.5,8))
    return p
def B_(S):
    S(world='#86cdf2',ws=.85); street(); B,P=board((2.35,14,0),0,.74,5.3); [tree((x,12,0),1.5) for x in (-3.6,6.4)]; box((60,30,.3),(0,26.4,-.12),clay('#7fb35c',.9,1,.02,.5),None,.01,wob=0)
    b=barry((-.35,-.2,.1),.1,'smug',arms={'R':[(-1.0,-.3,1.5),(-.55,-.75,1.3)],'L':[(1.05,-.05,1.75),(1.12,-.3,2.45)]}); light('AREA',(-4,-6,6),700,'#fff0d8',3,(0,0,2.6)); light('AREA',(4,3,6),420,'#bfe0ff',3,(0,0,2.6))
    C=cam((.2,-8.8,2.6),(.3,0,3.4),40,(-.3,-.7,2.9),4)
    def p(t):
        x=frac('B',t); a=L("And that's his billboard."); g=e(t,a,a+.3); b['head'].rotation_euler=(-.10*g+jit(t,1),.06*math.sin(t*3),.05+.45*g*(1-e(t,Z("And that's his billboard."),Z("And that's his billboard.")+.25))); look(b,.8*g*(1-e(t,a+.9,a+1.1)),.5*g); b['armL'].rotation_euler=(-.35*g,.1*math.sin(t*9)*g,0); pr=e(t,L("Biggest one in town."),L("Biggest one in town.")+.2); b['root'].scale=(1+.03*pr,1,1+.03*pr); brows(b,.05+.05*pr*abs(math.sin(t*10))); blink(b,bl(t,ST['B']+.7,ST['B']+2.6))
        cset(C,(.2+.3*x,-9.3+1.1*x,2.3),(.3,0,3.55),focus=(-.3,-.7,2.9))
    return p
def C_(S):
    S(world='#86cdf2',ws=.85); street(); blocks(True,14.5); store((2.6,13.5,0),0,'THE BANK','#4a4f63','#d9c27a',None,['#cbbfa8','#bfb298','#d6cab4'],True,sg=.9,glow=0)
    N,wh=van((0,3.6,-.15),0,'#d8402f','BIG BARRY',1.0); sg=empty((-.5,-1.1,2.75),N,rot=(0,-.12,0)); box((2.0,.12,.95),(0,0,0),clay('#ffd25a',.5,.4,.02),sg,.06); text('SOLD',.8,(0,-.09,0),clay('#c4322c',.5,.3,0),sg,font=FB,ext=.05,bev=.02)
    b=barry((-1.0,-.6,.1),-.15,'happy',arms={'R':[(-1.0,-.1,1.55),(-.95,-.35,1.1)],'L':[(1.0,-.1,2.35),(1.1,-.2,3.05)]}); cash=empty((-.2,-.35,-.1),b['handR']); [box((.6,.05,.3),(0,-.03*i,-.25+.03*i),clay('#7fbf7a' if i%2 else '#a7d99c',.7,.4,0),cash,.02,rot=(0,.12*i-.2,0)) for i in range(5)]
    light('AREA',(-4,-6,6),650,'#fff0d8',3,(-.5,0,2.6)); C=cam((0,-9.4,2.9),(0,0,2.9),39,(-.9,-1,2.8),4)
    def p(t):
        x=frac('C',t); u=t-ST['C']; dx=.4+5.2*max(0,u-.55)**1.6; N.location.x=dx; N.location.z=-.15+.03*math.sin(t*30); N.rotation_euler=(0,-.05*e(u,.5,.7)*(1-e(u,1.0,1.3)),0)
        for w in wh: w.rotation_euler[1]=dx/.52
        b['armL'].rotation_euler=(0,.35*math.sin(t*11),0); f=e(u,1.5,1.85); b['head'].rotation_euler=(.12*f,.05,.45-.35*f); look(b,.8-.8*f,-.4*f); brows(b,.06-.03*f); b['root'].location.z=.1+.05*abs(math.sin(t*6)); cset(C,(.3-.2*x,-9.5+.8*x,2.9),(0,0,3.05),focus=(-.9,-1,2.8))
    return p
def D(S):
    S(world='#ffd9a0',ws=.8); street(); blocks(True,14); N,wh=van((1.0,4.2,-.15),.0,'#f2bd2c','TINA',.95); 
    n=tina((-.35,.2,.1),.08,'happy',arms={'R':[(-.85,-.1,1.55),(-.75,-.55,2.05)],'L':[(.82,-.3,1.5),(.6,-.85,1.7)]}); w=wrench(*held(n,'R',(-.75,-.55,2.05),(-.02,-.2,.25),.95),(0,-.15,0),1.05)
    ph=phone(None,(.98,-1.9,-4),(-.12,.06,-.14),.57); T3('plumber near me',.17,(0,-.15,1.55),'#20242a',ph); box((1.75,.05,.36),(0,-.12,1.55),emit('#ffffff',.8),ph,.12,wob=0); ac=adcard(ph,.62,1); [box((1.7,.05,.13),(0,-.13,-.35-.32*i),emit('#ffffff',.55),ph,.04,wob=0) for i in range(5)]
    light('AREA',(-4,-6,6),650,'#fff0d8',3,(0,0,2.6)); light('AREA',(4,3,6),420,'#ffc58a',3,(0,0,2.6)); C=cam((0,-8.6,2.9),(0,0,3.0),40,(-.3,-.6,2.9),3.5)
    def p(t):
        x=frac('D',t); a=L("Just a little Google ad."); q=pop(t,a-.05,.45); ph.location.z=-3+4.95*min(1.05,q); s=1+.10*math.sin(max(0,min(1,(t-a-.45)/.3))*pi); ac.scale=(s,s,s); nb=L("No billboard."); k=e(t,nb,nb+.2)*(1-e(t,a-.1,a+.1)); 
        n['head'].rotation_euler=(.04*k+jit(t,1),.05*math.sin(t*3),.05+.18*k*math.sin((t-nb)*13)+.25*e(t,a,a+.25)); look(n,.75*e(t,a,a+.2),-.5*e(t,a,a+.2)); w.rotation_euler=(0,-.15+.15*math.sin(t*6),0); brows(n,.05*e(t,a+.3,a+.5)); blink(n,bl(t,ST['D']+.8,a-.1)); n['root'].location.z=.1+.02*abs(math.sin(t*5)); cset(C,(.2*x,-8.9+.9*x,2.9),(.12*x,0,3.05),focus=(-.1,-.9,2.9))
    return p
def E_(S):
    S(world='#d8402f',ws=.55); box((40,.3,30),(0,5,8),clay('#e2902c',.8,.6,0),None,.01,wob=0); [box((.9,.1,14),(3.2*math.sin(i*pi/8)*1.6,4.7,3+3.2*math.cos(i*pi/8)*1.6),clay('#f0b43c',.8,.6,0),None,.04,rot=(0,i*pi/8,0)) for i in range(8)]
    b=barry((0,0,0),0,'happy',arms={'R':[(-1.05,-.2,1.55),(-.5,-.8,1.4)],'L':[(1.05,-.2,1.55),(.5,-.8,1.4)]}); tr=[ball(.07,(0,0,-9),water(),b['head'],(1,1,1.4),wob=0,seg=14) for i in range(6)]
    light('AREA',(-3.5,-6,6),620,'#fff0d8',2.5,(0,0,3)); light('AREA',(4,2,5),420,'#ffb870',2,(0,0,3)); C=cam((0,-7,3),(0,0,3.3),44,(0,-.6,3),3)
    def p(t):
        u=t-ST['E']; h=abs(math.sin(u*13)); b['head'].rotation_euler=(-.16-.06*h,.10*math.sin(u*5),.08*math.sin(u*4)); talk(b,.65+.35*h); b['root'].location.z=.09*h; b['root'].rotation_euler=(-.04,.03*math.sin(u*6.5),0); blink(b,u>.35); b['tache'].location.z=.03*h
        for i,o in enumerate(tr): c=((u*1.6+i/6)%1); sx=1 if i%2 else -1; o.location=(sx*(.45+.5*c),-.5,.72+.35*c-1.3*c*c)
        x=frac('E',t); cset(C,(0,-7.4+1.2*x,2.9),(0,0,3.45),focus=(0,-.6,3))
    return p
def F(S):
    S(world='#86cdf2',ws=.85); street(); B,P=board((0,9.5,0),0,.8,2.6); [tree((x,8.5,0),1.3) for x in (-3.9,3.9)]; org=(0,2.0,-.1); hl=hole(org); pd=puddle((0,2.0,-.16),2.6); f=fountain(org,95,1.1,4.6,.13); mh=lathe([(0,0),(.7,0),(.72,.08),(.6,.13),(0,.14)],clay('#4a4d5a',.5,.5,0),None,(0,2,-.12))
    b=L("a pipe bursts."); fk=folk(3,(-1.7,.3,.1),rotz=-.9,mood='shock',phone=False,arms={}); f2=folk(2,(1.75,.5,.1),rotz=.9,mood='shock')
    light('AREA',(-5,-5,8),900,'#fff0d8',3,(0,4,4)); C=cam((0,-10.5,2.6),(0,5,4.4),40,(0,2,2),5)
    def p(t):
        x=frac('F',t); k=e(t,b-.04,b+.22); f(t,k); s=max(.001,e(t,b,b+.8)); pd.scale=(s,s,1); r=e(t,b-.8,b-.05)*(1-k); mh.location=(.05*math.sin(t*50)*r,2,-.12+.12*r*abs(math.sin(t*31))+(max(0,7*(t-b)-6*(t-b)**2) if t>b else 0)); mh.rotation_euler=(8*max(0,t-b),3*max(0,t-b),0) if t>b else (0,0,.0)
        for o in hl: o.scale=(max(.001,k),)*3
        for q,sx in ((fk,-1),(f2,1)): q['root'].location.x=sx*(1.55+.12*k); q['root'].rotation_euler[1]=-sx*-.12*k; q['root'].location.z=.1+.35*math.sin(pi*min(1,max(0,(t-b)/.4))); talk(q,.8*k); q['head'].rotation_euler=(.12*r,0,sx*.2*r)
        sh=.07*math.exp(-3*max(0,t-b))*(t>b); cset(C,(jit(t,5,1)*sh,-11+.9*x,2.4+jit(t,6,1)*sh),(0,5,4.5),focus=(0,2,2))
    return p
def G(S):
    S(world='#86cdf2',ws=.75); street(); B,P=board((0,10.5,0),0,.8,3.6); org=(.1,4.8,-.1); hole(org); puddle((0,2.6,-.14),4.2); f=fountain(org,85,1.6,5.2,.13); rn=random.Random(9); dr=[(ball(.07,(0,0,-9),water(),None,(1,1,1.7),wob=0,seg=12),rn.uniform(-2.6,2.6),rn.uniform(-1.2,2.5),rn.random()) for i in range(46)]
    arm={'L':[(.75,-.45,1.5),(.38,-.88,1.95)],'R':[(-.74,-.1,1.5),(-.7,-.35,1.05)]}; Q=[folk(i,(x,y,.0),rotz=r,s=.95,mood='shock',phone=True,arms=arm) for i,x,y,r in ((0,-1.45,-.2,.2),(3,0,-.7,0),(2,1.45,-.2,-.2),(1,-.8,1.5,.1),(4,.85,1.6,-.1))]; phs=[[o for o in q['handL'].children][-2:] for q in Q]
    light('AREA',(-4,-6,6),700,'#fff0d8',3,(0,0,2.6)); C=cam((0,-9.6,3),(0,0,3.3),40,(0,-1,2.7),4); a=L("They all get their phones out."); nl=L("And nobody looks up.")
    def p(t):
        x=frac('G',t); f(t,1)
        for i,q in enumerate(Q):
            up=pop(t,a+.10*i,.3) if t>=a+.10*i else 0; g=min(1,max(0,up)); q['armL'].rotation_euler=(.85*(1-g),0,0); [setattr(o,'scale',(max(.001,g),)*3) for o in phs[i]]; q['head'].rotation_euler=(.10+.14*g,0,(1-g)*.35*math.sin(t*6+i*2)); look(q,.2*g,-.8*g); q['root'].location.z=.06*abs(math.sin(t*7+i))*(1-g); q['root'].rotation_euler[1]=.05*math.sin(t*9+i)*(1-g); talk(q,.6*(1-g)); brows(q,-.06*g)
        for o,X,Y,ph in dr: c=(t*1.3+ph)%1; o.location=(X,Y-1.6,6.6*(1-c))
        look(P,.0,-.9); cset(C,(0,-10+1.1*x,3),(0,0,3.45),focus=(0,-1,2.7))
    return p
def H(S):
    S(world='#0f4a4a',ws=.6); box((40,.3,30),(0,4,8),clay('#1aa6a0',.8,.6,0),None,.01,wob=0); ph=phone(None,(0,0,2.55),(-.05,0,0),1.12)
    box((1.8,.08,.42),(0,-.13,1.5),emit('#ffffff',.8),ph,.16,wob=0); full='emergency plumber near me'; tx=T3(full,.128,(0,-.18,1.5),'#20242a',ph); ac=adcard(ph,.62,1); gr=[box((1.75,.06,.42),(0,-.13,-.45-.58*i),emit('#ffffff',.55),ph,.06,wob=0) for i in range(3)]
    n=tina((0,.35,.7),0,'happy',s=.86,arms={'R':[(-.9,-.1,1.9),(-1.0,-.35,2.6)],'L':[(.9,-.1,1.9),(1.0,-.35,2.6)]}); w=wrench(n['handR'],(0,-.16,-.25),(2.6,0,0),1); sts=[star(.16,(0,0,-9),clay('#f5b82e',.3,.2,.05)) for i in range(12)]
    light('AREA',(-3.5,-6,6),560,'#fff0d8',3,(0,0,3)); light('AREA',(4,1,6),420,'#45D9D1',2,(0,0,3)); C=cam((0,-8.6,3),(0,0,3.3),40,(0,-.3,3),3); a=L("Emergency plumber, near me."); b=L("And up pops Tina.")
    def p(t):
        x=frac('H',t); k=int(max(0,min(1,(t-a)/(Z("Emergency plumber, near me.")-a-.15)))*len(full)); tx.data.body=full[:k]+('|' if int(t*6)%2 or k<len(full) else ''); r=pop(t,b-.25,.3); ac.scale=(max(.001,r),)*3; [setattr(o,'scale',(1,1,1) if t>b-.3 else (.001,)*3) for o in gr]
        q=pop(t,b+.12,.42); on=t>b+.1; n['root'].scale=(.86*q,)*3 if on else (.001,)*3; n['root'].location=(0,.45,.7+1.35*q); n['armR'].rotation_euler=(0,.2*math.sin(t*10),0); n['armL'].rotation_euler=(0,-.25*math.sin(t*10),0); talk(n,.8 if on else 0); n['head'].rotation_euler=(0,.07*math.sin(t*7),0)
        ph.location.z=2.55-.95*e(t,b,b+.3); 
        for i,s in enumerate(sts): c=t-b-.15; an=i*math.tau/12; s.location=(3.0*c*math.cos(an),-.6,3.6+3.2*c*math.sin(an)-1.5*c*c); s.scale=(max(.001,1-c/.9),)*3 if c>0 else (.001,)*3; s.rotation_euler=(c*5,c*4+i,0)
        cset(C,(0,-7.0-1.4*e(t,b,b+.4)+.6*x,3.1),(0,0,3.3+.1*x),focus=(0,-.3,3))
    return p
def I(S):
    S(world='#86cdf2',ws=.85); street(); B,P=board((0,11.5,0),0,.8,3.8); org=(1.0,.2,-.1); f=fountain(org,80,.8,3.9,.12); hole(org); puddle((0,1.2,-.14),3.6); pp=lathe([(.0,0),(.28,0),(.28,.55),(.38,.55),(.38,.75),(.0,.76)],gloss('#b9772e',.25),None,(1.0,.2,-.1))
    n=tina((-.55,-.1,.0),.35,'happy',arms={'R':[(-.8,-.2,1.5),(-.6,-.75,1.75)],'L':[(.85,-.45,1.55),(1.05,-1.0,1.35)]}); w=wrench(n['handL'],(0,-.14,-.3),(2.9,0,0),1.05); mp=phone(*held(n,'R',(-.6,-.75,1.75),(-.05,-.22,.32),.95),(-.1,0,.1),.25); ball(.62,(0,-.13,.2),clay('#2fb457',.4,.3,.02),mp,(1,.2,1),wob=.01); tube([(-.27,-.3,.42),(-.18,-.31,.1),(.05,-.31,-.03),(.28,-.3,-.03)],.09,clay('#ffffff',.5,.2,0),mp,[1.5,.8,.8,1.5])
    Q=[folk(i,(x,y,.0),rotz=r,s=.9,arms={'R':[(-.85,-.1,2.3),(-1.0,-.15,2.9)],'L':[(.85,-.1,2.3),(1.0,-.15,2.9)]},phone=False) for i,x,y,r in ((0,-1.9,3.2,.15),(3,-.5,4,0),(2,1.0,3.7,-.1),(4,2.3,3.1,-.2))]
    ic=[]; 
    for i in range(6): I0=empty((0,0,-20)); ball(.36,(0,0,0),clay('#2fb457',.4,.3,.02),I0,(1,.35,1),wob=.01); tube([(-.15,-.15,.13),(-.10,-.16,-.06),(.03,-.16,-.13),(.16,-.15,-.13)],.055,clay('#ffffff',.5,.2,0),I0,[1.5,.8,.8,1.5]); ic.append(I0)
    light('AREA',(-4,-6,6),700,'#fff0d8',3,(0,0,2.6)); light('AREA',(4,3,6),380,'#bfe0ff',3,(0,0,2.6)); C=cam((0,-8.8,3),(0,0,3.1),40,(-.4,-.6,2.8),3.5); fx=L("She fixes it."); rg=L("And her phone does not stop ringing.")
    def p(t):
        x=frac('I',t); en=e(t,ST['I'],ST['I']+.4); n['root'].location=(-.55-2.4*(1-en),-.1,.12*abs(math.sin((t-ST['I'])*12))*(1-en)); k=1-e(t,fx+.25,fx+.6); f(t,k); tw=math.sin((t-fx)*16)*(fx<t<fx+.6); n['armL'].rotation_euler=(.1*tw,.25*tw,.2*tw); r=t>rg-.05; g=e(t,rg-.1,rg+.15); n['armR'].rotation_euler=(-.55*g,0,-.25*g); mp.rotation_euler=(.35*g-.1,.2*math.sin(t*45)*r,.1+.2*g); mp.scale=(.25*max(.001,g),)*3
        n['head'].rotation_euler=(.1*(1-g),.05*math.sin(t*4),-.05-.45*g*(1-e(t,rg+1.0,rg+1.3))); look(n,(.6*(1-g)-.7*g)*(1-e(t,rg+1.0,rg+1.3)),-.6*(1-e(t,rg+1.0,rg+1.3))); brows(n,.07*g); talk(n,.7*e(t,rg+1.1,rg+1.3)); blink(n,bl(t,rg+.95))
        for i,q in enumerate(Q): c=1-k; q['root'].location.z=.2*abs(math.sin(t*7+i))*c; q['armL'].rotation_euler=(1.6*(1-c),.2*math.sin(t*11+i)*c,0); q['armR'].rotation_euler=(1.6*(1-c),-.2*math.sin(t*11+i)*c,0); talk(q,.7*c)
        for i,o in enumerate(ic): u=t-rg-.05-.24*i; a=-1.0+(i%3)*1.05; s=pop(u,0,.25) if 0<u else .001; o.scale=(s,)*3; o.location=(a+.12*math.sin(t*5+i),-1.2,4.45+(i//3)*.62+.05*math.sin(t*4+i)) if u>0 else (0,0,-20); o.rotation_euler=(0,.25*math.sin(t*28+i),0)
        cset(C,(.05,-9.2+.8*x,3),(0,0,3.3),focus=(-.4,-.6,2.8))
    return p
def J(S):
    S(world='#5f79b8',ws=.45); ground(); nightsky(); B,P=board((0,10,0),0,.8,3.3); [tree((x,9,0),1.3) for x in (-3.8,3.9)]
    b=barry((-.1,.0,-.15),.0,'sad',arms={'R':[(-1.0,-.35,1.5),(-.35,-.95,1.5)],'L':[(1.0,-.35,1.5),(.35,-.95,1.55)]}); mp=phone(b['root'],(0,-1.3,1.5),(-.4,0,0),.34); T3('0',1.7,(0,-.16,.3),'#c4322c',mp); T3('missed',.42,(0,-.16,-.8),'#20242a',mp); T3('calls',.42,(0,-.16,-1.25),'#20242a',mp)
    tw=empty((-3,2.4,.45)); [tube([(.42*math.cos(i*2.4+q)*math.cos(i*1.3),.42*math.sin(i*2.4+q),.42*math.cos(i*2.4+q)*math.sin(i*1.3)) for q in (0,.9,1.8,2.7,3.6)],.03,clay('#b98d4f',.8,.6,.02),tw) for i in range(16)]
    light('AREA',(-4.5,-6,5.5),430,'#9fbcff',2.5,(-.1,-.3,2.6)); light('AREA',(3,-5,3),220,'#ffc58a',2,(0,-.3,2.6)); light('AREA',(0,3,12),700,'#ffe0a8',4,(0,9,7)); C=cam((0,-9,2.9),(0,0,3.1),40,(0,-.8,2.6),3.5)
    def p(t):
        x=frac('J',t); u=t-ST['J']; tx=-3.4+u*3.0; tw.location=(tx,2.4,.4+.35*abs(math.sin(tx*1.6))); tw.rotation_euler=(0,tx*2,0); c=L("Not one call."); h=e(t,c,c+.3); b['head'].rotation_euler=(.16-.14*h+jit(t,1),.06*h,0); b['head'].location.z=2.42-.1*h; look(b,0,-.8+.8*h); blink(b,bl(t,c-.1,c+.75)); mp.rotation_euler=(-.4,.12*math.sin(u*30)*(.25<u<.55),0); cset(C,(0,-9.3+1.0*x,2.9),(0,0,3.1),focus=(0,-.8,2.6))
    return p
def kitchen(S):
    S(world='#ffe9cf',ws=.42); box((14,.3,9),(0,3,4),clay('#cfe3d6',.8,.6,0),None,.02,wob=0); [box((.76,.1,.56),(-5.6+c*.8,2.82,1.6+r*.6),clay('#fbf4e4' if (r+c)%2 else '#8fc3b4',.3,.3,.03),None,.05,wob=.01) for r in range(4) for c in range(15)]
    wd=clay('#e6a860',.6,.5,.02); 
    for x in (-2.6,-1.1,1.6,3.1): box((1.4,.9,1.6),(x,2.4,.9),wd,None,.07); box((1.4,.6,1.3),(x,2.5,5.1),wd,None,.07); ball(.07,(x+.45,2.15,4.75),gloss('#c3c9d2',.2)); ball(.07,(x+.45,1.9,1.4),gloss('#c3c9d2',.2))
    box((8,1.1,.16),(0,2.35,1.78),clay('#fbf3e0',.4,.4,.03),None,.05); tube([(.25,2.6,1.8),(.25,2.55,2.75),(.25,2.1,2.9),(.25,1.9,2.55)],.08,gloss('#c3c9d2',.15)); box((1.5,.14,1.5),(.25,2.78,4.6),emit('#33508f',.5),None,.05); [box((.08,.2,1.5) if i else (1.5,.2,.08),(.25,2.7,4.6),clay('#fbf3e0',.5,.4,0),None,.02) for i in (0,1)]
    f=fountain((.25,1.9,2.2),34,.55,1.9,.12); wt=box((14,12,.5),(0,-3,.0),water(),None,.02,wob=0); g=wt.modifiers.new('sd','SUBSURF'); g.subdivision_type='SIMPLE'; g.levels=g.render_levels=6; tx=bpy.data.textures.new('cl','CLOUDS'); tx.noise_scale=.8; d=wt.modifiers.new('d','DISPLACE'); d.texture=tx; d.strength=.16; d.direction='Z'; d.texture_coords='OBJECT'; eo=empty((0,0,0)); d.texture_coords_object=eo
    dk=empty((1.7,-1.6,1.3)); y=clay('#ffd23c',.4,.3,.08); ball(.34,(0,0,.1),y,dk,(1.25,1,.8)); ball(.22,(-.25,0,.5),y,dk); box((.22,.2,.08),(-.5,0,.46),clay('#ef7c2a',.4,.3,.03),dk,.03); ball(.035,(-.36,-.17,.56),gloss('#0c0a0a',.1),dk,wob=0,seg=12)
    pn=empty((-1.7,-.9,1.3)); lathe([(0,0),(.4,0),(.44,.1),(.44,.36),(.4,.36),(.38,.06),(0,.05)],clay('#c4322c',.35,.3,.02),pn); tube([(.42,0,.3),(.8,0,.36),(1.1,0,.38)],.05,clay('#23242a',.5,.3,0),pn)
    lamps(3,.8,y=.2,z=6.0); light('AREA',(-3.5,-6,5.5),420,'#fff0d8',3,(0,0,2.6)); light('AREA',(3.6,-3,5),240,'#9fd8ff',2,(0,0,2.6))
    def fl(t,lv,dx=1.65):
        f(t,1); wt.location.z=lv-.25; eo.location=(t*.6,t*.35,t*.5); dk.location=(dx+.12*math.sin(t*1.5),-1.6,lv+.05+.07*math.sin(t*3)); dk.rotation_euler=(.08*math.sin(t*2.3),.12*math.sin(t*3),.5*math.sin(t*.8)); pn.location=(-1.75+.1*math.sin(t*1.2),-1.0,lv-.1+.06*math.sin(t*2.6+1)); pn.rotation_euler=(.1*math.sin(t*2.1),.1*math.sin(t*2.7),t*.3)
    return fl
def K(S):
    fl=kitchen(S); b=barry((0,-.1,0),.05,'shock',arms={'R':[(-1.05,-.1,2.1),(-.85,-.35,2.85)],'L':[(1.05,-.1,2.1),(.85,-.35,2.85)]}); C=cam((0,-9,3.2),(0,0,3.2),40,(0,-.6,3),3); a=L("And his own kitchen's underwater.")
    def p(t):
        x=frac('K',t); fl(t,1.15); en=e(t,ST['K'],ST['K']+.75); b['root'].location=(-2.7*(1-en),-.1,.06*abs(math.sin(t*7))*(1-en)); g=e(t,a,a+.2); b['armR'].rotation_euler=(1.5*(1-g),.12*math.sin(t*22)*g,0); b['armL'].rotation_euler=(1.5*(1-g),-.12*math.sin(t*22)*g,0); b['head'].rotation_euler=(.05,0,.45*math.sin((t-a)*5)*(1-g)+.12*math.sin(t*13)*g); talk(b,.95*g); brows(b,.1*g); look(b,.7*math.sin(t*5)*(1-g),-.6*(1-g)); cset(C,(0,-9.6+2.2*x,3.2),(0,0,3.3),focus=(0,-.6,3))
    return p
def Lx(S):
    fl=kitchen(S); b=barry((0,-.1,0),.0,'sad',arms={'R':[(-1.0,-.1,1.6),(-1.0,-.55,1.95)],'L':[(1.0,-.3,1.65),(.62,-.95,2.05)]}); mp=phone(*held(b,'L',(.62,-.95,2.05),(.02,-.12,.25),1.28),(.45,0,pi+.55),.22); C=cam((0,-7.8,3.1),(0,0,3.3),40,(0,-.6,3),3); a=L("So he gets his phone out.")
    def p(t):
        x=frac('Lx',t); fl(t,1.25); q=min(1,max(0,pop(t,a,.35))) if t>a else 0; b['armL'].rotation_euler=(1.1*(1-q),0,0); mp.scale=(.22*max(.001,q),)*3; u=t-ST['Lx']; b['head'].rotation_euler=(.06+.12*q,.0,(.38*math.sin(u*5.5)*(1-q)-.0)+.2*q); look(b,.8*math.sin(u*5.5)*(1-q)+.6*q,-.6*q); b['armR'].rotation_euler=(.25*q,.25*(1-q)*math.sin(u*5.5),0); brows(b,.02); blink(b,bl(t,a-.15,a+.9)); cset(C,(0,-8.4+.9*x,3.1),(0,0,3.35),focus=(0,-.6,3))
    return p
def M(S):
    fl=kitchen(S); b=barry((-1.08,-.1,0),.35,'shock',arms={'R':[(-1.0,-.1,1.6),(-.95,-.45,1.75)],'L':[(.95,-.3,1.55),(.6,-.85,1.8)]},s=.97); n=tina((.92,-.3,0),-.2,'smug',arms={'L':[(.8,-.2,1.6),(.8,-.65,2.05)],'R':[(-.85,-.25,1.6),(-.55,-.75,1.65)]}); w=wrench(*held(n,'L',(.8,-.65,2.05),(.02,-.2,.25),.95),(0,.12,0),1.0); C=cam((0,-8.8,3.1),(0,0,3.2),37,(0,-.6,3),3.5)
    def p(t):
        x=frac('M',t); fl(t,1.25,-.05); s=ST['M']; en=pop(t,s+.35,.45) if t>s+.35 else 0; n['root'].location=(.92+3.2*(1-min(1.04,en)),-.3,.03*math.sin(t*4)); w.rotation_euler=(0,.12+.2*math.sin(t*8),0); dk_=.0; g=e(t,s+.45,s+.65); b['head'].rotation_euler=(.02,0,.05+.55*g); look(b,.8*g,.1); talk(b,.55*g*(1-e(t,s+1.3,s+1.5))); brows(b,.08*g); d=e(t,s+1.35,s+1.7); b['head'].location.z=2.42-.12*d; n['head'].rotation_euler=(0,.06,-.35+.35*d); look(n,-.8*(1-d),0); brows(n,.09*(math.sin(t*14)>0)*d); blink(n,bl(t,s+1.25)); blink(b,bl(t,s+1.4)); cset(C,(0,-9.2+1.0*x,3.1),(.05,0,3.3),focus=(0,-.6,3))
    return p
def N(S):
    S(world='#0e2f36',ws=.5); box((40,40,.2),(0,0,-.1),clay('#0f4a4a',.6,.6,0),None,.01,wob=0); box((40,.3,30),(0,7,10),clay('#0c3a3d',.8,.6,0),None,.01,wob=0)
    n=tina((-1.0,0,0),.12,'happy',arms={'L':[(.85,-.4,1.45),(.72,-1.0,1.5)]}); b=barry((1.12,.35,0),-.15,'happy',arms={'R':[(-1.0,-.05,1.5),(-.85,-.4,1.15)]},s=.97); mp=phone(*held(n,'L',(.72,-1.0,1.5),(.12,-.32,.35),.95),(-.05,.06,-.08),.32); adcard(mp,.3); [box((1.7,.05,.2),(0,-.13,-.65-.4*i),emit('#ffffff',.55),mp,.04,wob=0) for i in range(3)]
    bk=empty((0,-.1,-.6),b['handR']); lathe([(0,0),(.26,0),(.34,.5),(.32,.5),(.24,.05),(0,.05)],clay('#8f98a5',.35,.3,0),bk,(0,0,-.1)); 
    light('AREA',(-3.5,-7,6),900,'#ffe6c8',3,(0,0,2)); light('AREA',(4,3,6),750,'#45D9D1',2,(0,0,2.6)); light('AREA',(-4.5,3,5),260,'#ffb870',2,(0,0,2.6)); C=cam((.1,-9.6,2.3),(.1,0,1.72),38,(0,-.5,2.6),4)
    def p(t):
        u=t-ST['N']; dc=math.exp(-u*.5); n['root'].location.z=.14*abs(math.sin(u*5.2))*dc; b['root'].location.z=.10*abs(math.sin(u*5.2+.8))*dc; n['armL'].rotation_euler=(0,0,.08*math.sin(u*5)); n['head'].rotation_euler=(0,.07*math.sin(u*4),.05); b['head'].rotation_euler=(0,-.06*math.sin(u*4),.35-.35*e(u,.9,1.2)); look(b,-.6*(1-e(u,.9,1.1)),0); blink(n,bl(u,1.2,3.4)); blink(b,bl(u,.95,2.7)); talk(n,.6)
    return p
HF.SH=SH; HF.END=END; HF.FN=dict(A=A,B=B_,C=C_,D=D,E=E_,F=F,G=G,H=H,I=I,J=J,K=K,Lx=Lx,M=M,N=N)
if __name__=='__main__':
    m=sys.argv[1]; W=int(sys.argv[2]); spp=int(sys.argv[3]); out=os.path.abspath(sys.argv[4]); os.makedirs(out,exist_ok=True); NF=int(round(END*FPS))
    if m=='stills': HF.run([(int(round(float(x)*FPS)),round(float(x)*FPS)/FPS) for x in sys.argv[5].split(',')],W,spp,out+'/%04d.jpg')
    else:
        a,b=[int(x) for x in m.split('/')]; q=[(i,i/FPS) for i in range(NF)]; HF.run(q[NF*a//b:NF*(a+1)//b],W,spp,out+'/%04d.jpg')
