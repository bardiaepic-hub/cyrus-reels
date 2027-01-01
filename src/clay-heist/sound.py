# original score for the heist reel: a sixties caper (funky bass, brushes, bongos, brass stabs, vibraphone),
# a sneaky slow crawl for the scooter, a stop dead when Tony is caught, a big slow brass walk through the front door,
# and a warm mandolin tune at the table. plus effects. writes music.wav and fx.wav
import re,json,math
TLj=json.load(open('timing.json')); END=math.ceil((TLj['end']+1.0)*12)/12+.0
src=open('../clay-hassan/sound.py').read(); head=src.split('B=60/112')[0].replace('DUR=47.9',f'DUR={END+.1:.2f}').replace('default_rng(5)','default_rng(1101)'); exec(head)
exec(src.split('# ---------------- effects\n')[1].split("add(X,whoo(.35),0,.35)")[0])
TL={o[0]:o[1:] for o in TLj['lines']}; L=lambda k:TL[k][0]; E=lambda k:TL[k][1]
fs=open('film.py').read(); BL=eval(re.search(r'^BL=(\[.*?\])\n',fs,re.S|re.M).group(1))
S={n:(0 if k is None else math.floor((L(k)-.12)*12)/12) for n,k in BL}; NX={n:(S[BL[i+1][0]] if i+1<len(BL) else END) for i,(n,_) in enumerate(BL)}
def saw(f,t): return 2*((f*t)%1)-1
def brass(ns,d=.35,g=1,br=2400):
    t=T(d); y=np.zeros(len(t))
    for n in ns:
        for dt in (-.005,0,.005): y+=saw(m(n)*(1+dt),t)
    env=np.minimum(1,t/.02)*np.exp(-t*2.2)*np.minimum(1,np.maximum(0,(d-t)/.06))
    return np.tanh(filt(y,120,br)*1.2)*env/len(ns)*g
def vib(n,d=1.0):
    t=T(d); f=m(n); y=(np.sin(2*np.pi*f*t)+.25*np.sin(2*np.pi*4*f*t)*np.exp(-t*8))*np.exp(-t*2.4)*(1+.35*np.sin(2*np.pi*5.5*t)); return y*np.minimum(1,t/.003)
def fbass(n,d=.22): t=T(d); f=m(n); return np.tanh((np.sin(2*np.pi*f*t)+.45*np.sin(4*np.pi*f*t)+.2*saw(f,t)*.5)*1.4)*np.exp(-t*6)*np.minimum(1,t/.004)
def brush(): t=T(.2); return filt(rng.standard_normal(len(t)),2000,9000)*np.exp(-t*18)*.5
def hat(): t=T(.05); return filt(rng.standard_normal(len(t)),6000)*np.exp(-t*90)*.5
def kick(): t=T(.3); return np.sin(2*np.pi*np.cumsum(50+80*np.exp(-t*40))/SR)*np.exp(-t*12)
def snare(): t=T(.2); return filt(rng.standard_normal(len(t)),900,7000)*np.exp(-t*22)*.7+np.sin(2*np.pi*190*t)*np.exp(-t*30)*.4
def bongo(f=320): t=T(.18); return np.sin(2*np.pi*np.cumsum(f*(1+.4*np.exp(-t*60)))/SR)*np.exp(-t*20)
def piano(n,d=1.6):
    t=T(d); f=m(n); y=sum(a*np.sin(2*np.pi*f*k*t)*np.exp(-t*(1.4+k*.9)) for k,a in ((1,1),(2,.45),(3,.2),(4,.1))); return y*np.minimum(1,t/.004)
def hitc(ns=(28,35,40),d=1.6,g=1):
    t=T(d); y=np.zeros(len(t))
    for n in ns:
        for dt in (-.006,.006): y+=saw(m(n)*(1+dt),t)
    return np.tanh(filt(y,30,900)*1.5)*(np.exp(-t*1.8)*.8+.2)*np.minimum(1,t/.01)*np.minimum(1,np.maximum(0,(d-t)/.3))/len(ns)*g
