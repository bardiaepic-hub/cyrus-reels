# original score for the critic reel: little trattoria waltz (mandolin tremolo, accordion, pizzicato bass) and effects. writes music.wav and fx.wav
import re,json,math
TLj=json.load(open('timing.json')); END=math.ceil((TLj['end']+1.0)*12)/12+.0
src=open('../clay-hassan/sound.py').read(); head=src.split('B=60/112')[0].replace('DUR=47.9',f'DUR={END+.1:.2f}').replace('default_rng(5)','default_rng(73)'); exec(head)
exec(src.split('# ---------------- effects\n')[1].split("add(X,whoo(.35),0,.35)")[0])
TL={o[0]:o[1:] for o in TLj["lines"]}; L=lambda k:{"So Clive books. Clive eats.":23.528}.get(k,TL[k][0]); E=lambda k:TL[k][1]   # L: shot cut as rendered for the retake line
S={n:(0 if k is None else math.floor((L(k)-.12)*12)/12) for n,k in [("A",None),("B","This is Nina."),("C","This is Clive."),("D","Hungry, he checks her website on his phone."),("E","The menu's sideways."),("F","He pinches. He scrolls."),("G","And then it got worse."),
 ("H","Next door's Frank's Grill."),("I","So Clive books. Clive eats."),("J","His first five stars ever."),("K","That night, Nina sorts it."),("Lx","Next week, Clive's back."),("M","He gives Nina six stars."),("O","Does your website work on a phone?")]}
B=60/168   # one beat of the waltz (3 to a bar)
def mando(n,d=.5,g=1,trem=0):   # mandolin: bright double-string pluck, optional tremolo
    y=pluck(m(n),d+.1,.75,.993)[:int(d*SR)]*.7+pluck(m(n)*1.003,d+.1,.7,.993)[:int(d*SR)]*.5
    if trem: tt=np.arange(len(y))/SR; y=y*(.55+.45*np.abs(np.sin(2*np.pi*trem*tt)))
    return y*g
def acc(ns,d=.8,g=1):   # accordion: detuned reedy saws through a soft filter
    t=T(d); y=np.zeros(len(t))
    for n in ns:
        for dt in (0,.0035,-.003): f=m(n)*(1+dt); y+=2*((t*f)%1)-1
    y=filt(y,180,2600)/len(ns); return y*np.minimum(1,t/.04)*np.minimum(1,(d-t)/.08)*(1+.08*np.sin(2*np.pi*5*t))*g
