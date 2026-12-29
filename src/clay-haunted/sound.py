# original score for the haunted website reel: a horror trailer (low drone, creepy music box, trailer hits, choir) haunted by a cheesy
# 2009 autoplay tune on a tinny square wave, which comes back at the end. plus effects. writes music.wav and fx.wav
import re,json,math
TLj=json.load(open('timing.json')); END=math.ceil((TLj['end']+1.0)*12)/12+.0
src=open('../clay-hassan/sound.py').read(); head=src.split('B=60/112')[0].replace('DUR=47.9',f'DUR={END+.1:.2f}').replace('default_rng(5)','default_rng(2009)'); exec(head)
exec(src.split('# ---------------- effects\n')[1].split("add(X,whoo(.35),0,.35)")[0])
TL={o[0]:o[1:] for o in TLj['lines']}; L=lambda k:TL[k][0]; E=lambda k:TL[k][1]
fs=open('film.py').read(); BL=eval(re.search(r'^BL=(\[.*?\])\n',fs,re.S|re.M).group(1))
S={n:(0 if k is None else math.floor((L(k)-.12)*12)/12) for n,k in BL}; NX={n:(S[BL[i+1][0]] if i+1<len(BL) else END) for i,(n,_) in enumerate(BL)}
def drone(ns,d,g=1,att=1.0,rel=.8,hi=600):
    t=T(d); y=np.zeros(len(t))
    for n in ns:
        for dt in (-.004,0,.004): f=m(n)*(1+dt); y+=2*((np.cumsum(np.full(len(t),f))/SR)%1)-1
    y=filt(y,40,hi)*(1+.25*np.sin(2*np.pi*.3*t)); return y/len(ns)/3*np.minimum(1,t/att)*np.minimum(1,np.maximum(0,(d-t)/rel))*g
def choir(ns,d,g=1,att=.6,rel=.8):
    t=T(d); y=np.zeros(len(t))
    for n in ns:
        for dt in (-.005,0,.005): f=m(n)*(1+dt)*(1+.004*np.sin(2*np.pi*4.8*t)); ph=(np.cumsum(np.full(len(t),f))/SR)%1; y+=2*np.abs(2*ph-1)-1
    y=filt(y,250,1400)/len(ns)/3; return y*np.minimum(1,t/att)*np.minimum(1,np.maximum(0,(d-t)/rel))*g
def box_(n,d=1.0,det=0): t=T(d); f=m(n)*(1+det); return (np.sin(2*np.pi*f*t)+.3*np.sin(2*np.pi*f*4.1*t)*np.exp(-t*8))*np.exp(-t*4)*np.minimum(1,t/.003)
def sq(n,d,g=1,slow=1.0,lp=4000):   # the tinny 2009 tune: a square wave with a little vibrato
    t=T(d); f=m(n)*slow*(1+.006*np.sin(2*np.pi*6*t)); y=np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*.5
    return filt(y,200,lp)*np.minimum(1,t/.005)*np.minimum(1,np.maximum(0,(d-t)/.03))*g
def braam(ns=(26,33,38),d=2.2,g=1):   # the trailer hit: low brass cluster, slightly distorted
    t=T(d); y=np.zeros(len(t))
    for n in ns:
        for dt in (-.006,.006): y+=2*((np.cumsum(np.full(len(t),m(n)*(1+dt)))/SR)%1)-1
    y=np.tanh(filt(y,30,900)*1.6)*(np.exp(-t*1.4)*.8+.2)*np.minimum(1,t/.02)*np.minimum(1,np.maximum(0,(d-t)/.4)); return y/len(ns)*g
