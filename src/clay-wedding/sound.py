# original score (music box wedding waltz in 3/4, pizzicato, sleigh bells) and effects for the wedding reel. writes music.wav and fx.wav
import re,json,math
src=open('../clay-hassan/sound.py').read(); head=src.split('B=60/112')[0].replace('DUR=47.9','DUR=44.3').replace('default_rng(5)','default_rng(23)'); exec(head)
exec(src.split('# ---------------- effects\n')[1].split("add(X,whoo(.35),0,.35)")[0])
TL={o[0]:o[1:] for o in json.load(open('timing.json'))['lines']}; L=lambda k:TL[k][0]; E=lambda k:TL[k][1]
S={n:(0 if k is None else math.floor((L(k)-.12)*12)/12) for n,k in [("A",None),("B","This is Mel."),("C","She's growing peonies for the wedding."),("D","Then the invite arrives."),("E","And then it got worse."),("F","She rings her sister."),("G","I looked you up."),
 ("H","So she checks her website."),("I","That was six Christmases ago."),("J","That night, she fixes it."),("K","Then, on the big day,"),("Lx","The bride wants peonies."),("M","So the owner walks over."),("N","And buys every last one."),("O","Does your website look closed?")]}
END=44.25
B=60/150  # one waltz beat
def bell(n,d=1.6,g=1):
    t=T(d); f=m(n); y=(np.sin(2*np.pi*f*t)+.42*np.sin(2*np.pi*f*3.01*t)*np.exp(-t*7)+.18*np.sin(2*np.pi*f*5.2*t)*np.exp(-t*14))*np.exp(-t*2.6)*np.minimum(1,t/.002)
    return y*g
def pz(n,d=.4): return pluck(m(n),d,.55,.985)
def jingle(d=.18):
    t=T(d); y=np.zeros(len(t))
    for k in range(5): o=int(rng.uniform(0,.05)*SR); s=T(.12); y[o:o+len(s)]+=np.sin(2*np.pi*rng.uniform(5200,7600)*s)*np.exp(-s*30)
    return filt(y,3000)*.7
