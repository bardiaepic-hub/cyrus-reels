# original score (cheeky pizzicato oom-pah) and effects for the billboard reel. writes music.wav and fx.wav
import re,json,math
src=open('../clay-hassan/sound.py').read(); head=src.split('B=60/112')[0].replace('DUR=47.9','DUR=48.0').replace('default_rng(5)','default_rng(11)'); exec(head)
exec(src.split('# ---------------- effects\n')[1].split("add(X,whoo(.35),0,.35)")[0]); exec(re.search(r'def whistle.*?\n(?=add)',src,re.S).group(0))
TL={o[0]:o[1:] for o in json.load(open('timing.json'))['lines']}; L=lambda k:TL[k][0]; E=lambda k:TL[k][1]
S={n:(0 if k is None else math.floor((L(k)-.12)*12)/12) for n,k in [("A",None),("B","This is Big Barry."),("C","He even sold his van"),("D","This is Tina."),("E","Barry thinks that's hilarious."),("F","Then, right under Barry's massive face,"),("G","The whole street's getting soaked."),("H","Emergency plumber, near me."),("I","She turns up."),("J","Barry's phone?"),("K","Then Barry gets home."),("Lx","No van. No tools."),("M","And guess who turns up."),("N","Want to be the one they find?")]}
B=60/126
def tuba(n,d=.34): t=T(d); f=m(n); y=sum(a*np.sin(2*np.pi*f*k*t+.2*np.sin(2*np.pi*f*t)) for k,a in ((1,1),(2,.55),(3,.3),(4,.14))); return y*np.minimum(1,t/.018)*np.minimum(1,(d-t)/.08)*np.exp(-t*2)
CH={'C':(36,43,(64,67,72)),'F':(41,48,(65,69,72)),'G':(43,38,(62,67,71)),'Am':(45,40,(64,69,72)),'Dm':(38,45,(62,65,69)),'Fm':(41,48,(65,68,72))}
def oom(t0,t1,seq,mel=None,g=1,dr=1):
    i=0
    while t0+i*B<t1-.12:
        t=t0+i*B; r,fi,ch=CH[seq[(i//4)%len(seq)]]
        if i%2==0: add(M,tuba(r if i%4==0 else fi),t,.42*g); add(M,dum(),t,.32*g*dr)
        else: [add(M,pluck(m(n),.35,.6,.985),t,.24*g,(-.3,0,.3)[k]) for k,n in enumerate(ch)]; add(M,tek(),t,.24*g*dr,.2)
        add(M,shk(),t+B/2,.12*g*dr,.4); i+=1
    if mel:
        for q,n in mel:
            if t0+q*B<t1-.1: add(M,pluck(m(n),.6,.7,.993),t0+q*B,.42*g,-.15); add(M,pluck(m(n+12),.4,.6,.99),t0+q*B+.01,.16*g,.35)
m1=[(0,72),(.75,71),(1,72),(2,76),(3,79),(4,77),(4.75,76),(5,77),(6,81),(7,77),(8,79),(8.75,78),(9,79),(10,83),(11,81),(12,79),(13,76),(14,72)]
m2=[(0,76),(.5,79),(1,76),(2,72),(2.5,74),(3,76),(4,77),(4.5,81),(5,77),(6,74),(7,71),(8,72)]
oom(.02,S['C'],['C','F','G','C','Am'],m1+[(a+16,b) for a,b in m2]); oom(S['C'],S['D'],['F','G'],[(0,77),(.5,76),(1,74),(1.5,72),(2,71),(3,67)],.9)
oom(S['D'],S['E'],['C','Am','F','G'],[(0,84),(1,83),(1.5,84),(2,79),(3,76),(4,77),(5,81),(6,79),(7,83)],.75,.6)
for i in range(3): [add(M,tuba(n,.16),S['E']+i*.42+k*.13,.5) for k,n in enumerate((48,47,46))]
# tension, then the burst
x=T(L("a pipe bursts.")-S['F']); d=len(x)/SR; add(M,(np.sin(2*np.pi*49*x)+.5*np.sin(2*np.pi*52*x))*np.minimum(1,x/.4)*np.minimum(1,(d-x)/.05),S['F'],.30)
for i in range(18): add(M,pluck(m(48+i),.25,.5),S['F']+.5+i*(d-.55)/18,.10+.022*i)
oom(L("a pipe bursts.")+.05,S['H'],['Am','Dm','Am','G'],[(k*.5,(81,80,81,76,77,76,74,72)[k%8]) for k in range(24)],.95,1.15)
for i in range(7): add(M,pluck(m((60,64,67)[i%3]),.3,.5),S['H']+i*B/2,.28)
q=L("And up pops Tina."); [add(M,pluck(m(n),1.2,.7,.998),q+.05*i,.55) for i,n in enumerate((60,64,67,72,76))]; oom(q+.35,S['J']-.05,['C','F','C','G'],m1,1.1,1.15)
for a,n in ((S['J'],57),(S['J']+.7,56),(L("Not one call."),55),(L("Not one call.")+.55,50)): add(M,pluck(m(n),1.5,.35,.998),a,.6)
add(M,whistle([(76,.18),(74,.18),(72,.18),(68,.7)]),S['J']+.35,.11,.2)
q=L("And his own kitchen's underwater."); 
for i in range(3): add(M,tuba((43,42,41)[i],.26),S['K']+.05+i*.32,.45)
[add(M,tuba(n,.9),q,.32) for n in (41,47,53)]; oom(q+.75,S['Lx'],['Fm'],None,.7,.7)
for i in range(6): add(M,tuba((45,40)[i%2],.28),S['Lx']+i*B,.36); add(M,pluck(m((69,68,67,66,65,64)[i]),.7),S['Lx']+(i+.5)*B,.32)
for i in range(8): add(M,ka(),S['M']+i*.055,.10+.05*i)
[add(M,pluck(m(n),1.4,.75,.998),S['M']+.47+.045*i,.6) for i,n in enumerate((60,64,67,72,76,79))]; [add(M,tuba(n,.22),a,.5) for a,n in ((S['M']+1.35,43),(S['M']+1.6,36))]
oom(S['N'],47.0,['C','F','G','C'],m1,.95); [add(M,pluck(m(n),1.0,.7,.999),47.05,.5) for n in (48,60,64,67,72)]; add(M,tuba(36,.7),47.05,.5)
# effects
def water(d): t=T(d); y=filt(rng.standard_normal(len(t)),500,5200); return y*(1+.35*filt(rng.standard_normal(len(t)),None,9)*30)*np.minimum(1,t/.05)*np.minimum(1,(d-t)/.35)
def drip(f=900): t=T(.12); return np.sin(2*np.pi*np.cumsum(f*(1+1.4*t/.12))/SR)*np.exp(-t*32)
def ring(): t=T(.36); return (np.sin(2*np.pi*1320*t)+np.sin(2*np.pi*1650*t))*(np.sin(2*np.pi*21*t)>0)*np.minimum(1,t/.004)*np.exp(-t*3)
def creak(a,b,d): t=T(d); return filt(np.sign(np.sin(2*np.pi*np.cumsum(a+(b-a)*t/d+18*np.sin(2*np.pi*7*t))/SR)),400,2600)*np.sin(np.pi*t/d)
add(X,whoo(.5,200,2600),0,.4); add(X,thud(),.12,.6); add(X,ding(1568,.8),2.0,.12)
for n in 'BCDEFGHIJKM': add(X,whoo(.24),S[n]-.08,.26)
add(X,ding(2349,.5),L("Biggest one in town."),.14)
c=S['C']; add(X,popp(300),c+.12,.35); add(X,ding(2637,.3),c+.12,.14); add(X,ding(3136,.4),c+.22,.14); t=T(1.6); eng=filt(np.sign(np.sin(2*np.pi*np.cumsum(48+38*t)/SR)),60,650)*np.minimum(1,t/.2)*np.exp(-t*1.3); add(X,eng,c+.5,.22,.4); [add(X,filt(np.sin(2*np.pi*392*T(.13))+np.sin(2*np.pi*494*T(.13)),200),c+q,.12,.3) for q in (.85,1.05)]
q=L("Just a little Google ad."); add(X,slide(300,900,.25),q-.05,.12); add(X,popp(520),q+.15,.35); add(X,ding(1976,.6),q+.45,.16)
for i in range(4): t=T(.12); add(X,filt(np.sign(np.sin(2*np.pi*(210-14*i)*t)),300,1800)*np.sin(np.pi*t/.12),S['E']+.12+i*.24,.08)
b=L("a pipe bursts."); add(X,creak(90,210,.75),b-.8,.14); 
for i in range(6): add(X,tek(),b-.7+i*.11,.25+.05*i)
add(X,thud(),b,1.0); add(X,filt(rng.standard_normal(int(.3*SR)),700)*np.exp(-T(.3)*12)[:int(.3*SR)],b,.4); add(X,water(S['H']-b),b,.13); add(X,ding(620,.6),b+1.05,.2,.5)
for i in range(3): add(X,popp(520+90*i),L("They all get their phones out.")+.1*i,.3,-.4+.4*i)
k=L("Emergency plumber, near me."); [add(X,filt(rng.standard_normal(int(.03*SR)),1800,8000)*np.exp(-T(.03)*120)[:int(.03*SR)],k+i*.05,.28,.1) for i in range(24)]; q=L("And up pops Tina."); add(X,ding(2093,.6),q-.2,.18); add(X,popp(280),q+.12,.55); add(X,slide(350,1100,.22),q+.05,.12); [add(X,ding(1568*2**(j/12),.4),q+.2+.05*i,.1,-.5+.2*i) for i,j in enumerate((0,4,7,12,16))]
f=L("She fixes it."); add(X,water(f+.6-S['I']),S['I'],.10,.3); [add(X,ding(700+60*i,.2),f+.08+i*.16,.22,.3) for i in range(3)]; add(X,creak(260,120,.4),f+.15,.12,.3); add(X,thud(),f+.6,.35)
r=L("And her phone does not stop ringing."); [add(X,ring(),r+i*.4,.13,-.4+.25*i) for i in range(4)]; [add(X,popp(400+60*i),r+.05+.24*i,.26,-.5+.2*i) for i in range(6)]
t=T(1.7); add(X,filt(rng.standard_normal(len(t)),250,900)*np.sin(np.pi*t/1.7)**1.5,S['J'],.22); 
for i in range(7): add(X,ka(),S['J']+.35+i*.27+.03*(i%3),.05)
u=S['K']; add(X,water(S['N']-u),u,.05,.1); [add(X,filt(water(.4),200,1500),u+.05+i*.24,.18,-.4+.2*i) for i in range(3)]; q=L("And his own kitchen's underwater."); add(X,thud(),q,.5)
for i in range(14): add(X,drip(700+rng.random()*700),u+.6+i*.5+rng.random()*.2,.16,rng.uniform(-.7,.7))
q=L("So he gets his phone out."); add(X,popp(420),q+.05,.25); add(X,ding(1175,.4),q+.4,.09)
def quack(): t=T(.17); return filt(np.sign(np.sin(2*np.pi*np.cumsum(330-500*t)/SR)),500,2600)*np.sin(np.pi*t/.17)**.6
u=S['M']; add(X,filt(water(.45),250,2200),u+.35,.3,.5); add(X,popp(260),u+.45,.4,.3); add(X,ding(2637,.7),u+.62,.18,.4); add(X,quack(),u+1.72,.13,0)
u=S['N']; add(X,whoo(.3),u-.05,.35); add(X,popp(520),L("Comment ads,"),.32); add(X,ding(1568,.7),L("Comment ads,")+.04,.18); add(X,popp(600),L("and I'll DM you how to get started."),.24)
exec(src[src.index('def rev(b):'):])
