# original score for the wild baker reel: a nature documentary (soft strings, harp, flute, pizzicato, a big swell when the herd turns) and effects. writes music.wav and fx.wav
import re,json,math
TLj=json.load(open('timing.json')); END=math.ceil((TLj['end']+1.0)*12)/12+.0
src=open('../clay-hassan/sound.py').read(); head=src.split('B=60/112')[0].replace('DUR=47.9',f'DUR={END+.1:.2f}').replace('default_rng(5)','default_rng(97)'); exec(head)
exec(src.split('# ---------------- effects\n')[1].split("add(X,whoo(.35),0,.35)")[0])
TL={o[0]:o[1:] for o in TLj['lines']}; L=lambda k:TL[k][0]; E=lambda k:TL[k][1]
S={n:(0 if k is None else math.floor((L(k)-.12)*12)/12) for n,k in [("A",None),("B","To attract a customer, he performs his display."),("C","First, the flour cloud."),("D","But the customer does not look up."),("E","Heads lowered, the herd grazes on its phones."),("F","Now, a desperate move."),("G","His only regular? A pigeon."),
 ("H","Then his daughter steps in."),("I","A small ad."),("J","The herd searches."),("K","And the herd turns. As one."),("Lx","Nature has never seen a queue like it."),("M","And the pigeon? It can't get in."),("O","Are your customers looking down too?")]}
def strings(ns,d,g=1,att=.5,rel=.6):   # soft string pad: detuned saws, slow attack, gentle vibrato
    t=T(d); y=np.zeros(len(t))
    for n in ns:
        for dt in (-.004,0,.0045): f=m(n)*(1+dt)*(1+.003*np.sin(2*np.pi*5.2*t)); y+=2*((np.cumsum(np.full(len(t),f))/SR)%1)-1
    y=filt(y,150,2200)/len(ns)/3; return y*np.minimum(1,t/att)*np.minimum(1,(d-t)/rel)*g
def harp(n,d=1.2): return pluck(m(n),d,.85,.997)
def flute(ns,vib=.006):
    f=np.concatenate([np.full(int(d*SR),m(n)) for n,d in ns]); f=filt(f-f[0],None,12)+f[0]; tt=np.arange(len(f))/SR; f=f*(1+vib*np.sin(2*np.pi*5*tt)); ph=np.cumsum(f)/SR
    y=np.sin(2*np.pi*ph)+.2*np.sin(4*np.pi*ph)+.06*filt(rng.standard_normal(len(f)),1500,6000); return y*np.minimum(1,tt/.06)*np.minimum(1,(tt[-1]-tt)/.15)
def pz(n,d=.3): return pluck(m(n),d,.35,.985)
def timp(f=55,d=1.0): t=T(d); return np.sin(2*np.pi*np.cumsum(f*(1+.3*np.exp(-t*20)))/SR)*np.exp(-t*3)+filt(rng.standard_normal(len(t)),60,400)*np.exp(-t*12)*.3
def tuba(n,d=.5): t=T(d); f=m(n); y=np.sin(2*np.pi*f*t)+.5*np.sin(4*np.pi*f*t)+.25*np.sin(6*np.pi*f*t); return filt(y,None,900)*np.minimum(1,t/.03)*np.minimum(1,(d-t)/.08)
def tune(t0,notes,b,g=.14,p=-.2):
    t=t0
    for n,d in notes:
        if n: add(M,flute([(n,d*b+.04)]),t,g,p)
        t+=d*b
