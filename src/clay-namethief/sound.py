# original score for the name thief reel: late night barbershop swing (electric piano, walking bass, brushes, whistle) and effects. writes music.wav and fx.wav
import re,json,math
TLj=json.load(open('timing.json')); END=math.ceil((TLj['end']+1.0)*12)/12+.0
src=open('../clay-hassan/sound.py').read(); head=src.split('B=60/112')[0].replace('DUR=47.9',f'DUR={END+.1:.2f}').replace('default_rng(5)','default_rng(41)'); exec(head)
exec(src.split('# ---------------- effects\n')[1].split("add(X,whoo(.35),0,.35)")[0])
TL={o[0]:o[1:] for o in TLj['lines']}; L=lambda k:TL[k][0]; E=lambda k:TL[k][1]
S={n:(0 if k is None else math.floor((L(k)-.12)*12)/12) for n,k in [("A",None),("B","This is Leon."),("C","His mum fancies a trim."),("D","Top result?"),("E","Mum taps the first thing she sees."),("F","And then it got worse."),("G","Leon gets a selfie."),
 ("H","Lovely new shop, son."),("I","Ray pays to pop up"),("J","That night, Leon sorts it."),("K","Next morning, Mum searches again."),("Lx","She's straight in."),("M","And this time,"),("O","Searched your own name lately?")]}
B=60/96; SW=.62   # swing
def ep(n,d=.9,g=1):   # electric piano: FM bell-ish tine
    t=T(d); f=m(n); mod=np.sin(2*np.pi*f*t)*2.2*np.exp(-t*5); y=np.sin(2*np.pi*f*t+mod)*np.exp(-t*2.2)+.25*np.sin(2*np.pi*f*2*t)*np.exp(-t*4)
    return y*np.minimum(1,t/.004)*np.minimum(1,(d-t)/.05)*g
def chord(t,ns,g=.11,d=.9,sp=.012):
    for k,n in enumerate(ns): add(M,ep(n,d),t+k*sp,g,-.3+.2*k)
def brush(): t=T(.16); return filt(rng.standard_normal(len(t)),2500,9000)*np.exp(-t*22)*.6
def snap(): t=T(.08); return filt(rng.standard_normal(len(t)),1200,6000)*np.exp(-t*60)+np.sin(2*np.pi*2100*t)*np.exp(-t*90)*.4
def kick(): t=T(.3); return np.sin(2*np.pi*np.cumsum(50+80*np.exp(-t*35))/SR)*np.exp(-t*12)
def whistle(ns,vib=.008):
    f=np.concatenate([np.full(int(d*SR),m(n)) for n,d in ns]); f=filt(f-f[0],None,16)+f[0]; tt=np.arange(len(f))/SR; f=f*(1+vib*np.sin(2*np.pi*5.4*tt)); y=np.sin(2*np.pi*np.cumsum(f)/SR)+.05*filt(rng.standard_normal(len(f)),1500,5000); return y*np.minimum(1,tt/.04)*np.minimum(1,(tt[-1]-tt)/.12)
CH={'Cm7':(36,(63,67,70,74)),'Fm7':(41,(63,68,72,75)),'Bb7':(46,(62,65,68,72)),'Ebmaj7':(39,(62,67,70,74)),'Ab7':(44,(60,63,66,70)),'G7':(43,(62,65,71,74)),
    'Fmaj7':(41,(64,67,69,72)),'Dm7':(38,(65,69,72,76)),'Gm7':(43,(65,70,74,77)),'C7':(36,(64,67,70,74)),'Bbmaj7':(46,(65,69,72,74)),'A7':(45,(64,67,69,73))}
