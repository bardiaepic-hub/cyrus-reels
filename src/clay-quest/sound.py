# original score for the quest reel: an epic fantasy (brass fanfare, timpani, choir pad, harp, lute) that keeps getting let down, plus effects. writes music.wav and fx.wav
import re,json,math
TLj=json.load(open('timing.json')); END=math.ceil((TLj['end']+1.0)*12)/12+.0
src=open('../clay-hassan/sound.py').read(); head=src.split('B=60/112')[0].replace('DUR=47.9',f'DUR={END+.1:.2f}').replace('default_rng(5)','default_rng(311)'); exec(head)
exec(src.split('# ---------------- effects\n')[1].split("add(X,whoo(.35),0,.35)")[0])
TL={o[0]:o[1:] for o in TLj['lines']}; L=lambda k:TL[k][0]; E=lambda k:TL[k][1]
fs=open('film.py').read(); BL=eval(re.search(r'^BL=(\[.*?\])\n',fs,re.S|re.M).group(1))
S={n:(0 if k is None else math.floor((L(k)-.12)*12)/12) for n,k in BL}
def brass(ns,d,g=1,att=.06,rel=.25,br=2600):   # synth brass: saws with a filter that opens on the attack
    t=T(d); y=np.zeros(len(t))
    for n in ns:
        for dt in (-.003,.003): f=m(n)*(1+dt)*(1+.004*np.sin(2*np.pi*5.5*t)*np.minimum(1,t/.3)); y+=2*((np.cumsum(np.full(len(t),f))/SR)%1)-1
    env=np.minimum(1,t/att)*np.minimum(1,np.maximum(0,(d-t)/rel)); y=filt(y,90,br)*(.6+.4*np.exp(-t*3))
    return y/len(ns)/2*env*g
def choir(ns,d,g=1,att=.6,rel=.8):   # soft "aah" pad: detuned triangles with a vowel band
    t=T(d); y=np.zeros(len(t))
    for n in ns:
        for dt in (-.005,0,.005): f=m(n)*(1+dt)*(1+.004*np.sin(2*np.pi*4.8*t)); ph=(np.cumsum(np.full(len(t),f))/SR)%1; y+=2*np.abs(2*ph-1)-1
    y=filt(y,250,1400)/len(ns)/3; return y*np.minimum(1,t/att)*np.minimum(1,np.maximum(0,(d-t)/rel))*g
def harp(n,d=1.2): return pluck(m(n),d,.85,.997)
def lute(n,d=.6): return pluck(m(n),d,.55,.992)
def timp(f=55,d=1.0): t=T(d); return np.sin(2*np.pi*np.cumsum(f*(1+.3*np.exp(-t*20)))/SR)*np.exp(-t*3)+filt(rng.standard_normal(len(t)),60,400)*np.exp(-t*12)*.3
def snare(): t=T(.18); return filt(rng.standard_normal(len(t)),900,6000)*np.exp(-t*25)+np.sin(2*np.pi*190*t)*np.exp(-t*40)*.4
def trom(a,b,d): t=T(d); f=m(a)*(m(b)/m(a))**(t/d); f=f*(1+.02*np.sin(2*np.pi*6*t)); y=2*((np.cumsum(f)/SR)%1)-1; return filt(y,80,1100)*np.minimum(1,t/.04)*np.minimum(1,np.maximum(0,(d-t)/.1))
def box_(n,d=.9): t=T(d); f=m(n); return (np.sin(2*np.pi*f*t)+.3*np.sin(2*np.pi*f*4.1*t)*np.exp(-t*8))*np.exp(-t*4)*np.minimum(1,t/.003)
def fanfare(t0,notes,b,g=.5,p=0,ch=False):
    t=t0
    for n,d in notes:
        if n: add(M,brass([n,n-12] if ch else [n],d*b+.05,1,.03,.12),t,g,p)
        t+=d*b