# A B: dawn, hushed strings and harp, flute bird call
add(M,strings((50,57,62,66),S['C']+.2,.5,1.2),.0,1)
for i in range(int(S['C']/.36)): add(M,harp([62,66,69,74,78,74,69,66][i%8],1.0),.05+i*.36,.12,-.3+.08*(i%8))
tune(.5,[(81,1),(78,1),(83,2),(None,1),(81,.5),(78,.5),(76,2)],.32)
# C: flour cloud and bun toss, tiptoe pizzicato
b=.25
for i in range(int((S['D']-S['C'])/b)): t=S['C']+i*b; add(M,pz([50,57,54,57,52,57,54,57][i%8],.3),t,.45,.1); add(M,pz([74,78,81,78][i%4],.25),t+b*.5,.18,-.3) if i%2 else None
add(M,strings((50,57,62,66),S['D']-S['C'],.3,.3),S['C'],1)
# D E: the herd looks down: low strings, a sad descending flute
add(M,strings((45,52,57,60),S['F']-S['D'],.55,.6),S['D'],1)
tune(S['D']+.3,[(76,1),(74,1),(72,2),(71,1),(69,3)],.34,.12)
for i in range(int((S['F']-S['E'])/.5)): add(M,harp([57,60,64,69][i%4],1.0),S['E']+i*.5,.11,.3)
# F: the croissant costume, a cheeky tuba oompah
b=60/132
for i in range(int((S['G']-S['F'])/(b*.5))):
    t=S['F']+i*b*.5; add(M,tuba([38,45,38,45,43,47,45,42][i%8] if i%2==0 else 57,b*.45),t,.24 if i%2==0 else .1,.0)