def boom(d=2.0): t=T(d); return np.sin(2*np.pi*np.cumsum(38+60*np.exp(-t*12))/SR)*np.exp(-t*2.2)+filt(rng.standard_normal(len(t)),None,300)*np.exp(-t*6)*.5
def heart(): t=T(.5); return np.sin(2*np.pi*np.cumsum(48+40*np.exp(-t*30))/SR)*np.exp(-t*12)
def riser(d): t=T(d); return filt(rng.standard_normal(len(t)),300,6000)*(t/d)**2.5+np.sin(2*np.pi*np.cumsum(200*(4**(t/d)))/SR)*(t/d)**3*.3
PLAY=[(72,.25),(76,.25),(79,.25),(84,.5),(79,.25),(81,.25),(79,.25),(76,.5),(77,.25),(76,.25),(74,.25),(72,.75),(None,.25)]
def ditty(t0,t1,g=.1,slow=1.0,b=.19,lp=4000,bassg=.5):
    t=t0; i=0
    while t<t1-.05:
        n,d=PLAY[i%len(PLAY)]; dd=min(d*b,t1-t)
        if n: add(M,sq(n,dd*.9,1,slow,lp),t,g,.25)
        if i%len(PLAY) in (0,4,8): add(M,sq([48,53,55][(i%len(PLAY))//4],b*2*.9,1,slow,lp*.6),t,g*bassg,-.25)
        t+=d*b; i+=1
# A: the trailer opens. a low drone, a slow heartbeat, a creepy music box in D minor. thunder on 2009
w=L("One website from 2009.")
add(M,drone((26,38,45),S['C']+.6,.55,.3),0,1); add(M,choir((50,53,57),S['C'],.25,1.0),0,1)
for i,n in enumerate((74,77,76,74,69,None,70,69,65,67)):
    if n: add(M,box_(n,1.3,.004*math.sin(i)),.1+i*.42,.22,.15)
for k in range(int(S['C']/.85)): add(M,heart(),.3+k*.85,.25); add(M,heart(),.48+k*.85,.15)
add(M,boom(2.4),w+.25,.42)
# B: the click. the music box keeps going, a clock ticks
for i,n in enumerate((74,77,81,80,77,74,73)): add(M,box_(n,1.2),S['B']+.1+i*.36,.2,.15)
# C: the autoplay tune, loud and tinny, out of nowhere
st=L("Then the music started.")+.45; ditty(st,S['D'],.17)
# D to H: inside the website. drone and choir, trailer hits on the cuts, the tune far away and wrong
add(M,drone((26,33,38),S['I']-S['D'],.6,.4,.8,450),S['D'],1); add(M,choir((50,53,57,60),S['I']-S['D'],.28,1.0),S['D'],1)
ditty(S['D']+.3,S['I'],.035,.94,.21,1400,.3)
for n in ('D','E','F','G','H'): add(M,braam(d=1.6),S[n],.22)
for k in range(int((S['I']-S['D'])/1.0)): add(M,heart(),S['D']+.5+k*1.0,.18); add(M,heart(),S['D']+.68+k*1.0,.1)
vn=L("Visitor number seven."); seven=vn+(E("Visitor number seven.")-vn)*.75; add(M,braam((26,32,38,44),2.0),seven,.42); add(M,boom(2),seven,.35)
# I: the empty chip shop. a lonely music box in a sad major
for i,n in enumerate((79,76,74,72,74,76,71,None,72,74,67)):
    if n: add(M,box_(n,1.0),S['I']+.15+i*.27,.18,.2)
add(M,choir((55,59,62),NX['I']-S['I'],.18,.6),S['I'],1)
# J: brave. a riser into a big hit on the yank, then silence
yk=S['J']+(NX['J']-S['J'])*.42; add(M,filt(riser(yk-S['J']),None,2500),S['J'],.12); add(M,braam((26,38,45,50),1.6),yk,.26); add(M,boom(1.6),yk,.22)
# K: the new site. bright, hopeful, rising harp
for i in range(16): add(M,pluck(m([62,66,69,74,78,81,86,90][i%8]-12*(i<8)),1.0,.85,.997),S['K']+.15+i*.12,.12,-.5+.06*i)
add(M,choir((50,57,62,66,69),NX['K']-S['K'],.45,.6),S['K'],1); bt=L("One page. One big order button."); bt=bt+(E("One page. One big order button.")-bt)*.55
add(M,choir((62,66,69,74),1.4,.5,.05,.8),bt,1)
# Lx: the escape. drums and a rising choir into the light
for i in range(int((NX['Lx']-S['Lx'])/.15)): add(M,heart(),S['Lx']+i*.15,.18+.02*i if i<12 else .4)
add(M,choir((62,66,69,74,78),NX['Lx']-S['Lx'],.5,.8),S['Lx'],1)
# M: chips. a warm, cosy pluck tune in D
for i in range(int((NX['M']-S['M'])/.25)): t=S['M']+i*.25; add(M,pluck(m([62,69,66,69,74,69,66,69][i%8]),.4,.4,.988),t,.3,.1); add(M,pluck(m(38),.5,.4,.988),t,.2) if i%4==0 else None
add(M,choir((50,57,62,66),NX['M']-S['M'],.3,.3),S['M'],1)
# N: the sting. everything stops, then the tune creeps back in, slow and out of tune
op=S['N']+.25; ditty(op+.55,NX['N']-.1,.09,.9,.24,2600,.4); add(M,drone((26,27),NX['N']-S['N'],.4,.8,.2,300),S['N'],1)
add(M,braam((25,32,37),1.5),NX['N']-.45,.4); add(M,boom(1.5),NX['N']-.45,.4)
# O: the end. the tune again, but happy and full, in C with a bass line, and a final hit
ditty(S['O']+.05,END-1.3,.1,1.0,.19,5000,.8)
for i in range(int((END-1.3-S['O'])/.38)): add(M,pluck(m([48,55,53,55][i%4]),.4,.4,.985),S['O']+.05+i*.38,.28)
add(M,choir((60,64,67,72),END-S['O'],.35,.6),S['O'],1); add(M,braam((36,43,48,52),1.4),END-1.25,.3)
# ---------------- effects
def crack(): t=T(1.6); return filt(rng.standard_normal(len(t)),60,5000)*(np.exp(-t*3)+.6*np.exp(-t*40))
def rain(d): t=T(d); return filt(rng.standard_normal(len(t)),800,6000)*.35*np.minimum(1,t/.3)*np.minimum(1,np.maximum(0,(d-t)/.3))
def tap(): t=T(.06); return filt(rng.standard_normal(len(t)),1500,6000)*np.exp(-t*90)+np.sin(2*np.pi*1200*t)*np.exp(-t*80)*.3
def tick(): t=T(.04); return filt(rng.standard_normal(len(t)),2500,8000)*np.exp(-t*120)
def glitch(d=.4): t=T(d); return np.sign(np.sin(2*np.pi*(90+400*(np.floor(t*30)%3))*t))*.3*(np.floor(t*24)%2)
def flip(): t=T(.08); return filt(rng.standard_normal(len(t)),1000,5000)*np.exp(-t*60)+np.sin(2*np.pi*700*t)*np.exp(-t*70)*.4
def engine(d): t=T(d); return filt(np.sign(np.sin(2*np.pi*(32+3*np.sin(2*np.pi*7*t))*t)),60,700)*.4*np.minimum(1,t/.2)*np.minimum(1,np.maximum(0,(d-t)/.2))
def squeak(): t=T(.25); return np.sin(2*np.pi*np.cumsum(1400+600*np.sin(np.pi*t/.25))/SR)*np.sin(np.pi*t/.25)*.4
def sizzle(d): t=T(d); return filt(rng.standard_normal(len(t)),2500,9000)*(.4+.3*np.abs(filt(rng.standard_normal(len(t)),None,8)))*np.minimum(1,t/.2)*np.minimum(1,np.maximum(0,(d-t)/.2))
def wind(d): t=T(d); return filt(rng.standard_normal(len(t)),200,900)*(.5+.5*np.sin(2*np.pi*.4*t))*np.minimum(1,t/.5)*np.minimum(1,np.maximum(0,(d-t)/.5))
def zap(): t=T(.5); return np.tanh(filt(rng.standard_normal(len(t)),1500,9000)*4)*np.exp(-t*7)*(np.floor(t*60)%2)
def whine(d=.6): t=T(d); return np.sin(2*np.pi*np.cumsum(9000*(.05**(t/d)))/SR)*np.exp(-t*3)*.4
def munch(): t=T(.12); return filt(rng.standard_normal(len(t)),700,5000)*np.exp(-t*30)*np.abs(np.sin(2*np.pi*40*t))
def creak(d=1.0): t=T(d); f=70+30*np.sin(np.pi*t/d); return filt(np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*(.6+.4*np.sin(2*np.pi*23*t)),400,2500)*np.sin(np.pi*t/d)*.5
def ghostoo(d=1.2): t=T(d); return np.sin(2*np.pi*np.cumsum(520*(1+.08*np.sin(2*np.pi*5*t))*(1-.3*t/d))/SR)*np.sin(np.pi*t/d)*.35
add(X,rain(S['C']+.5),0,.16); add(X,rain(NX['N']-S['N']),S['N'],.16)
for q in (w+.25,NX['N']-.45): add(X,crack(),q,.4,-.4)
ck=L("Order chips.")-.05; add(X,tap(),ck-.1,.35); add(X,glitch(.5),ck+.35,.05)
for k in range(int((S['C']-S['B'])/.5)): add(X,tick(),S['B']+.1+k*.5,.2,.3)
add(X,ghostoo(1.4),S['D']+.4,.1,-.6); add(X,ghostoo(1.6),S['G']+.6,.08,.6); add(X,ghostoo(1.2),S['H']+.2,.08,-.5)
for k in range(int((NX['D']-S['D'])/.4)): add(X,tick(),S['D']+.2+k*.4,.15)
nf=L("It never finished loading."); add(X,popp(300),nf+.3,.2); add(X,thud(),nf+.45,.25)
for k in range(4): add(X,flip(),S['E']+.3+k*.45 if k<3 else seven,.3)
add(X,thud(),seven,.4)
uc=L("Under construction."); add(X,popp(240),uc-.05,.35); add(X,thud(),uc,.3); add(X,engine(NX['F']-uc),uc+.2,.25,-.3)
for k in range(int((uc-S['F'])/.13)): add(X,step(),S['F']+.05+k*.13,.18,rng.uniform(-.3,.3))
ib=L("Inside a blurry photo."); add(X,squeak(),ib,.15)
add(X,sizzle(NX['I']-S['I']),S['I'],.18,.3); add(X,wind(NX['I']-S['I']),S['I'],.12,-.3)
add(X,filt(zap(),None,4000),yk,.18,.4); add(X,whine(.7),yk+.05,.1,-.3); add(X,popp(200),yk,.25); add(X,whoo(.6,300,3000),yk+.1,.12,-.6)
add(X,popp(520),S['K']+.2,.3); add(X,popp(300),bt,.45); [add(X,ding(1568*2**([0,4,7,12][i]/12),.6),bt+.05+i*.06,.08,-.4+.25*i) for i in range(4)]
go=S['Lx']+.5
for k in range(11): add(X,step(),go+k*.12,.14,rng.uniform(-.3,.3))
add(X,whoo(1.0,200,4000),go+.6,.3); add(X,ding(2093,.6),go+1.05,.12); add(X,popp(400),go+1.05,.2)
for k in range(int((NX['M']-S['M'])/.3)): add(X,munch(),S['M']+.15+k*.3,.25,rng.uniform(-.5,.5))
add(X,creak(1.1),op,.4,-.4); add(X,thud(),op+1.3,.15,.3)
for n in [k for k,_ in BL][1:]: add(X,whoo(.24),S[n]-.08,.12)
add(X,popp(520),L("Comment site,")-.12,.18); add(X,ding(1568,.7),L("Comment site,")-.1,.08)
exec(src[src.index('def rev(b):'):])