def boom(d=2.0): t=T(d); return np.sin(2*np.pi*np.cumsum(36+60*np.exp(-t*12))/SR)*np.exp(-t*2.2)+filt(rng.standard_normal(len(t)),None,300)*np.exp(-t*6)*.5
# ---- part one: the caper groove, E minor, 112 bpm, from the start to Plan B
b=60/112; P2=S['H']
BASS=[40,None,40,43,None,45,46,47,40,None,40,43,45,None,43,38]
k=0
while k*b*.5<P2-.1:
    t0=k*b*.5; n=BASS[k%16]
    if n: add(M,fbass(n),t0,.5,-.1)
    add(M,hat(),t0,.16 if k%2 else .1,.45)
    if k%4==0: add(M,kick(),t0,.34)
    if k%4==2: add(M,snare(),t0,.2,.1)
    if k%8 in (3,6): add(M,bongo(300 if k%8==3 else 420),t0,.18,-.5)
    k+=1
# vibraphone hook, twice through the planning
VH=[(71,0),(74,.75),(76,1.5),(74,2.5),(71,3),(69,4),(67,4.75),(64,5.5),(67,6.5),(71,7)]
for rep in range(2):
    for n,q in VH:
        tt=1.0+rep*8*b+q*b
        if tt<S['D']-.2: add(M,vib(n,1.1),tt,.14,.25)
# brass stabs on each member of the crew and on the plan
for q,ns in ((L("A table at Rosa's."),(52,55,59,62)),(L("Frankie, the brains."),(52,55,59)),(L("Shaz, the gadgets."),(55,59,62)),(L("Big Tony, the getaway scooter."),(50,54,57)),(L("And Kevin."),(57,60,64))):
    add(M,brass(ns,.38),q,.32,.1)
add(M,brass((47,50,54),.9),L("Nobody knows why.")+.1,.12,-.1)
for n in ('B','C','F','G'): add(M,hitc(d=1.2),S[n],.08)
add(M,boom(1.8),.02,.3); add(M,brass((40,47,52,55),.8),.02,.22)
# ringing chaos in G: busy high vibes
for j in range(10): add(M,vib([83,79,83,79,84,79,83,79,86,83][j],.4),S['G']+.2+j*b*.5,.07,.4)
# ---- part two: the scooter crawl. slow sneaky pizzicato, 60 bpm, under Plan B
bs=60/60; t=P2+.05; j=0
while t<S['I']-.15:
    add(M,pluck(m([40,43,45,46][j%4]),.5,.35,.99),t,.55,-.1); add(M,pluck(m([52,55,57,58][j%4]),.3,.5,.99),t+bs*.5,.22,.3); t+=bs*.5*1.0; j+=1
# ---- caught: dead stop
ca=S['I']; add(M,hitc((28,35,40,43),2.0),ca,.35); add(M,boom(2.0),ca,.35)
for j,n in enumerate((55,54,53,52)): add(M,brass((n,n+3),.5,1,1500),ca+1.2+j*.28,.12,-.2)
# ---- part three: the website and the booking. the groove comes back lighter
t=S['J']+.05; k=0
while t<S['Lx']-.1:
    n=BASS[k%16]
    if n: add(M,fbass(n+5),t,.42,-.1)
    add(M,hat(),t,.12,.45)
    if k%4==0: add(M,kick(),t,.26)
    if k%4==2: add(M,snare(),t,.14)
    t+=b*.5; k+=1
for j,n in enumerate((76,79,81,83,81,79,76,74)): add(M,vib(n,1.0),S['J']+.3+j*b,.12,.2)
bk=L("Booked."); add(M,brass((57,61,64,69),.9),bk,.35); add(M,boom(1.2),bk,.2)
# ---- part four: the slow motion walk through the front door. big slow brass, 70 bpm
sw=60/70; t=S['Lx']
for j,ch in enumerate(((45,52,57,61),(43,50,55,59),(41,48,53,57),(45,52,57,61))):
    tt=t+j*sw*1.0
    if tt<S['M']-.1: add(M,brass(ch,min(sw*1.05,S['M']-tt),1,1800),tt,.3); add(M,kick(),tt,.35); add(M,boom(1.0),tt,.12)