cr=L("The giant croissant costume."); add(M,timp(73,.8),cr,.25); add(M,flute([(86,.12),(88,.12),(91,.4)]),cr+.1,.14)
# G: the pigeon, sad tuba and a little flute shrug
add(M,strings((43,50,55,58),S['H']-S['G'],.4,.4),S['G'],1); add(M,tuba(31,1.2),S['G']+.2,.2); add(M,tuba(30,1.4),S['G']+1.5,.2)
pa=L("And it doesn't pay."); add(M,flute([(79,.15),(78,.15),(77,.15),(76,.6)]),pa+.1,.14)
# H I J: the daughter's plan, a building string ostinato in D
for i in range(int((S['K']-S['H'])/.2)): t=S['H']+i*.2; add(M,pz([50,62,57,62][i%4],.25),t,.35+.15*(t-S['H'])/(S['K']-S['H']),.1)
add(M,strings((50,57,62,66),S['K']-S['H'],.4,1.2),S['H'],1)
for i in range(8): add(M,harp([74,78,81,86][i%4]+12*(i//4),.8),L("A small ad.")+.25+i*.06,.1,-.4+.1*i)
# K: the herd turns as one, a big swell and timpani
add(M,strings((38,50,57,62,66,69),S['Lx']-S['K']+.5,.5,.15,.3),S['K'],1); tn=L("And the herd turns. As one.")+.55; add(M,timp(55,1.5),tn,.35); add(M,timp(41,1.5),tn+.02,.25)
# Lx M O: the queue, a proud nature march in D, then a little flute for the pigeon, end chord
b=60/112
for i in range(int((END-1.0-S['Lx'])/(b*.5))):
    t=S['Lx']+i*b*.5; r=[38,38,43,45][(i//8)%4]; add(M,pz(r if i%2==0 else r+12,.3),t,.5,.0)
    if i%4==0: add(M,strings(((62,66,69),(62,67,71),(67,71,74),(64,69,73))[(i//8)%4],b*1.9,.3,.05,.3),t,1,.3)
tune(S['Lx']+.2,[(74,1),(78,1),(81,2),(86,2),(83,1),(81,1),(78,2)],b*.5,.15)
add(M,flute([(81,.18),(79,.18),(78,.18),(76,.5)]),S['M']+.4,.13)
tune(S['O']+.2,[(78,1),(81,1),(86,3)],b*.5,.14)
add(M,strings((50,57,62,66,69),1.6,.6,.05,.8),END-1.0,1); add(M,timp(73,1.4),END-1.0,.35); add(M,harp(86,1.4),END-1.0,.15)
# ---------------- effects
def chirp(f=3200,d=.12): t=T(d); return np.sin(2*np.pi*np.cumsum(f*(1+.5*np.sin(np.pi*t/d)))/SR)*np.sin(np.pi*t/d)
def puff(d=.6): t=T(d); return filt(rng.standard_normal(len(t)),200,3000)*np.exp(-t*6)*np.minimum(1,t/.01)
def boing(f=180,d=.5): t=T(d); return np.sin(2*np.pi*np.cumsum(f*(1+.6*np.sin(2*np.pi*14*t)*np.exp(-t*5)))/SR)*np.exp(-t*5)*np.minimum(1,t/.004)
def key(): t=T(.05); return filt(rng.standard_normal(len(t)),2000,8000)*np.exp(-t*90)
def coo(): t=T(.6); f=330*(1-.25*np.sin(np.pi*t/.6)); return filt(np.sin(2*np.pi*np.cumsum(f)/SR)*(.6+.4*np.sin(2*np.pi*18*t)),None,1200)*np.sin(np.pi*t/.6)
def flap(): t=T(.5); return filt(rng.standard_normal(len(t)),300,2500)*np.abs(np.sin(2*np.pi*9*t))*np.exp(-t*3)
def rumble(d): t=T(d); return filt(rng.standard_normal(len(t)),40,300)*np.minimum(1,t/.3)*np.minimum(1,(d-t)/.3)
def doorbell(): return ding(1318,1.0)*.7+np.concatenate([np.zeros(int(.12*SR)),ding(1046,.88)])[:int(SR*1.0)]*.6
for k in range(7): add(X,chirp(2800+400*(k%3),.1),.3+k*.55+.2*math.sin(k),.05,-.6+.2*k)
f0=L("First, the flour cloud.")+.45; add(X,thud(),f0-.05,.14); add(X,puff(.8),f0,.2)
b0=L("Then, the bun toss.")
for k in range(6): add(X,boing(260+40*(k%3),.25),b0+.05+k*.31,.12,-.4+.15*k)
for k in range(14): add(X,step(),S['D']+.1+k*.28,.16,-.6+.09*k)
for k in range(10): add(X,key(),S['E']+.3+k*.23,.12,rng.uniform(-.5,.5))
cr=L("The giant croissant costume."); add(X,popp(300),cr,.4); add(X,boing(150,.7),cr+.05,.25)
for k in range(5): add(X,boing(200,.3),cr+.4+k*.4,.08)
add(X,coo(),S['G']+.2,.14,.3); add(X,coo(),S['G']+1.3,.12,.3); pa=L("And it doesn't pay.")+.2; add(X,flap(),pa,.4,.4); add(X,whoo(.6,500,4000),pa+.1,.2,.5)
h0=S['H']; [add(X,step(),h0+.05+k*.16,.3,.5-.1*k) for k in range(5)]
a=L("A small ad.")+.25; add(X,popp(520),a,.3)
for i in range(4): add(X,ding(1568*2**([0,4,7,12][i]/12),.5),a+.05+i*.06,.07,-.4+.25*i)
j0=S['J']; w=E("Fresh bread near me.")
for i in range(3):
    t0=j0+.3+i*(w-j0-.4)/3
    for k in range(5): add(X,key(),t0-.5+k*.1,.2,-.5+.5*i)
    add(X,ding(2093,.4),t0+.05,.08,-.5+.5*i); add(X,boing(220+30*i,.35),t0+.15,.12,-.5+.5*i)
tn=L("And the herd turns. As one.")+.55; add(X,whoo(.3,300,5000),tn-.05,.4); add(X,thud(),tn+.1,.35)
lx=S['Lx']; add(X,rumble(S['M']-lx),lx,.35); [add(X,step(),lx+k*.12,.14,rng.uniform(-.6,.6)) for k in range(int((S['M']-lx)/.12))]; add(X,doorbell(),lx+.3,.2,-.4)
add(X,coo(),S['M']+.5,.14,.2); [add(X,flap(),S['M']+.1+k*.5,.06,.2) for k in range(3)]
add(X,coo(),S['O']+1.2,.15,.0)
for n in ['B','C','D','E','F','G','H','I','J','K','Lx','M','O']: add(X,whoo(.24),S[n]-.08,.18)
add(X,popp(520),L("Comment ads,")-.12,.18); add(X,ding(1568,.7),L("Comment ads,")-.1,.08)
exec(src[src.index('def rev(b):'):])
