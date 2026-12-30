# original score for the match day reel: a brassy Saturday football theme (march in Bb, brass stabs, snare, timpani), stadium crowd
# that groans and roars with the story, referee whistles, a slowed replay, and effects. writes music.wav and fx.wav
import re,json,math
TLj=json.load(open('timing.json')); END=math.ceil((TLj['end']+1.0)*12)/12
src=open('../clay-hassan/sound.py').read(); head=src.split('B=60/112')[0].replace('DUR=47.9',f'DUR={END+.1:.2f}').replace('default_rng(5)','default_rng(1966)'); exec(head)
exec(src.split('# ---------------- effects\n')[1].split("add(X,whoo(.35),0,.35)")[0])
TL={o[0]:o[1:] for o in TLj['lines']}; L=lambda k:TL[k][0]; E=lambda k:TL[k][1]
fs=open('film.py').read(); BL=eval(re.search(r'^BL=(\[.*?\])\n',fs,re.S|re.M).group(1))
S={n:(0 if k is None else math.floor((L(k)-.12)*12)/12) for n,k in BL}; NX={n:(S[BL[i+1][0]] if i+1<len(BL) else END) for i,(n,_) in enumerate(BL)}
B=60/128
def brass(n,d,g=1,br=1.0):
    t=T(d+.12); y=np.zeros(len(t))
    for dt in (-.005,0,.006): f=m(n)*(1+dt)*(1+.004*np.sin(2*np.pi*5.5*t)*np.minimum(1,t/.3)); y+=2*((np.cumsum(np.full(len(t),f))/SR)%1)-1
    env=np.minimum(1,t/.03)*np.minimum(1,np.maximum(0,(d+.12-t)/.12)); y=y/3*env
    lp=filt(y,None,900*br); hi=filt(y,None,3200*br)*np.exp(-t*6)
    return (lp+.6*hi)*g
def snare(): t=T(.22); return filt(rng.standard_normal(len(t)),900,8000)*np.exp(-t*20)*.8+np.sin(2*np.pi*190*t)*np.exp(-t*30)*.5
def roll(t0,t1,g=.2,cres=True):
    n=int((t1-t0)/.055)
    for i in range(n): add(M,snare(),t0+i*.055,g*(.4+.6*i/max(1,n)) if cres else g,.1)
def timp(n=46,d=1.2): t=T(d); return np.sin(2*np.pi*np.cumsum(m(n)*(1+.06*np.exp(-t*20)))/SR)*np.exp(-t*3.2)*np.minimum(1,t/.004)
def cym(d=1.6): t=T(d); return filt(rng.standard_normal(len(t)),3500,12000)*np.exp(-t*2.6)*.5
def glock(n,d=.8): return ding(m(n),d)
MEL=[[(0,70,.5),(.5,74,.5),(1,77,1),(2,77,.5),(2.5,79,.5),(3,77,1)],[(0,75,.5),(.5,74,.5),(1,72,1),(2,74,.5),(2.5,72,.5),(3,70,1)],
     [(0,70,.5),(.5,74,.5),(1,77,1),(2,82,1),(3,81,.5),(3.5,79,.5)],[(0,77,1.5),(1.5,75,.5),(2,74,1),(3,72,.5),(3.5,74,.5)]]
CH=[[(58,62,65)]*2,[(63,67,70),(65,69,72)],[(58,62,65),(55,58,62)],[(63,67,70),(65,69,72)]]
def theme(t0,t1,g=.5,drums=1.0,mel=True,start=0,br=1.0):
    t=t0; i=start
    while t<t1-.1:
        bar=i%4
        if mel:
            for q,n,d in MEL[bar]:
                if t+q*B<t1-.05: add(M,brass(n,min(d*B*.92,t1-t-q*B),1,br),t+q*B,g*.55,-.15); add(M,brass(n-12,min(d*B*.92,t1-t-q*B),1,br*.8),t+q*B,g*.25,.2)
        for h,cc in enumerate(CH[bar]):
            for q in (0,1):
                tt=t+(h*2+q)*B
                if tt<t1-.05:
                    for n in cc: add(M,brass(n-12,B*.45,1,.7),tt+.5*B,g*.16,.35)
                    add(M,bass(m(cc[0]-24),.45),tt,g*.7)
        if drums:
            for q in range(4):
                tt=t+q*B
                if tt<t1-.05: add(M,dum(),tt,.55*g*drums) if q%2==0 else add(M,snare(),tt,.4*g*drums,.1)
                for h in (0,.5):
                    if tt+h*B<t1-.05: add(M,shk(),tt+h*B,.12*g*drums,.4)
        t+=4*B; i+=1