def pz(n,d=.3): return pluck(m(n),d,.35,.985)
def tap(): t=T(.06); return filt(rng.standard_normal(len(t)),1500,7000)*np.exp(-t*70)
def kick(): t=T(.3); return np.sin(2*np.pi*np.cumsum(50+80*np.exp(-t*35))/SR)*np.exp(-t*12)
CH={'G':(43,(62,67,71)),'Em':(40,(64,67,71)),'C':(36,(64,67,72)),'D7':(38,(62,66,72)),'Am':(45,(64,69,72)),'B7':(47,(63,66,71)),'Cm':(36,(63,67,72)),'Ab':(44,(63,68,72))}
def waltz(t0,t1,seq,g=1,dr=1,ac=1):
    i=0
    while t0+i*B<t1-.1:
        t=t0+i*B; r,ns=CH[seq[(i//3)%len(seq)]]; bt=i%3
        if bt==0: add(M,pz(r-12 if r>40 else r,.45),t,.6*g,-.05); add(M,kick(),t,.25*g*dr)
        else: add(M,acc(ns,B*.8,.22*g*ac),t,1,.25); add(M,tap(),t,.08*g*dr,.35)
        i+=1
def tune(t0,notes,g=.22,p=-.2,trem=0):
    t=t0
    for n,d in notes:
        if n: add(M,mando(n,d*B+.05,1,trem),t,g,p)
        t+=d*B
    return t
# A: the hook, hungry critic outside: sly minor waltz, a sour pull on "restaurant"
waltz(.03,S['B'],['Em','Am','B7','Em'],.85,ac=.8)
tune(.12,[(71,1),(72,1),(71,1),(67,2),(64,1),(66,1),(67,1),(66,1),(63,3)],.2)
# B: Nina's kitchen, bright waltz in G with mandolin tremolo
waltz(S['B'],S['C'],['G','Em','C','D7'],1.0)
tune(S['B']+.1,[(74,2),(71,1),(79,2),(78,1),(76,1),(74,1),(72,1),(71,3)],.22,trem=13)
# C: the critic, sneaky pizzicato in E minor, a raised eyebrow sting
for i in range(int((S['D']-S['C'])/(B))): t=S['C']+i*B; add(M,pz([40,47,52,47,43,47,40,45,47][i%9],.3),t,.5,.1); add(M,tap(),t+B*.5,.06,.3) if i%3 else None
q=L("He's never given anyone five stars."); add(M,acc((63,66,70),.9,.2),E("He's never given anyone five stars.")-.2,1,-.2)
# D E F: the hungry phone check, minor waltz thinned out, wobbly at "back to the start"
waltz(S['D'],S['G'],['Em','Am','B7','Em'],.75,dr=.7,ac=.7)
tune(S['E']+.1,[(71,1),(None,1),(70,1),(69,2),(None,1),(68,1),(67,3)],.16)
b=L("Back to the start."); add(M,slide(660,330,.7),b+.1,.07); add(M,mando(59,.8),b+.1,.18)
# G: and then it got worse: a drone and Frank's grill swagger
x=T(S['H']-S['G']); d=len(x)/SR; add(M,(np.sin(2*np.pi*41.2*x)+.5*np.sin(2*np.pi*43.65*x)+.3*np.sin(2*np.pi*82.4*x))*np.minimum(1,x/.08)*np.minimum(1,(d-x)/.2),S['G'],.14)
for i in range(6): add(M,acc((60-2*i,64-2*i),.25,.2),S['G']+.35+i*.18,1,.2)
# H I: Frank's grill, brassy stomping bass in C minor
FB=[36,36,43,46,48,46,43,39]; BB=60/120
for i in range(int((S['J']-S['H'])/(BB*.5))):
    t=S['H']+i*BB*.5; add(M,pz(FB[i%8],.35),t,.55,-.05); add(M,kick() if i%2==0 else tap(),t,.35 if i%2==0 else .12,.2)
    if i%4==2: add(M,acc((60,63,67),BB*.4,.18),t,1,.25)
g5=L("Clive gives Frank five stars."); [add(M,mando([67,72,75,79,84][k],.5),g5+.35+k*.14,.16,-.4+.2*k) for k in range(5)]
# J: front page, a sad slow accordion
x=S['J']; add(M,acc((60,63,67),1.2,.25),x+.2,1); add(M,acc((59,62,67),1.4,.25),x+1.5,1); add(M,pz(31,1.2),x+.2,.5); add(M,pz(31,1.2),x+1.5,.5)
# K: the fix at night, rising arpeggio back into G
for i in range(12): add(M,mando([67,71,74,79][i%4]+12*(i//8),.4),S['K']+.15+i*.17,.14+.008*i,-.4+.07*i)
waltz(L("Proper site, one tap to book."),S['Lx'],['G','C','D7','G'],.9)
# Lx M O: the payoff, full waltz with the tune, then the end chord
waltz(S['Lx'],END-1.0,['G','Em','C','D7','G','Em','Am','D7'],1.0)
tune(S['Lx']+.1,[(74,2),(71,1),(79,2),(78,1),(76,1),(74,1),(72,1),(71,3)],.2,trem=13)
s6=L("He gives Nina six stars."); [add(M,mando([67,71,74,79,83,86][k],.5),s6+.25+k*.13,.15,-.5+.2*k) for k in range(6)]
rc=L("Frank wants a recount."); add(M,acc((58,61,64),.6,.2),rc+.1,1,.3); add(M,pz(34,.6),rc+.1,.4)
tune(S['O']+.2,[(79,1),(78,1),(79,1),(83,2),(81,1),(79,3)],.18,trem=13)
add(M,acc((55,62,67,71),1.6,.3),END-1.0,1); add(M,pz(31,1.5),END-1.0,.6); add(M,mando(79,1.4,1,13),END-1.0,.2)
# ---------------- effects
def rumble(d=.9): t=T(d); return filt(rng.standard_normal(len(t)),35,160)*(.6+.4*np.sin(2*np.pi*7*t))*np.sin(np.pi*t/d)*2.5
def sizzle(d): t=T(d); return filt(rng.standard_normal(len(t)),3000,11000)*(.5+.5*np.abs(np.sin(2*np.pi*3.1*t)))*np.minimum(1,t/.2)*np.minimum(1,(d-t)/.2)
def scribble(d): t=T(d); return filt(rng.standard_normal(len(t)),1800,6000)*(.4+.6*np.abs(np.sin(2*np.pi*9*t)))*np.minimum(1,t/.03)*np.minimum(1,(d-t)/.03)
def key(): t=T(.05); return filt(rng.standard_normal(len(t)),2000,8000)*np.exp(-t*90)
def chomp(): t=T(.12); return filt(rng.standard_normal(len(t)),300,2500)*np.exp(-t*30)
def thwap(): t=T(.25); return filt(rng.standard_normal(len(t)),400,5000)*np.exp(-t*25)+np.sin(2*np.pi*110*t)*np.exp(-t*30)*.6
def neonbuzz(d): t=T(d); return filt(np.sign(np.sin(2*np.pi*120*t)),200,2500)*.25*(1+.6*(np.sin(2*np.pi*3.3*t)>.7))
def doorbell(): return ding(1318,1.0)*.7+np.concatenate([np.zeros(int(.12*SR)),ding(1046,.88)])[:int(SR*1.0)]*.6
def boing(f=180,d=.6): t=T(d); return np.sin(2*np.pi*np.cumsum(f*(1+.6*np.sin(2*np.pi*14*t)*np.exp(-t*5)))/SR)*np.exp(-t*5)*np.minimum(1,t/.004)
add(X,whoo(.4),0,.3); add(X,rumble(.9),.05,.5); add(X,rumble(.8),2.4,.45)
for n in ['B','C','D','E','F','G','H','I','J','K','Lx','M','O']: add(X,whoo(.24),S[n]-.08,.22)
add(X,sizzle(S['C']-S['B']),S['B'],.12,.3)
u=S['C']; add(X,scribble(1.3),u+.05,.1,.2); add(X,scribble(1.0),u+2.8,.1,.2)
a=L("He's never given anyone five stars.")
for i in range(5): add(X,popp(500+60*i),a+.25+i*.13,.2,-.5+.25*i)
add(X,slide(700,180,.6),a+1.3,.08)
d0=S['D']; add(X,rumble(.7),d0+.05,.45); add(X,whoo(.3,800,5000),d0+.25,.2)
e0=S['E']; add(X,ding(1046,.3),e0+.1,.05)
f0=S['F']
for k in range(6): add(X,key(),f0+.15+k*.28,.2,.2)
b=L("Back to the start.")
for k in range(8): add(X,popp(900),b+k*.12,.06,.1)
g0=S['G']; add(X,whoo(.35,200,2500),g0+.1,.4); add(X,thud(),g0+.5,.45); add(X,neonbuzz(S['H']-g0-.6),g0+.6,.06,.3); add(X,step(),g0+.6,.3,.4); add(X,step(),g0+.85,.3,.4)
tp=L("Their site just works.")+.15; add(X,key(),tp,.4); add(X,popp(600),tp+.15,.3); [add(X,ding(1568*2**([0,4,7][i]/12),.5),tp+.2+i*.06,.08) for i in range(3)]
i0=S['I']; [add(X,key(),i0+.1+k*.1,.2) for k in range(4)]
ea=L("So Clive books. Clive eats.")+.75
for k in range(6): add(X,chomp(),ea+.05+k*.4,.35,-.1)
add(X,ding(2793,.3),ea,.06)
for i in range(5): add(X,popp(520+70*i),g5+.35+i*.14,.22,-.5+.25*i)
j0=S['J']; add(X,whoo(.8,300,4000),j0+.05,.35); add(X,thwap(),j0+.8,.5,.3)
k0=L("That night, Nina sorts it.")
for k in range(12): add(X,key(),k0+.3+k*.1,.2)
o_=L("Proper site, one tap to book."); add(X,whoo(.5,600,6000),k0+.6,.2); add(X,popp(520),o_,.3)
for i in range(6): add(X,ding(1568*2**([0,4,7,12,16,19][i]/12),.6),o_+.05+i*.055,.08,-.5+.2*i)
t2=E("Proper site, one tap to book.")-.55; add(X,key(),t2,.35)
l0=L("One tap, and he's in.")+.15; add(X,key(),l0,.4); add(X,popp(700),l0+.05,.25); go=E("One tap, and he's in.")-.35
add(X,doorbell(),go+.2,.25,-.3); [add(X,step(),go+i*.1,.3,-.3+.1*i) for i in range(5)]
for i in range(6): add(X,popp(500+60*i),s6+.25+i*.13,.22,-.5+.2*i)
rc=L("Frank wants a recount."); [add(X,step(),rc-.45+i*.12,.3,.5) for i in range(4)]; add(X,boing(150,.5),rc+.1,.15,.4)
add(X,popp(520),L("Comment site,")-.12,.18); add(X,ding(1568,.7),L("Comment site,")-.1,.08)
exec(src[src.index('def rev(b):'):])