b=60/96
# A: the hero. a big fanfare in D over timpani and choir, lightning crack on "worst"
add(M,choir((50,57,62,66),S['B']+.3,.5,.4),0,1); add(M,timp(73,1.2),0,.5); add(M,timp(55,1.2),b*2,.4)
fanfare(.08,[(62,.5),(62,.25),(62,.25),(69,1.5),(None,.5),(67,.5),(66,.5),(64,.5),(74,2)],b,.26,-.1)
add(M,brass([38,45,50],2.2,1,.1,.6,1500),2.2,.3); w=L("The worst website in the land."); add(M,timp(41,1.5),w,.35); add(M,timp(41,1.5),w+.25,.25)
# B: the march out. snare, low brass, a jaunty tune
for i in range(int((S['C']-S['B'])/(b*.5))):
    t=S['B']+i*b*.5; add(M,snare(),t,.12 if i%2 else .2,.2)
    if i%2==0: add(M,brass([[38,45][(i//2)%2]],b*.45,1,.02,.1,900),t,.3)
fanfare(S['B']+.1,[(69,.75),(71,.25),(74,.5),(69,.5),(67,.5),(66,.5),(64,1),(66,.75),(67,.25),(69,.5),(74,.5),(73,1),(74,1)],b,.18,.2)
# C D: the pop-up dragon. minor, low brass stabs, timpani roll, then a heroic hit when he slays it
add(M,choir((50,53,57),S['E']-S['C'],.45,.3),S['C'],1)
for i,q in enumerate((0,.75,1.5,2.0)): add(M,brass([38,41,45],.35,1,.01,.12,1200),S['C']+.25+q*b,.3)
for i in range(18): add(M,timp(55,.4),S['C']+1.6+i*.07,.06+.008*i)
hit=S['D']+.45; add(M,brass([50,57,62,66],1.0,1,.01,.4,3500),hit,.34); add(M,timp(73,1.2),hit,.34)
tm=L("He slew it. Three more appeared."); tm=tm+(E("He slew it. Three more appeared.")-tm)*.45
for j in range(3): add(M,brass([[46,49],[47,50],[48,51]][j],.3,1,.01,.1,1400),tm+.18*j,.24)
# E: the maze. wandering pizzicato in D minor, going round in circles
for i in range(int((S['F']-S['E'])/.24)): t=S['E']+i*.24; add(M,pluck(m([62,65,69,65,62,64,65,64][i%8]),.3,.35,.985),t,.35,-.2+.4*((i//4)%2)); add(M,pluck(m(38),.4,.35,.985),t,.25) if i%4==0 else None
add(M,choir((50,53,57,60),S['F']-S['E'],.3,.5),S['E'],1)
# F G: the gate. a low drone, a rising choir, then the riddle on a plucked harpsichord feel
add(M,brass([38,45],S['G']-S['F']+.4,1,.8,.4,700),S['F'],.24); add(M,choir((57,62,65,69),S['G']-S['F'],.4,.8),S['F'],1); add(M,timp(55,1.4),L("At last, the gate. And a riddle.")+.1,.28)
for i in range(int((S['H']-S['G'])/.18)): t=S['G']+i*.18; add(M,pluck(m([74,69,65,69,74,77,76,73][i%8]),.25,.9,.99),t,.16,.3)
add(M,choir((50,53,57),S['H']-S['G'],.25,.6),S['G'],1)
# H: Wednesday. the gate slams, a sad trombone
add(M,timp(41,1.8),S['H']+.25,.38); tw=L("It was Wednesday.")
for k,(a_,b_,d) in enumerate(((62,61,.45),(61,60,.45),(60,59,.45),(59,55,1.3))): add(M,trom(a_,b_,d),E("It was Wednesday.")+.08+k*.47,.2,-.1)
# I: the empty shop. a lonely music box
for i,n in enumerate((79,76,74,72,74,76,71,None,72,74,67)):
    if n: add(M,box_(n,1.0),S['I']+.2+i*.27,.18,.2)
add(M,choir((55,59,62),S['J']-S['I'],.2,.6),S['I'],1)
# J: the new website. a rising harp and choir, brass lift on the big button
for i in range(16): add(M,harp([62,66,69,74,78,81,86,90][i%8]-12*(i<8),1.0),S['J']+.15+i*.12,.12,-.5+.06*i)
add(M,choir((50,57,62,66,69),S['K']-S['J'],.5,.6),S['J'],1); bt=L("One page. One big button."); bt=bt+(E("One page. One big button.")-bt)*.5; add(M,brass([62,66,69,74],1.6,1,.02,.6,3200),bt,.42); add(M,timp(73,1),bt,.4)
# K: the next quest. the fanfare again, fast
fanfare(S['K']+.1,[(62,.25),(66,.25),(69,.25),(74,.75),(None,.25),(74,.25),(78,.25),(81,1.5)],b,.22,0,True)
for i in range(int((S['Lb']-S['K'])/(b*.25))): add(M,snare(),S['K']+i*b*.25,.06,.2)
add(M,timp(73,1.0),S['K']+.1,.25)
# Lb: the bards strum, then give up
tp=L("Tap. Booked.")+.05; gu=L("The bards were gutted.")+.15
t=S['Lb']
for i in range(int((gu-t)/.15)):
    for k,n in enumerate([(62,66,69,74),(64,67,71,76),(66,69,74,78),(62,66,69,74)][(i//4)%4]): add(M,lute(n,.5),t+i*.15+k*.012,.07,.3)
add(M,ding(1568,.6),tp+.2,.06); add(M,trom(57,52,.9),gu+.05,.25,.3)
for i,n in enumerate((69,67,64,62)): add(M,lute(n,.6),gu+.15+i*.3,.12,.3)
# M O: the dog books himself, then the big happy ending in D
for i in range(int((S['O']-S['M'])/.25)): t=S['M']+i*.25; add(M,pluck(m([62,69,66,69,74,69,66,69][i%8]),.3,.4,.985),t,.32,.1)
add(M,choir((50,57,62,66),S['O']-S['M'],.35,.4),S['M'],1)
fanfare(S['O']+.05,[(69,.5),(74,.5),(78,1.5),(76,.5),(78,.5),(81,2)],b,.26,0)
for i in range(int((END-1.2-S['O'])/(b))): add(M,brass([[50,57,62],[47,55,62],[43,50,59],[45,52,57]][i%4],b*.95,1,.05,.3,1800),S['O']+i*b,.2)
add(M,choir((50,57,62,66,69),END-S['O'],.45,.6),S['O'],1)
add(M,brass([50,57,62,66,74],1.6,1,.02,.8,3200),END-1.25,.45); add(M,timp(73,1.6),END-1.25,.5)
# ---------------- effects
def crack(): t=T(1.4); return filt(rng.standard_normal(len(t)),60,5000)*(np.exp(-t*4)+.6*np.exp(-t*40))
def puff(d=.6): t=T(d); return filt(rng.standard_normal(len(t)),200,3000)*np.exp(-t*6)*np.minimum(1,t/.01)
def boing(f=180,d=.5): t=T(d); return np.sin(2*np.pi*np.cumsum(f*(1+.6*np.sin(2*np.pi*14*t)*np.exp(-t*5)))/SR)*np.exp(-t*5)*np.minimum(1,t/.004)
def roar(d=.9): t=T(d); f=90+40*np.sin(np.pi*t/d); y=filt(np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*(.5+.5*filt(rng.standard_normal(len(t)),None,30)),100,1500); return y*np.sin(np.pi*t/d)
def swish(d=.25): t=T(d); return filt(rng.standard_normal(len(t)),1200,9000)*np.sin(np.pi*t/d)**2
def clang(): t=T(1.2); return sum(np.sin(2*np.pi*f*t)*np.exp(-t*k) for f,k in ((420,4),(1130,6),(2380,9),(3310,12)))*.5+filt(rng.standard_normal(len(t)),300,4000)*np.exp(-t*20)
def splash(): t=T(.8); return filt(rng.standard_normal(len(t)),300,5000)*np.exp(-t*7)*np.minimum(1,t/.01)+filt(rng.standard_normal(len(t)),80,400)*np.exp(-t*12)
def shake(d=.8): t=T(d); return filt(rng.standard_normal(len(t)),500,4000)*np.abs(np.sin(2*np.pi*12*t))*np.sin(np.pi*t/d)
def tap(): t=T(.06); return filt(rng.standard_normal(len(t)),1500,6000)*np.exp(-t*90)+np.sin(2*np.pi*1200*t)*np.exp(-t*80)*.3
def scratch(): t=T(.5); return filt(rng.standard_normal(len(t)),1500,7000)*np.abs(np.sin(2*np.pi*14*t))*np.exp(-t*2)
def bark(): t=T(.22); f=420*(1+.5*np.exp(-t*20))*(1-.3*t/.22); return filt(np.sign(np.sin(2*np.pi*np.cumsum(f)/SR)),300,2500)*np.exp(-t*9)*np.minimum(1,t/.005)
def wind(d): t=T(d); return filt(rng.standard_normal(len(t)),200,900)*(.5+.5*np.sin(2*np.pi*.4*t))*np.minimum(1,t/.5)*np.minimum(1,(d-t)/.5)
add(X,wind(S['B']),0,.2); w=L("The worst website in the land."); add(X,crack(),w-.05,.35,.3)
sh=L("A bath for his dog.")+.25; add(X,shake(.9),sh,.25,.2); [add(X,popp(200+30*k),sh+.2+k*.09,.07,rng.uniform(-.6,.6)) for k in range(7)]
for k in range(int((S['C']-S['B'])/.3)): add(X,step(),S['B']+.1+k*.3,.14,-.3+.05*k)
pu=S['C']+.25; add(X,popp(300),pu,.3); add(X,boing(140,.6),pu+.03,.16); add(X,roar(1.0),pu+.45,.18); em=L("It wanted his email."); [add(X,tap(),em+.1+k*.12,.12,.3) for k in range(5)]
hit=S['D']+.45; add(X,swish(.25),hit-.22,.45,-.2); add(X,clang(),hit,.2); add(X,puff(.7),hit+.02,.3)
tm=L("He slew it. Three more appeared."); tm=tm+(E("He slew it. Three more appeared.")-tm)*.45
for j in range(3): add(X,popp(360+80*j),tm+.18*j,.26,[-.6,.6,0][j])
ab=L("About. About us. More about us."); d_=E("About. About us. More about us.")-ab
for i,q in enumerate((S['E']+.3,ab+.05,ab+d_*.3,ab+d_*.62)): add(X,popp(420+60*i),q,.3,-.4+.25*i)
for k in range(int((S['F']-S['E'])/.32)): add(X,step(),S['E']+.1+k*.32,.1)
for k in range(6): add(X,step(),S['F']+.1+k*.3,.18)
rd=L("At last, the gate. And a riddle."); rd=rd+(E("At last, the gate. And a riddle.")-rd)*.55; add(X,whoo(.4,300,2500),rd-.1,.3); add(X,popp(240),rd,.25)
add(X,scratch(),S['G']+.3,.06)
dr=S['H']+.25; add(X,whoo(.25,200,3000),dr-.2,.4); add(X,clang(),dr+.2,.25); add(X,thud(),dr+.21,.4)
ps=L("The dog sat in a puddle."); sp=ps+(E("The dog sat in a puddle.")-ps)*.75; add(X,splash(),sp,.5,.3)
for k in range(9): add(X,filt(rng.standard_normal(int(.06*SR)),3000,9000)*np.exp(-T(.06)*60),S['I']+.4+k*.28,.06,-.3)
add(X,whoo(1.2,200,800),S['I']+.2,.1,.6)
add(X,popp(520),S['J']+.2,.3); bt=L("One page. One big button."); bt=bt+(E("One page. One big button.")-bt)*.5; add(X,popp(300),bt,.45); [add(X,ding(1568*2**([0,4,7,12][i]/12),.6),bt+.05+i*.06,.08,-.4+.25*i) for i in range(4)]
go=S['K']+.35; add(X,filt(whoo(.4,80,600),80,600),S['K']+.05,.25); add(X,swish(1.0),go,.14); [add(X,step(),go+k*.1,.09,rng.uniform(-.4,.4)) for k in range(11)]; add(X,ding(2093,.6),go+1.15,.12); add(X,popp(400),go+1.15,.2)
tp=L("Tap. Booked.")+.05; add(X,tap(),tp,.4); add(X,ding(1568,.7),tp+.18,.1); add(X,ding(2093,.7),tp+.26,.09)
add(X,thud(),gu+.05,.15)
tq=S['M']+(S['O']-S['M'])*.45; add(X,tap(),tq,.6,.2); add(X,ding(1568,.7),tq+.05,.2); add(X,bark(),tq+.35,.35,.3); add(X,bark(),tq+.62,.3,.3)
add(X,bark(),S['O']+1.0,.18)
for n in [k for k,_ in BL][1:]: add(X,whoo(.24),S[n]-.08,.16)
add(X,popp(520),L("Comment site,")-.12,.18); add(X,ding(1568,.7),L("Comment site,")-.1,.08)
exec(src[src.index('def rev(b):'):])