def stab(t,ch=(58,62,65,70),g=.5,d=.35):
    for n in ch: add(M,brass(n,d,1,1.3),t,g*.3,-.2+.1*(n%5)); add(M,brass(n-12,d,1,1.0),t,g*.2,.2)
    add(M,timp(46),t,g*.8); add(M,dum(),t,g*.6)
def trombone(t,a=58,b=50,d=.9,g=.3):
    tt=T(d); f=m(a)*(m(b)/m(a))**np.minimum(1,np.maximum(0,(tt-d*.35)/(d*.6)))*(1+.012*np.sin(2*np.pi*6*tt)); y=2*((np.cumsum(f)/SR)%1)-1; y=filt(y,None,1100)*np.minimum(1,tt/.03)*np.minimum(1,(d-tt)/.1); add(M,y,t,g,.1)
# ---------------- crowd and effects
def crowd(d,lvl=1.0,bright=1.0,seed=0):
    t=T(d); r=np.random.default_rng(seed); n=filt(r.standard_normal(len(t)),250,2400*bright); am=1+.5*filt(r.standard_normal(len(t)),None,3); am=np.maximum(.2,am)
    babble=filt(r.standard_normal(len(t)),400,1200)*np.abs(np.sin(2*np.pi*np.cumsum(3+2*np.abs(filt(r.standard_normal(len(t)),None,1)))/SR))
    return (n*.6+babble*.8)*am*lvl*np.minimum(1,t/.4)*np.minimum(1,np.maximum(0,(d-t)/.5))
def roar(d=2.6,g=1): t=T(d); env=np.minimum(1,t/.12)*np.exp(-np.maximum(0,t-.5)*1.1); return filt(rng.standard_normal(len(t)),300,5000)*env*g+filt(rng.standard_normal(len(t)),150,900)*env*g*.6
def groan(d=1.4,g=1):
    t=T(d); f=520*(1-.35*t/d); y=filt(rng.standard_normal(len(t)),200,1400); y=y*(1+.8*np.sin(2*np.pi*np.cumsum(f)/SR*.0))
    from scipy.signal import iirpeak
    b,a=iirpeak(450,3,fs=SR); y2=lfilter(b,a,rng.standard_normal(len(t)))*.3; b,a=iirpeak(800,3,fs=SR); y2+=lfilter(b,a,rng.standard_normal(len(t)))*.2
    env=np.minimum(1,t/.15)*np.minimum(1,np.maximum(0,(d-t)/.6)); return (y*.4+y2)*env*g