def groove(t0,t1,seq,g=1,dr=1,walk=True,comp=True):
    i=0
    while t0+i*B<t1-.12:
        t=t0+i*B; r,ns=CH[seq[(i//4)%len(seq)]]; bt=i%4
        if walk: add(M,pluck(m(r+[0,7,12,10][bt]-12 if bt else r-12+12),.5,.45,.992),t,.55*g,-.05)
        if comp and bt in (1,3): chord(t+B*(SW-.5)*0,ns,.07*g,.35)
        if comp and bt==0: chord(t,ns,.09*g,.8)
        if dr:
            if bt in (0,2): add(M,kick(),t,.45*g*dr)
            if bt in (1,3): add(M,snap(),t,.22*g*dr,.25)
            add(M,brush(),t,.10*g*dr,.35); add(M,brush(),t+B*SW,.07*g*dr,.35)
        i+=1
# A: the hook. sly minor groove and the whistle, last note sours on "rival's"
groove(.03,S['B'],['Cm7','Fm7'],.85)
add(M,whistle([(67,.18),(70,.18),(72,.36),(70,.18),(67,.5)]),.15,.12,.1)
q=L("At his rival's."); add(M,whistle([(66,.22),(65,.55)],.02),q+.05,.12,.1); add(M,slide(330,240,.6),q+.35,.05)
# B C: Leon and mum, bright swing in F
groove(S['B'],S['D'],['Fmaj7','Dm7','Gm7','C7'],1.0)
add(M,whistle([(72,.18),(74,.18),(76,.36),(79,.18),(77,.6)]),S['B']+.3,.1,.1)
add(M,whistle([(77,.18),(76,.18),(74,.18),(72,.5)]),S['C']+.4,.09,.1)
# D: "Top result?" question sting, then Ray's sneaky bass
q=L("Top result?"); chord(q-.05,(62,66,69,73),.12,1.2); add(M,ep(86,1.2),q+.2,.08)
W=[36,39,41,42,43,42,41,39]
for i in range(int((S['F']-L("An ad for Ray's, across the road."))/(B*.5))): t=L("An ad for Ray's, across the road.")+i*B*.5; add(M,pluck(m(W[i%8]),.4,.35,.99),t,.45); add(M,snap(),t+B*.25,.08,.3)
# F: it got worse, low drone, falling eps
x=T(S['G']-S['F']); d=len(x)/SR; add(M,(np.sin(2*np.pi*32.7*x)+.5*np.sin(2*np.pi*34.6*x)+.3*np.sin(2*np.pi*65.4*x))*np.minimum(1,x/.08)*np.minimum(1,(d-x)/.2),S['F'],.13)
for i in range(9): add(M,ep(72-i*2,.4),S['F']+.3+i*.16,.06+.01*i)
# G H: in Ray's chair, cheesy lounge groove in Cm, then a stop on "Where are you?"
groove(S['G'],L("Where are you?")-.05,['Cm7','Ab7','Fm7','G7'],.8)
q=L("Where are you?"); chord(q,(61,64,67,70),.14,1.0); add(M,pluck(m(30),1.2,.4,.995),q,.6)
# I: Ray pops up everywhere, honky staccato riff
for i in range(int((S['J']-S['I'])/(B*.5))):
    t=S['I']+i*B*.5; add(M,pluck(m([48,51,55,58,60,58,55,51][i%8]),.25,.5,.98),t,.35,.2); add(M,kick() if i%2==0 else snap(),t,.3 if i%2==0 else .15)
# J: the fix at night, rising arpeggio into the major
for i in range(12): add(M,ep([65,69,72,76][i%4]+12*(i//4),.5),S['J']+.15+i*.17,.1+.006*i,-.4+.07*i)
groove(L("His own ad, on his own name."),S['K'],['Fmaj7','Bbmaj7'],.9)
# K Lx: next morning, full bright swing, then a stumble as mum bursts in
groove(S['K'],S['Lx'],['Fmaj7','Dm7','Gm7','C7'],1.0)
add(M,whistle([(72,.16),(77,.16),(81,.16),(84,.5)]),L("There's Leon, right at the top.")+.25,.1,-.1)
groove(S['Lx'],S['M'],['Bb7','A7','Dm7','G7'],.85,dr=.8)
# M O: the payoff and the end card
groove(S['M'],END-1.0,['Fmaj7','Dm7','Gm7','C7'],1.0)
add(M,whistle([(72,.18),(74,.18),(76,.36),(79,.18),(77,.6)]),S['M']+.4,.1,.1)
add(M,whistle([(77,.16),(81,.16),(84,.16),(89,.7)]),S['O']+.3,.09,-.1)
chord(END-1.0,(53,57,60,64,67),.14,1.4); add(M,pluck(m(29),1.2,.5,.997),END-1.0,.6)
# ---------------- effects
def clip(d): t=T(d); return filt(np.sign(np.sin(2*np.pi*np.cumsum(120+6*np.sin(2*np.pi*31*t))/SR)),300,5000)*.3*np.minimum(1,t/.02)*np.minimum(1,(d-t)/.03)
def key(): t=T(.05); return filt(rng.standard_normal(len(t)),2000,8000)*np.exp(-t*90)
def shutter(): t=T(.18); y=filt(rng.standard_normal(len(t)),1500,9000)*(np.exp(-t*70)+.7*np.exp(-np.maximum(0,t-.07)*70)*(t>.07)); return y
def boing(f=180,d=.6): t=T(d); return np.sin(2*np.pi*np.cumsum(f*(1+.6*np.sin(2*np.pi*14*t)*np.exp(-t*5)))/SR)*np.exp(-t*5)*np.minimum(1,t/.004)
def doorbell(): return ding(1318,1.0)*.7+np.concatenate([np.zeros(int(.12*SR)),ding(1046,.88)])[:int(SR*1.0)]*.6
def clatter(): t=T(.5); y=np.zeros(len(t)); [y.__setitem__(slice(int(o*SR),int(o*SR)+int(.08*SR)),y[int(o*SR):int(o*SR)+int(.08*SR)]+filt(rng.standard_normal(int(.08*SR)),800,7000)*np.exp(-T(.08)*50)*(1-o)) for o in (0,.12,.21,.28)]; return y
def neonbuzz(d): t=T(d); return filt(np.sign(np.sin(2*np.pi*120*t)),200,2500)*.25*(1+.6*(np.sin(2*np.pi*3.3*t)>.7))
add(X,whoo(.4),0,.3); add(X,clip(1.2),.4,.06,.4)
for n in ['B','C','D','E','F','G','H','I','J','K','Lx','M','O']: add(X,whoo(.24),S[n]-.08,.22)
add(X,clip(1.6),S['B']+.2,.07,.35)
g0=L("So she googles Leon's Barbers.")+.1
for i in range(12): add(X,key(),g0+i*.11,.25,rng.uniform(-.3,.3))
q=L("Top result?"); add(X,popp(520),q+.25,.3); add(X,popp(400),L("An ad for Ray's, across the road.")+.05,.3); add(X,boing(240,.4),L("An ad for Ray's, across the road.")+.08,.12,.4)
tp=L("Mum taps the first thing she sees.")+.9; add(X,popp(700),tp,.35); add(X,popp(760),tp+.45,.3); add(X,ding(2093,.4),tp+.05,.06)
f0=S['F']; add(X,whoo(.35,200,2500),f0+.1,.4); add(X,thud(),f0+.45,.4); add(X,neonbuzz(S['G']-f0-.6),f0+.6,.05,.3)
s1=L("Leon gets a selfie.")+.35; add(X,shutter(),s1,.6); add(X,ding(2637,.5),s1+.05,.06)
add(X,clip(1.4),L("Mum, in Ray's chair."),.05,.4)
add(X,ding(1760,.4),S['H']+.1,.12,-.3); h=L("Where are you?"); add(X,slide(900,200,.5),h,.08); add(X,clatter(),h+.4,.4,-.2)
w=E("whenever anyone searches for Leon."); a=S['I']
for i in range(3):
    t0=a+.35+i*(w-a-.6)/3
    for k in range(4): add(X,key(),t0-.3+k*.08,.22,-.5+.5*i)
    add(X,boing(170+30*i),t0+.05,.35,-.5+.5*i)
j=L("That night, Leon sorts it."); [add(X,key(),j+.3+k*.1,.2) for k in range(10)]
o_=L("His own ad, on his own name.")+.15; add(X,popp(520),o_,.3)
for i in range(6): add(X,ding(1568*2**([0,4,7,12,16,19][i]/12),.6),o_+.1+i*.055,.08,-.5+i*.2)
k0=S['K']+.3; [add(X,key(),k0+k*.1,.22) for k in range(12)]
b=L("There's Leon, right at the top."); add(X,popp(600),b-.25,.3); add(X,boing(260),b+.12,.35,-.4)
for i in range(6): add(X,ding(2093*2**([0,4,7,12,16,19][i]/12),.5),b+.12+i*.05,.06,-.5+i*.2)
lx=S['Lx']; add(X,doorbell(),lx+.05,.25,-.4); [add(X,step(),lx+.05+i*.11,.3,-.4+.08*i) for i in range(5)]
f1=S['M']+.45; add(X,shutter(),f1,.6); add(X,ding(2637,.5),f1+.05,.06); add(X,whoo(.8,500,6000),L("the selfie goes to Ray.")+.15,.3,.4)
add(X,popp(520),L("Comment ads,")-.12,.18); add(X,ding(1568,.7),L("Comment ads,")-.1,.08)
exec(src[src.index('def rev(b):'):])