CH={'F':(41,(65,69,72)),'Bb':(46,(65,70,74)),'C':(36,(64,67,70)),'Dm':(38,(65,69,74)),'Gm':(43,(67,70,74)),'A':(45,(64,69,73)),'Fm':(41,(65,68,72)),'Db':(37,(65,68,73)),'Eb':(39,(67,70,75))}
def waltz(t0,t1,seq,mel=None,g=1,box=True,mg=1):
    i=0
    while t0+i*B<t1-.1:
        t=t0+i*B; r,ch=CH[seq[(i//3)%len(seq)]]
        if i%3==0: add(M,bass(m(r),.6),t,.5*g); add(M,dum(),t,.18*g)
        else: [add(M,pz(n),t,.17*g,(-.35,0,.35)[k]) for k,n in enumerate(ch)]
        if i%3==2: add(M,shk(),t+B/2,.06*g,.4)
        i+=1
    if mel:
        for q,n in mel:
            if t0+q*B<t1-.1: add(M,bell(n+12 if box else n),t0+q*B,.3*g*mg,-.15); add(M,pz(n),t0+q*B,.18*g*mg,.2)
# A: the bridal phrase on a music box, then the last note goes sour on "different florist"
br=[(0,60),(1,65),(1.75,65),(2,65),(3,60),(4,67),(4.75,64),(5,65)]
waltz(.03,S['B'],['F','F','C','F'],[(q,n) for q,n in br],.8)
q=L("With a different florist."); [add(M,bell(n,1.4),q+.05*i,.28,-.3+.3*i) for i,n in enumerate((64,66,71))]; add(M,slide(392,330,.7),q+.25,.06)
# B: sweet and busy
m1=[(0,72),(1,74),(2,76),(3,77),(5,72),(6,69),(7,70),(8,72),(9,74),(11,69)]
waltz(S['B'],S['C'],['F','Bb','C','F'],m1,1.0)
# C: night, secret, tiptoe
for i in range(int((S['D']-S['C'])/(B*.5))):
    t=S['C']+i*B*.5; add(M,pz((65,69,72,77,72,69)[i%6],.25),t,.2 if i%2 else .26,-.3+.6*(i%2))
for i,n in enumerate((84,81,77,81,84,89)): add(M,bell(n,1.0),S['C']+.4+i*.42,.09,.3)
# D: the invite. warm, then a sting on Bloom and Co
waltz(S['D'],L("Flowers by Bloom and Co.")-.05,['F','Dm','Bb','C'],[(0,72),(1,77),(2,76),(3,74),(4.5,72)],.85)
q=L("Flowers by Bloom and Co.")+.45; [add(M,pz(n,1.2),q,.32,(-.4,0,.4)[k]) for k,n in enumerate((61,64,67))]; add(M,bass(m(37),1.2),q,.6)
# E: got worse, low drone and falling plucks
x=T(S['F']-S['E']); d=len(x)/SR; add(M,(np.sin(2*np.pi*43.65*x)+.5*np.sin(2*np.pi*46.2*x)+.3*np.sin(2*np.pi*87.3*x))*np.minimum(1,x/.08)*np.minimum(1,(d-x)/.2),S['E'],.26)
for i in range(10): add(M,pz(62-i,.3),S['E']+.3+i*.17,.12+.015*i)
# F G: the call, a slow minor waltz
waltz(S['F'],S['H'],['Dm','Gm','A','Dm'],[(0,74),(1,72),(2,70),(3,69),(5,65),(6,70),(7,69),(8,67),(9,65),(11,64)],.75,mg=.8)
# H I: the old website, a sad music box with slow sleigh bells
waltz(S['H'],S['J'],['Fm','Db','Eb','Fm'],[(0,77),(1,75),(2,72),(3,73),(5,72),(6,70),(8,68),(9,67),(11,65)],.6,mg=1.1)
for i in range(int((S['J']-S['H'])/(B*1.5))): add(M,jingle(),S['H']+i*B*1.5,.12,.4)
# J: the fix, rising arpeggios into the major
for i in range(12): add(M,pz((65,69,72,77)[i%4]+12*(i//4),.4),S['J']+.1+i*.15,.18+.01*i)
waltz(S['J']+1.9,S['K'],['F','Bb','C','F'],[(0,77),(1,81),(2,84),(3,81),(4,79),(5,77)],1.0)
q=L("Open today."); [add(M,bell(n,1.6),q+.04*i,.22,-.4+.2*i) for i,n in enumerate((77,81,84,89))]
for i in range(6): add(M,jingle(.2),q+i*.2,.14,-.3+.12*i)
# K L: panic, fast tremolo
for i in range(int((S['M']-S['K'])/.1)):
    t=S['K']+i*.1; tl=L("They've got none.")
    if t>tl-.05 and t<tl+.9: continue
    add(M,pz((62,65,69,70)[(i//4)%4] if i%2 else 50,.15),t,.13+.03*(i%2),-.4+.8*(i%2))
for i in range(4): add(M,thud(),S['K']+i*B*1.5,.12)
tl=L("They've got none."); add(M,slide(600,180,.7),tl+.1,.08); add(M,pz(38,1.4),tl+.05,.5)
# M: sneaky walk over the road
W=[38,41,45,46,45,41,38,37]
for i in range(int((S['N']-S['M'])/(B*.75))): t=S['M']+i*B*.75; add(M,pluck(m(W[i%8]),.4,.35,.99),t,.34); add(M,ka(),t+B*.37,.12,.3)
# N: the payoff, he buys the lot
[add(M,bell(n,1.6),S['N']+.1+.06*i,.3,-.5+.2*i) for i,n in enumerate((65,69,72,77,81,84))]
waltz(S['N']+.5,S['O'],['F','Bb','C','F'],m1,1.05)
# O: the end card, full waltz and the bridal phrase answered
waltz(S['O'],END-1.2,['F','Dm','Bb','C'],[(0,72),(1,77),(1.75,77),(2,77),(3,72),(4,79),(4.75,76),(5,77),(6,81),(7,84),(8,81),(9,77)],.6)
[add(M,bell(n,2.0),END-1.2,.22,(-.4,-.2,.2,.4)[i]) for i,n in enumerate((65,69,72,77))]; add(M,bass(m(29),1.2),END-1.2,.6)
# ---------------- effects
def paper(d=.25): t=T(d); return filt(rng.standard_normal(len(t)),1500,7000)*np.sin(np.pi*t/d)*(1+.5*np.sin(2*np.pi*31*t))
def ringtone(): t=T(.9); return (np.sin(2*np.pi*425*t)+np.sin(2*np.pi*450*t))*((t<.4)|((t>.55)&(t<.9)))*.4
def neonbuzz(d): t=T(d); return filt(np.sign(np.sin(2*np.pi*120*t)),200,2500)*.25*(1+.6*(np.sin(2*np.pi*3.3*t)>.7))
def till(): t=T(.9); return ding(2093,.9)[:len(t)]*.6+ding(2637,.9)[:len(t)]*.4
def wind(d): t=T(d); return filt(rng.standard_normal(len(t)),300,1200)*np.sin(np.pi*t/d)**1.5*(1+.4*np.sin(2*np.pi*.8*t))
add(X,whoo(.4),0,.3); add(X,thud(),.25,.25)
for i in range(3): add(X,ding(1400+200*i,.3),1.0+i*.5,.05,.4)
for n in ['B','C','D','E','F','G','H','I','J','K','Lx','M','N','O']: add(X,whoo(.24),S[n]-.08,.24)
c=L("She's growing peonies for the wedding.")
for i in range(18): add(X,popp(500+40*(i%6)),c+.25+i*.13,.16,rng.uniform(-.6,.6))
add(X,popp(300),L("In secret.")+.05,.12)
d0=S['D']; add(X,whoo(.6,600,5000),d0+.05,.3); add(X,paper(),L("Then the invite arrives.")+.6,.5); add(X,popp(360),L("Then the invite arrives.")+.95,.35); add(X,ding(1760,.5),L("Then the invite arrives.")+1.2,.1)
e0=S['E']; add(X,whoo(.35,200,2500),e0+.1,.4); add(X,thud(),e0+.5,.8); add(X,neonbuzz(S['F']-e0-.6),e0+.6,.12,.3)
add(X,ringtone(),S['F']+.05,.09,-.3); add(X,popp(240),L("Why didn't you ask me?")-.05,.2)
add(X,popp(500),S['G']+.1,.15); add(X,slide(700,420,.4),L("I thought you'd closed down.")+1.0,.08)
h=L("Closed for Christmas."); add(X,thud(),h,.35); add(X,ding(988,.8),h+.05,.12)
i0=S['I']; add(X,slide(1200,300,.9),i0+.05,.07,.4); add(X,popp(200),L("That was six Christmases ago.")+.45,.4); add(X,ding(740,.6),L("That was six Christmases ago.")+.5,.12)
j=L("That night, she fixes it."); add(X,whoo(.5,400,6000),j+.5,.35); add(X,whoo(.3,800,7000),j+.85,.2); add(X,popp(520),L("Fresh photos.")+.05,.25); add(X,popp(620),L("Open today.")-.02,.35)
k=S['K']; add(X,ringtone(),k+.05,.14,.3); [add(X,step(),L("Bloom and Co panics.")+i*.12,.25,(-1)**i*.3) for i in range(8)]
tl=L("They've got none."); add(X,wind(1.6),tl-.2,.25); add(X,thud(),tl,.25)
for i in range(int((S['N']-S['M'])/.47)): add(X,step(),S['M']+.15+i*.47,.18,-.2+.1*(i%2))
add(X,ding(2400,.4),S['M']+2.3,.1,.4)
n0=L("And buys every last one.")
for i in range(34): add(X,popp(420+15*(i%10)),n0+.05+.03*i,.09,rng.uniform(-.6,.6))
add(X,till(),n0+1.1,.3,.3)
add(X,popp(520),L("Comment site,")-.12,.18); add(X,ding(1568,.7),L("Comment site,")-.1,.08)
exec(src[src.index('def rev(b):'):])