def whistle(d=.5,f=2900): t=T(d); y=np.sin(2*np.pi*np.cumsum(f*(1+.04*np.sin(2*np.pi*38*t)))/SR)*(.75+.25*np.sin(2*np.pi*38*t)); return y*np.minimum(1,t/.01)*np.minimum(1,np.maximum(0,(d-t)/.03))*.5
def powerdown(d=.9): t=T(d); return np.sin(2*np.pi*np.cumsum(900*(.12**(t/d)))/SR)*(1-t/d)*.5
def beep(f=1320,d=.12): t=T(d); return np.sin(2*np.pi*f*t)*np.minimum(1,(d-t)/.01)*.5
def vib(d=.25): t=T(d); return filt(np.sign(np.sin(2*np.pi*150*t)),80,600)*.4*np.minimum(1,(d-t)/.02)
def skid(d=.8): t=T(d); return filt(rng.standard_normal(len(t)),800,4000)*(1-t/d)**.5*.6+np.sin(2*np.pi*np.cumsum(1300-500*t/d)/SR)*.15*(1-t/d)
def tickk(): t=T(.05); return filt(rng.standard_normal(len(t)),2500,9000)*np.exp(-t*110)
def swoosh(d=.5): t=T(d); return filt(rng.standard_normal(len(t)),500,7000)*(t/d)**2*np.minimum(1,(d-t)/.03)
def shimmer(t0,g=.1):
    for i in range(12): add(X,ding(m([82,86,89,94][i%4]+12*(i//8)),.7),t0+i*.05,g,-.6+.1*i)
def rip(): t=T(.35); return filt(rng.standard_normal(len(t)),1200,7000)*np.abs(np.sin(2*np.pi*35*t))*np.exp(-t*4)
# ---------------- music, shot by shot
# A, B: the big intro. fanfare stabs, then the theme; a sad trombone on "Nil reviews."
stab(.02,g=.55); stab(.02+.75*B,(58,62,65,70),.45,.25); stab(.02+1.5*B,(63,67,70,75),.5,.25); stab(.02+2.25*B,(65,69,72,77),.6,.6)
theme(.02+4*B,S['C'],.42,1.0)
nl=L("Nil reviews."); trombone(nl+.05,62,55,.55,.16); trombone(nl+.6,57,50,.9,.18)
# C: going for it. snare roll building
roll(S['C']+.4,S['D']-.05,.16); add(M,cym(1.0),S['D']-.08,.25)
# D: he checks the football. a deflating slide
oh=L("Oh no, he's checking the football."); trombone(oh+.1,65,53,1.1,.22); theme(oh+1.3,S['E'],.25,.6,False)
# E: through on goal. a roll and rising brass, then the battery dies and everything stops
dd=L("And her battery dies!")+.55; roll(S['E']+.2,dd-.05,.18)
for i,n in enumerate((58,62,65,70,74,77,82)):
    q=S['E']+.3+i*(dd-.4-S['E'])/7
    add(M,brass(n,.35,1,1.2),q,.18,.1)
# F: Dev. a cheeky little pizzicato; G: at home, a lazy lounge bass and keys, phone buzzing
for i,n in enumerate((70,74,72,70,None,67,70)):
    if n: add(M,pluck(m(n),.4,.5,.99),S['F']+.2+i*.28,.22,.2)
for i in range(int((NX['G']-S['G'])/B)):
    tt=S['G']+.05+i*B; add(M,bass(m([43,46,48,46][i%4])),tt,.45); add(M,pluck(m([67,70,74][i%3]),.6,.3,.995),tt+B,.12,-.3)
# H: the substitution. whistle, crowd applause, the theme comes back up
oc=L("On comes the new signing."); roll(S['H']+.6,oc-.05,.12); stab(oc,(63,67,70,75),.5,.3); theme(oc+.35,S['I'],.3,.6,False,2)
# I: the card. a reveal: shimmering glock and a choir-ish brass pad
for n in (70,74,77,82): add(M,brass(n,NX['I']-S['I']-.1,1,.6),S['I']+.05,.07,(n%3-1)*.4)
for i,n in enumerate((82,86,89,94,89,86)): add(M,glock(n),S['I']+.2+i*.3,.08,(-1)**i*.4)
# J: the goal. a roll into a huge stab and the theme in full
tp=L("Five stars.")-.1; bn=L("Back of the net!"); roll(S['J']+.1,bn-.05,.2); stab(E("Back of the net!")-.1,(58,62,65,70,74),.8,.6); add(M,cym(2.0),E("Back of the net!")-.1,.4)
theme(bn+.55,S['K'],.45,1.0,True,0)
# K: the replay. the theme, slowed and muffled
theme(S['K']+.05,NX['K'],.18,.5,True,2,.5)
# Lx, M: more goals. the theme keeps going, stabs on each score
theme(S['Lx']+.05,NX['M'],.4,1.0,True,0)
sl_tp=S['Lx']+.7; stab(sl_tp,(58,62,65,70),.45,.3)
sc=L("Scores in two seconds."); stab(E("Scores in two seconds."),(63,67,70,75),.5,.35)
# N: the cup. full theme with timpani; O: the outro, then three blasts of the final whistle
theme(S['N']+.02,NX['N'],.3,1.0,True,2)
for i in range(4): add(M,timp(46 if i%2 else 41),S['N']+i*B*2,.4)
theme(S['O']+.05,END-1.4,.32,.7,True,0); stab(END-1.35,(58,62,65,70,74),.55,.8)
# ---------------- effects
add(X,crowd(S['G']-.1,1.0,1.0,1),0,.22)          # the crowd all through the cafe
add(X,crowd(END-S['H'],1.0,1.0,2),S['H'],.22)
for q in (.05,.45): add(X,beep(1760,.06),q,.08,.3)
add(X,groan(1.3),nl+.2,.25)
add(X,popp(500),S['C']+.3,.12); ge=L("He's going for the review!"); add(X,roar(1.2,.5),ge+.3,.25)
add(X,beep(1500,.05),S['D']+.25,.08); add(X,groan(1.6),oh+.35,.5); add(X,step(),oh+.3,.2); add(X,thud(),oh+1.35,.15)
for k in range(5): add(X,tickk(),S['E']+.3+k*.38,.25,.3)
add(X,roar(1.4,.4),S['E']+.6,.25); add(X,powerdown(.8),dd-.02,.3); add(X,groan(1.8),dd+.1,.7)
for k in range(int((dd-S['E'])/.22)): add(X,step(),S['E']+.1+k*.22,.18,rng.uniform(-.3,.3))
hs=L("I'll do it at home, he says."); add(X,popp(700),hs-.1,.12); add(X,slide(400,800,.25),hs+.1,.06)
add(X,filt(crowd(NX['G']-S['G'],1,.6,3),None,700),S['G'],.12)   # the telly
for k in range(3): add(X,vib(.22),S['G']+.05+k*.5,.3,.4)
add(X,thud(),S['G']+1.95,.2,.4)
add(X,rip(),S['H']+.25,.35,-.3); add(X,thud(),S['H']+1.15,.15,-.3); add(X,whistle(.45),S['H']+.05,.22)
add(X,beep(880,.1),oc+.05,.2); add(X,beep(1320,.1),oc+.18,.2); add(X,roar(2.0,.6),oc+.2,.25)
shimmer(S['I']+.1); add(X,whoo(.6,300,3000),S['I'],.15)
tpi=L("Just tap your phone.")+.45; add(X,beep(1760,.08),tpi,.2); add(X,ding(2093,.6),tpi+.05,.12)
add(X,beep(1760,.08),tp,.2)
for i in range(5): add(X,ding(1568*2**([0,4,7,12,16][i]/12),.5),tp+.05+i*.07,.1,-.5+.25*i)
add(X,whoo(.45,400,4000),bn-.45,.25); add(X,thud(),bn,.5); add(X,roar(.85,1),E("Back of the net!")-.05,.8); add(X,roar(.8,1),bn,.18); add(X,whistle(.25,3100),bn+.15,.08)
add(X,swoosh(.45),S['K']-.4,.3); add(X,filt(roar(NX['K']-S['K'],1),200,1200),S['K'],.15)
add(X,beep(1760,.08),sl_tp,.2); add(X,roar(2.4,.8),sl_tp+.05,.6); add(X,skid(.8),sl_tp+.5,.35,-.2)
for k in range(2): add(X,tickk(),sc+.05+k*.2,.5,.2)
add(X,ding(2637,.5),sc+.4,.15); add(X,beep(1760,.08),sc+.45,.2); add(X,roar(.9,.9),E("Scores in two seconds.")+.02,.45)
add(X,roar(3.0,1),S["N"]+.1,.16)
for i in range(3): add(X,whistle(.3 if i<2 else .9),S['O']+.3+i*.42,.2)
for n in [k for k,_ in BL][1:]: add(X,whoo(.24),S[n]-.08,.1)
add(X,popp(520),L("Comment card,")-.12,.18); add(X,ding(1568,.7),L("Comment card,")-.1,.08)
exec(src[src.index('def rev(b):'):])
