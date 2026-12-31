# original score for the 3am call reel: a true crime documentary (low pulse, ticking, sparse minor piano, tension strings, hits),
# which turns into a cool detective walking bass once Clive gets his own ad, and resolves warm at the end. plus effects. writes music.wav and fx.wav
import re,json,math
TLj=json.load(open('timing.json')); END=math.ceil((TLj['end']+1.0)*12)/12+.0
src=open('../clay-hassan/sound.py').read(); head=src.split('B=60/112')[0].replace('DUR=47.9',f'DUR={END+.1:.2f}').replace('default_rng(5)','default_rng(303)'); exec(head)
exec(src.split('# ---------------- effects\n')[1].split("add(X,whoo(.35),0,.35)")[0])
TL={o[0]:o[1:] for o in TLj['lines']}; L=lambda k:TL[k][0]; E=lambda k:TL[k][1]
fs=open('film.py').read(); BL=eval(re.search(r'^BL=(\[.*?\])\n',fs,re.S|re.M).group(1))
S={n:(0 if k is None else math.floor((L(k)-.12)*12)/12) for n,k in BL}; NX={n:(S[BL[i+1][0]] if i+1<len(BL) else END) for i,(n,_) in enumerate(BL)}
def pad(ns,d,g=1,att=.8,rel=.8,lo=120,hi=1600):   # slow strings: detuned triangles
    t=T(d); y=np.zeros(len(t))
    for n in ns:
        for dt in (-.004,0,.004): f=m(n)*(1+dt)*(1+.003*np.sin(2*np.pi*5*t)); ph=(np.cumsum(np.full(len(t),f))/SR)%1; y+=2*np.abs(2*ph-1)-1
    return filt(y,lo,hi)/len(ns)/3*np.minimum(1,t/att)*np.minimum(1,np.maximum(0,(d-t)/rel))*g
def pulse(n,d,g=1):   # the low synth pulse, a filtered saw with a quick fade
    t=T(d); y=2*((m(n)*t)%1)-1; return filt(y,30,380)*np.exp(-t*5)*np.minimum(1,t/.004)*g
def piano(n,d=2.0):
    t=T(d); f=m(n); y=sum(a*np.sin(2*np.pi*f*k*t)*np.exp(-t*(1.4+k*.9)) for k,a in ((1,1),(2,.45),(3,.2),(4,.1))); return y*np.minimum(1,t/.004)
def hit(ns=(26,33,38),d=2.0,g=1):
    t=T(d); y=np.zeros(len(t))
    for n in ns:
        for dt in (-.006,.006): y+=2*((np.cumsum(np.full(len(t),m(n)*(1+dt)))/SR)%1)-1
    y=np.tanh(filt(y,30,900)*1.5)*(np.exp(-t*1.6)*.8+.2)*np.minimum(1,t/.02)*np.minimum(1,np.maximum(0,(d-t)/.4)); return y/len(ns)*g
def boom(d=2.0): t=T(d); return np.sin(2*np.pi*np.cumsum(36+60*np.exp(-t*12))/SR)*np.exp(-t*2.2)+filt(rng.standard_normal(len(t)),None,300)*np.exp(-t*6)*.5
def tick(): t=T(.04); return filt(rng.standard_normal(len(t)),2500,8000)*np.exp(-t*120)
def brush(): t=T(.2); return filt(rng.standard_normal(len(t)),2000,9000)*np.exp(-t*18)*.5
def kick(): t=T(.3); return np.sin(2*np.pi*np.cumsum(50+80*np.exp(-t*40))/SR)*np.exp(-t*12)
def snap(): t=T(.12); return filt(rng.standard_normal(len(t)),1200,6000)*np.exp(-t*40)
def ubass(n,d=.4): t=T(d); f=m(n); return (np.sin(2*np.pi*f*t)+.3*np.sin(4*np.pi*f*t)+.1*np.sin(6*np.pi*f*t))*np.exp(-t*5)*np.minimum(1,t/.01)
# --- part one: the investigation (D minor, about 70 bpm). from the start to the reveal
rv=L("It was an ad."); turn=S['J']; b=60/70
k=0
while k*b<turn-.2:
    t0=k*b; add(M,pulse(26,.5),t0,.55); add(M,pulse(26,.3),t0+b*.5,.25)
    for j in range(2): add(M,tick(),t0+j*b*.5,.12,.4)
    k+=1