# ---- part five: the table. a warm mandolin tune, A major
def mando(n,d=.5):
    y=np.zeros(int(d*SR))
    for i in range(int(d/.06)): s=pluck(m(n),.25,.6,.99)*(.8-.4*(i%2)); i0=int(i*.06*SR); y[i0:i0+len(s)]+=s[:len(y)-i0]
    return y*np.minimum(1,np.maximum(0,(d-np.arange(len(y))/SR)/.08))
MT=[(69,0),(73,.5),(76,1),(81,2),(80,3),(78,3.5),(76,4),(73,5),(74,6),(76,7)]
bm=60/96; t0=S['M']+.05
for n,q in MT:
    tt=t0+q*bm
    if tt<END-.6: add(M,mando(n,.55),tt,.2,-.2)
for j in range(int((END-t0)/(bm*2))):
    tt=t0+j*bm*2; add(M,pluck(m([45,52,50,52][j%4]),.8,.4,.994),tt,.45,.1); add(M,pluck(m([57,61,64,61][j%4]),.5,.5,.994),tt+bm,.22,.3); add(M,pluck(m([61,64,69,64][j%4]),.5,.5,.994),tt+bm*1.5,.14,-.3)
add(M,brass((45,52,57,61,64),1.4,1,1800),END-1.4,.18)
# ---------------- effects
def ring(d):
    t=T(d); y=(np.sin(2*np.pi*1100*t)+np.sin(2*np.pi*1380*t))*(np.sin(2*np.pi*20*t)>0)*(.5+.5*np.sign(np.sin(2*np.pi*.9*t+1)))*.5; return filt(y,400,6000)*np.minimum(1,np.maximum(0,(d-t)/.05))
def whirr(d,f=180): t=T(d); return filt(np.sin(2*np.pi*np.cumsum(f+15*np.sin(2*np.pi*3*t))/SR)+.3*rng.standard_normal(len(t)),80,1500)*np.minimum(1,t/.2)*np.minimum(1,np.maximum(0,(d-t)/.2))*.5
def beep(f=1600,d=.18): t=T(d); return np.sign(np.sin(2*np.pi*f*t))*.3*np.minimum(1,np.maximum(0,(d-t)/.01))
def coo(): t=T(.55); f=420+120*np.sin(np.pi*t/.55); return filt(np.sin(2*np.pi*np.cumsum(f)/SR)*(1+.6*np.sin(2*np.pi*22*t)),200,2000)*np.sin(np.pi*t/.55)**2*.5
def bonk(): t=T(.3); return np.sin(2*np.pi*np.cumsum(420*np.exp(-t*8)+180)/SR)*np.exp(-t*18)+filt(rng.standard_normal(len(t)),500,4000)*np.exp(-t*40)*.5
def clang(): a=ding(880,.8)*.5; b_=ding(1310,.6)*.4; a[:len(b_)]+=b_; return a+np.pad(filt(rng.standard_normal(int(.1*SR)),1000,8000)*np.exp(-T(.1)*40),(0,len(a)-int(.1*SR)))*.5
def tap(): t=T(.06); return filt(rng.standard_normal(len(t)),1500,6000)*np.exp(-t*90)+np.sin(2*np.pi*1200*t)*np.exp(-t*80)*.3
def dtmf(i): t=T(.09); a,b_=[(697,1209),(770,1336),(852,1477)][i%3]; return (np.sin(2*np.pi*a*t)+np.sin(2*np.pi*b_*t))*.3*np.minimum(1,np.maximum(0,(.09-t)/.01))
def jingle(d=.5):
    t=T(d); y=np.zeros(len(t))
    for k in range(7): f=rng.uniform(3000,6500); st=rng.uniform(0,d*.6); y+=np.sin(2*np.pi*f*(t-st))*np.exp(-np.maximum(0,t-st)*25)*(t>st)*.4
    return y