MEL=[(74,0),(77,1.5),(76,2),(74,3),(69,4.5),(70,6),(69,7),(65,8),(67,9.5),(69,10.5),(62,12)]
for rep in range(int(turn/(14*b))+1):
    for n,q in MEL:
        tt=rep*14*b+q*b+.3
        if tt<rv-.4: add(M,piano(n,2.2),tt,.2,.15)
ch=[(50,53,57),(46,50,53),(43,46,50),(45,49,52)]
for i in range(int(turn/(4*b))+1):
    tt=i*4*b
    if tt<turn: add(M,pad(ch[i%4],min(4*b+.6,turn-tt+.4),.5,1.0,.6),tt,1)
for n in ('B','D','E','G','H','I'): add(M,hit(d=1.4),S[n],.16)
add(M,boom(2.2),.05,.4); add(M,hit((26,33,38,45),2.4),.05,.3)
add(M,hit((25,32,37,44),2.6),rv,.42); add(M,boom(2.4),rv,.4)
# --- part two: Clive fights back. a detective walking bass, brushes and finger snaps in D minor, 104 bpm
b2=60/104; WB=[38,41,43,44,45,48,45,43,38,41,43,45,46,45,43,40]; t=turn+.05; i=0
mend=S['N']
while t<mend-.05:
    add(M,ubass(WB[i%16]),t,.55,-.1); add(M,brush(),t,.14,.3); 
    if i%2==1: add(M,snap(),t,.22,.45)
    if i%4==0: add(M,kick(),t,.3)
    t+=b2; i+=1
for j,n in enumerate((74,77,81,79,77,74,72,74)):
    add(M,piano(n,1.2),turn+.1+j*b2*2,.16,-.2)
add(M,pad((50,53,57,60),mend-turn,.35,.5,.6,200,2200),turn,1)
for n in ('K','Lx','M'): add(M,hit((38,45,50),1.0),S[n],.1)
# --- part three: warm and cosy, D major, at Derek's kitchen and the end
for j in range(int((END-mend)/(b2*2))):
    tt=mend+j*b2*2; add(M,ubass([38,45,43,45][j%4],.7),tt,.5); add(M,pluck(m([62,66,69,74][j%4]),.9,.5,.994),tt+.02,.22,.2); add(M,pluck(m([69,74,78,81][(j+2)%4]),.8,.5,.994),tt+b2,.14,-.3)
    add(M,brush(),tt,.12,.3); add(M,brush(),tt+b2,.08,.3)
add(M,pad((50,54,57,62),END-mend,.45,.6,.8,200,2400),mend,1); add(M,hit((38,45,50,54),1.4),END-1.25,.22)
# ---------------- effects
def rain(d): t=T(d); return filt(rng.standard_normal(len(t)),800,6000)*.35*np.minimum(1,t/.3)*np.minimum(1,np.maximum(0,(d-t)/.3))
def thunder(d=2.4): t=T(d); return filt(rng.standard_normal(len(t)),40,1200)*(np.exp(-t*2)+.5*np.exp(-((t-.2)*5)**2))*(.6+.4*np.abs(np.sin(2*np.pi*3*t)))
def slam(): t=T(.6); return np.sin(2*np.pi*np.cumsum(70+120*np.exp(-t*25))/SR)*np.exp(-t*10)+filt(rng.standard_normal(len(t)),80,2500)*np.exp(-t*25)*.9
def click(): t=T(.08); return filt(rng.standard_normal(len(t)),2000,8000)*np.exp(-t*90)+np.sin(2*np.pi*2400*t)*np.exp(-t*90)*.5
def jingle(d=.5): 
    t=T(d); y=np.zeros(len(t))
    for k in range(7): f=rng.uniform(3000,6500); st=rng.uniform(0,d*.6); y+=np.sin(2*np.pi*f*(t-st))*np.exp(-np.maximum(0,t-st)*25)*(t>st)*.4
    return y
def flash(): t=T(.5); return filt(rng.standard_normal(len(t)),3000,9000)*np.exp(-t*40)*.6+np.sin(2*np.pi*np.cumsum(5000-3000*t)/SR)*np.exp(-t*6)*.12
def tap(): t=T(.06); return filt(rng.standard_normal(len(t)),1500,6000)*np.exp(-t*90)+np.sin(2*np.pi*1200*t)*np.exp(-t*80)*.3
def snore(d=1.6): t=T(d); f=60+10*np.sin(np.pi*t/d); return filt(np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*(.5+.5*np.sin(2*np.pi*31*t)),150,900)*np.sin(np.pi*t/d)**2*.6
def stampf(): t=T(.5); return np.sin(2*np.pi*np.cumsum(55+90*np.exp(-t*35))/SR)*np.exp(-t*12)+filt(rng.standard_normal(len(t)),200,3000)*np.exp(-t*35)
def creak(d=1.0): t=T(d); f=90+40*np.sin(np.pi*t/d); return filt(np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*(.6+.4*np.sin(2*np.pi*23*t)),400,2500)*np.sin(np.pi*t/d)*.5
def clink(): a=ding(2600,.5)*.6; a[:len(ding(3900,.3))]+=ding(3900,.3)*.3; return a
def slurp(d=.4): t=T(d); return filt(rng.standard_normal(len(t)),400,2500)*np.sin(np.pi*t/d)*(.5+.5*np.sin(2*np.pi*35*t))
def shiver(d): t=T(d); return np.sin(2*np.pi*np.cumsum(180+30*np.sin(2*np.pi*14*t))/SR)*.15*np.sin(np.pi*t/d)
# night rain over the outdoor and kitchen shots
for n in ('A','D','E','F','G','H','K','Lx','M'): add(X,rain(NX[n]-S[n]+.1),S[n],.17 if n!='H' else .08)
add(X,thunder(),.1,.42,-.3)
v=L("Clive's customers vanish.")+.55
for i in range(4): add(X,popp(500+80*i),v+.22*i,.22,-.6+.4*i); add(X,whoo(.25,800,5000),v+.22*i,.08,-.6+.4*i)
op=E("Never met a lock he couldn't open.")-.35; add(X,click(),op,.5); add(X,ding(3200,.4),op+.02,.06); add(X,jingle(.5),L("Clive.")+.2,.12,-.3)
for k in range(int((NX['C']-S['C'])/.5)): add(X,tick(),S['C']+.1+k*.5,.28,-.4)
add(X,slide(900,500,.9),S['C']+.3,.05,.3)
lo=L("Locked out."); add(X,slam(),lo-.02,.55,.1); add(X,thunder(1.6),lo+.1,.15,.4)
ea=L("Exhibit A."); add(X,flash(),ea,.4,.2); add(X,popp(300),ea,.2)
ins=L("Inside."); add(X,thud(),ins+.1,.2,.4)
for q0,q1 in ((L("Locksmith near me."),E("Locksmith near me.")),(L("Locksmith near me. #2"),E("Locksmith near me. #2"))):
    for k in range(int((q1-q0+.1)/.1)): add(X,tap(),q0-.1+k*.1,.22,.3)
add(X,popp(480),L("Top result.")-.12,.35); add(X,popp(480),L("Top result. #2")-.1,.35); add(X,ding(1568,.6),L("Top result. #2"),.1)
fm=L("Forty minutes away."); add(X,hit((25,32),.8),fm,.12)
add(X,shiver(NX['G']-S['G']),S['G'],.25,-.1)
for k in range(2): add(X,snore(1.5),S['H']+.1+k*1.5,.32,-.1)
add(X,whoo(.6,300,3000),rv-.1,.2); add(X,thud(),rv+.2,.3)
for q in (S['J']+.35,S['J']+.6): add(X,thunder(1.8),q,.25,-.4)
h=L("He got his own."); add(X,popp(520),h,.35); add(X,ding(1760,.7),h+.05,.1)
lo2=L("Locked out. #2"); add(X,slam(),lo2-.05,.55,.1); add(X,thud(),L("Again.")+.1,.18)
cl=L("Clive. #2"); add(X,popp(400),cl-.05,.35); add(X,whoo(.4,400,5000),cl-.05,.15); add(X,ding(2093,.6),cl+.1,.12)
for k in range(9): add(X,step(),S['M']+.05+k*.11,.16,rng.uniform(-.3,.3))
dp=L("Door open."); add(X,jingle(.4),dp-.4,.2); add(X,click(),dp-.05,.4); add(X,creak(.8),dp,.35,.2)
cc=L("Case closed."); add(X,stampf(),cc+.1,.6); add(X,whoo(.2,600,6000),cc-.05,.15)
add(X,clink(),S['N']+.4,.15,-.2); add(X,slurp(.4),S['N']+1.0,.15,-.2); add(X,jingle(.4),S['N']+.3,.08,.5)
for n in [k for k,_ in BL][1:]: add(X,whoo(.24),S[n]-.08,.1)
add(X,popp(520),L("Comment ads,")-.12,.18); add(X,ding(1568,.7),L("Comment ads,")-.1,.08)
exec(src[src.index('def rev(b):'):])