def clink(): a=ding(2600,.5)*.6; c=ding(3900,.3)*.3; a[:len(c)]+=c; return a
def paper(d=.3): t=T(d); return filt(rng.standard_normal(len(t)),1500,8000)*np.sin(np.pi*t/d)*(.6+.4*np.sin(2*np.pi*40*t))*.5
# A: the red X goes on the plan
x_=L("A table at Rosa's."); add(X,paper(.35),.3,.12,-.3); add(X,popp(300),x_,.3); add(X,whoo(.2,800,6000),x_-.05,.12)
add(X,coo(),S['A']+2.0,.08,.5)
# B: the FULLY BOOKED sign swings, the queue sighs
add(X,slide(700,420,.5),L("Booked solid.")+.05,.08,.2); add(X,whoo(.9,150,900),L("Forever."),.2)
# C: the phone on the wall
add(X,ring(S['D']-L("Ring Rosa.")+.1),L("Ring Rosa.")-.05,.16,-.3)
# D: gadgets blip
for i in range(6): add(X,beep(1800+300*(i%3),.06),L("Shaz, the gadgets.")+.1+i*.11,.08,.4)
# E: scooter rolls in, horn
add(X,whirr(NX['E']-S['E']),S['E'],.22); add(X,beep(520,.16),L("Big Tony, the getaway scooter.")+.9,.22); add(X,beep(520,.16),L("Big Tony, the getaway scooter.")+1.1,.22)
# E2: Kevin coos
add(X,coo(),L("And Kevin.")+.15,.35); add(X,coo(),L("Nobody knows why.")+.6,.22,.3)
# F: clock tick, three phones dial at once
for k in range(4): add(X,filt(rng.standard_normal(int(.04*SR)),2500,8000)*np.exp(-T(.04)*120),S['F']+.1+k*.5,.2,.5)
for i in range(7):
    for p_ in (-.6,0,.6): add(X,dtmf(i+int(p_*3)),L("Three phones.")+.2+i*.1,.07,p_)
# G: Rosa's phone rings and rings
add(X,ring(NX['G']-S['G']),S['G'],.17,-.5); add(X,ding(2200,.3),L("Full of lasagne.")+.1,.05)
# H: scooter whirr, slow, Kevin's little steps
add(X,whirr(NX['H']-S['H'],140),S['H'],.2)
for k in range(int((NX['H']-S['H'])/.16)): add(X,tap(),S['H']+.1+k*.16,.05,.3)
# I: the spoon, then reversing beeps
ca=L("Caught."); add(X,bonk(),ca+.35,.5); add(X,bonk(),ca+.78,.4); add(X,whoo(.3,300,3000),ca,.2)
ws=L("With a wooden spoon.")+.3
for k in range(4): add(X,beep(1000,.22),ws+k*.45,.14,.3)
# J: phone yanked off the wall and binned
bn=S['J']; add(X,whoo(.3,300,3000),bn+.1,.2); add(X,clang(),bn+.35,.18); add(X,thud(),bn+.95,.35); add(X,clang(),bn+1.05,.25)
add(X,popp(500),L("New website.")-.1,.3); add(X,ding(1568,.5),L("Book button."),.1)
# K: tap and BOOKED
add(X,tap(),L("One tap.")+.2,.5); add(X,popp(600),L("One tap.")+.22,.3); add(X,ding(2093,.8),L("Booked."),.18); add(X,ding(2637,.8),L("Booked.")+.06,.14)
for i in range(3): add(X,coo(),L("Booked.")+.3+.2*i,.06,-.4+.4*i)
# Lx: slow motion steps and the door bell
for k in range(6): add(X,filt(step(),None,900),S['Lx']+.2+k*.55,.35,rng.uniform(-.3,.3))
add(X,jingle(.6),L("Through the front door."),.18,.3)
# M: cutlery, Kevin coos
for i in range(4): add(X,clink(),S['M']+.2+i*.45,.06,rng.uniform(-.5,.5))
add(X,coo(),L("Kevin still doesn't know why he's here.")+.9,.28,.2)
for n in [k for k,_ in BL][1:]: add(X,whoo(.24),S[n]-.08,.1)
add(X,popp(520),L("Comment site,")-.12,.18); add(X,ding(1568,.7),L("Comment site,")-.1,.08)
exec(src[src.index('def rev(b):'):])
