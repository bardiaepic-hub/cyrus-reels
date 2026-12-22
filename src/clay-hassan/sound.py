# original score (oud-style plucks + hand drums) and effects, synthesised. writes music.wav and fx.wav
import numpy as np, wave
from scipy.signal import lfilter, butter, sosfilt
SR=44100; DUR=47.9; N=int(SR*DUR); rng=np.random.default_rng(5)
def bus(): return np.zeros((2,N))
M=bus(); X=bus()
def add(b,s,t,g=1,p=0):
    i=int(t*SR)
    if i<0 or i>=N: return
    s=s[:N-i]; b[0,i:i+len(s)]+=s*g*np.cos((p+1)*np.pi/4)*1.41; b[1,i:i+len(s)]+=s*g*np.sin((p+1)*np.pi/4)*1.41
T=lambda d:np.arange(int(d*SR))/SR
def filt(x,lo=None,hi=None):
    if lo: x=sosfilt(butter(2,lo,'hp',fs=SR,output='sos'),x)
    if hi: x=sosfilt(butter(2,hi,'lp',fs=SR,output='sos'),x)
    return x
_c={}
def pluck(f,d=.9,br=.5,damp=.996):
    k=(round(f,2),d,br,damp)
    if k not in _c:
        P=SR/f; n=int(P-.5); fr=P-.5-n; ex=np.zeros(int(d*SR)); e_=rng.uniform(-1,1,n); e_=lfilter([br],[1,br-1],e_); ex[:n]=e_-np.roll(e_,int(n*.18))
        a=np.zeros(n+3); a[0]=1; a[n]=-damp*.5*(1-fr); a[n+1]=-damp*.5; a[n+2]=-damp*.5*fr
        y=lfilter([1],a,ex); y*=np.minimum(1,(len(y)-np.arange(len(y)))/(.05*SR)); y=filt(y,90); _c[k]=y/np.max(np.abs(y))
    return _c[k]
def dum(): t=T(.4); return np.sin(2*np.pi*np.cumsum(62+70*np.exp(-t*38))/SR)*np.exp(-t*11)
def tek(): t=T(.12); return filt(rng.standard_normal(len(t)),1800,7500)*np.exp(-t*48)*.8+np.sin(2*np.pi*820*t)*np.exp(-t*60)*.5
def ka(): t=T(.07); return filt(rng.standard_normal(len(t)),3500)*np.exp(-t*80)*.6
def shk(): t=T(.06); return filt(rng.standard_normal(len(t)),6500)*np.exp(-t*70)*.5
def bass(f,d=.5): t=T(d); return (np.sin(2*np.pi*f*t)+.35*np.sin(4*np.pi*f*t))*np.minimum(1,t/.006)*np.exp(-t*4.5)
def m(n): return 440*2**((n-69)/12)
B=60/112
# D hijaz: D Eb F# G A Bb C
def bar(t,notes,g=.5,dr=1,oct2=False,root=38):
    for q,n in notes:
        add(M,pluck(m(n)),t+q*B,g*(1+.1*rng.standard_normal()),-.25); 
        if oct2: add(M,pluck(m(n+12),.6),t+q*B+.012,g*.4,.35)
    for q,n in ((0,root),(1.5,root),(2.5,root+7)): add(M,bass(m(n)),t+q*B,.42)
    if dr:
        for q,f,gg in ((0,dum,.6),(.5,tek,.28),(1.5,tek,.3),(2,dum,.5),(3,tek,.36),(2.75,ka,.2),(3.5,ka,.25)): add(M,f(),t+q*B,gg*dr,.1)
        for i in range(8): add(M,shk(),t+i*.5*B,.10+.05*(i%2),.4)
R1=[(0,62),(.5,63),(1,66),(1.5,67),(2,69),(2.5,67),(3,66),(3.5,63)]; R2=[(0,62),(.75,66),(1.5,63),(2,62),(2.5,60),(3,62)]; R3=[(0,69),(.5,70),(1,69),(1.5,67),(2,66),(2.5,67),(3,66),(3.5,63)]; R4=[(0,67),(.5,66),(1,63),(1.5,66),(2,62),(3,62),(3.5,62)]
L=4*B; t=.05
seq=[R1,R2,R3,R4,R1,R3,R4]           # to ~15.05
for i,r in enumerate(seq): bar(t+i*L,r,.42 if i<2 else .5,.75 if i<2 else 1,i>=4)
# empty shop: single slow notes
for q,n in ((15.5,62),(16.1,63),(16.75,57)): add(M,pluck(m(n),1.6,.4,.998),q,.55)
# got worse: drone
x=T(1.95); dr=(np.sin(2*np.pi*36.7*x)+.6*np.sin(2*np.pi*38.9*x)+.3*np.sin(2*np.pi*73.4*x))*np.minimum(1,x/.05)*np.minimum(1,(1.95-x)/.25); add(M,dr,17.35,.5)
for i in range(16): add(M,pluck(m(50+(i%2)),.3,.4),17.5+i*.1,.12+.02*i)
# spy + card: sparse walking bass
t=19.3; W=[38,41,44,45,44,41,38,37]
for i in range(14):
    add(M,pluck(m(W[i%8]),.7,.35,.994),t+i*B,.8); add(M,ka(),t+(i+.5)*B,.4,.3); add(M,shk(),t+i*B+.25*B,.14)
    if i%4==3: add(M,pluck(m(74),.4),t+(i+.5)*B,.3,.4); add(M,pluck(m(75),.4),t+(i+.75)*B,.3,.4)
# till + stars: energy up
t=26.85
for i,r in enumerate([R1,R3,[(k*.25,[62,66,69,74][k%4]+(k//8)*12*0) for k in range(16)]]): bar(t+i*L-.0,r,.5,1.05,True)
# 31: deflate
for q,n in ((33.35,62),(33.8,60),(34.3,57),(34.85,50)): add(M,pluck(m(n),1.4,.35,.997),q,.6)
# morning march
t=35.45
for i in range(5): add(M,dum(),t+i*.5,.7); add(M,bass(m(38 if i%2==0 else 45)),t+i*.5,.5); add(M,tek(),t+i*.5+.25,.35); add(M,tek(),t+i*.5+.375,.2); add(M,pluck(m([62,63,66,67,69][i])),t+i*.5,.55); add(M,pluck(m([62,63,66,67,69][i]-12)),t+i*.5+.25,.4)
# standoff: lone whistle + low tremolo
def whistle(ns):
    f=np.concatenate([np.full(int(d*SR),m(n)) for n,d in ns]); f=filt(f-f[0],None,14)+f[0]; tt=np.arange(len(f))/SR; f=f*(1+.007*np.sin(2*np.pi*5.6*tt)); y=np.sin(2*np.pi*np.cumsum(f)/SR)+.04*filt(rng.standard_normal(len(f)),1500,5000); return y*np.minimum(1,tt/.05)*np.minimum(1,(tt[-1]-tt)/.25)
add(M,whistle([(81,.16),(86,.16),(81,.16),(86,.16),(81,.95)]),38.1,.13,.1)
x=T(3.6); add(M,(np.sin(2*np.pi*73.4*x)+.5*np.sin(2*np.pi*110*x))*(.6+.4*np.sin(2*np.pi*7*x))*np.minimum(1,x/.3)*np.minimum(1,(3.6-x)/.1),38.05,.2)
# payoff
t=41.8
for i,n in enumerate((62,66,69,74,78)): add(M,pluck(m(n),1.3,.6,.998),t+i*.06,.5)
t=42.65
for i in range(2):
    for q,n in ((0,62),(.5,66),(1,69),(1.5,74),(2,73),(2.5,69),(3,71),(3.5,69)): 
        if t+i*L+q*B<46.9: add(M,pluck(m(n)),t+i*L+q*B,.5,-.2); add(M,pluck(m(n-12)),t+i*L+q*B,.3,.2)
    for q in (0,1,2,3):
        if t+i*L+q*B<46.9: add(M,dum(),t+i*L+q*B,.55); add(M,tek(),t+i*L+(q+.5)*B,.35); add(M,bass(m([38,38,43,45][q])),t+i*L+q*B,.5)
for n in (38,50,62,66,69,74): add(M,pluck(m(n),1.0,.6,.999),46.94,.45)
# ---------------- effects
def ding(f=1760,d=.7): t=T(d); return (np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*2.76*t)*np.exp(-t*9)+.25*np.sin(2*np.pi*f*5.4*t)*np.exp(-t*18))*np.exp(-t*6)
def popp(f=420): t=T(.1); return np.sin(2*np.pi*np.cumsum(f*(1+2.2*t/.1))/SR)*np.exp(-t*30)*np.minimum(1,t/.003)
def thud(): t=T(.5); return np.sin(2*np.pi*np.cumsum(45+90*np.exp(-t*30))/SR)*np.exp(-t*9)+filt(rng.standard_normal(len(t)),None,700)*np.exp(-t*28)*.8
def whoo(d=.4,lo=300,hi=3500): t=T(d); return filt(rng.standard_normal(len(t)),lo,hi)*np.sin(np.pi*t/d)**2
def step(): t=T(.14); return filt(rng.standard_normal(len(t)),120,1500)*np.exp(-t*38)+np.sin(2*np.pi*95*t)*np.exp(-t*30)*.6
def slide(a,b,d): t=T(d); return np.sin(2*np.pi*np.cumsum(a*(b/a)**(t/d)*(1+.01*np.sin(2*np.pi*9*t)))/SR)*np.sin(np.pi*t/d)**.5
def buzz(d,f=118): t=T(d); return np.sign(np.sin(2*np.pi*f*t))*.4*np.minimum(1,(d-t)/.02)
add(X,whoo(.35),0,.35); add(X,filt(buzz(.12),400,4000),.25,.25,.4); add(X,filt(buzz(.1),400,4000),.42,.25,.4)
add(X,popp(),1.3,.3); add(X,slide(520,300,.45),1.65,.10)
add(X,whoo(.3),3.6,.3)
for i in range(8): add(X,filt(rng.standard_normal(int(.09*SR)),2500,9000)*np.exp(-T(.09)*30)[:int(.09*SR)],3.9+i*.449,.13,.4)
add(X,ding(2100),6.05,.16); add(X,step(),7.7,.3); add(X,step(),8.35,.3); add(X,ding(2600,.4),8.55,.08)
add(X,whoo(.35,200,2500),9.95,.45); add(X,thud(),10.28,.7); add(X,ding(880,.6),10.3,.12)
add(X,thud(),12.12,.4); add(X,filt(whoo(1.4,250,900),200,900),12.2,.30); add(X,whoo(.2),13.55,.4); add(X,thud(),13.66,.55)
for i in range(8): add(X,popp(380+45*i),13.74+i*.17,.34,(-1)**i*.5)
t_=T(1.75); fl=np.sign(np.sin(2*np.pi*np.cumsum(190+25*np.sin(2*np.pi*1.3*t_)+12*np.sin(2*np.pi*3.1*t_))/SR)); fl=filt(fl,300,3000)*(.6+.4*np.sin(2*np.pi*.67*t_)); add(X,fl,15.5,.045,.2)
for q,g in ((17.5,.9),(17.78,.7)): t2=T(1.4); add(X,filt(rng.standard_normal(len(t2)),None,380)*np.exp(-t2*3.2)*(1+.5*np.sin(2*np.pi*6*t2)),q,g*1.4); add(X,filt(rng.standard_normal(len(t2)),1500)*np.exp(-t2*22),q,g*.22)
for i in range(3): add(X,step(),19.2+i*.2,.4,-.4+.2*i)
add(X,slide(900,380,.28),20.72,.13,.1); add(X,popp(260),21.0,.3)
add(X,whoo(.4),23.8,.45); 
for i in range(6): add(X,ding(1568*2**([0,4,7,12,16,19][i]/12),.6),24.0+i*.055,.10,-.5+i*.2)
add(X,ding(3136,.5),24.97,.16,-.2)
for i,q in enumerate((25.78,26.18,26.62)): add(X,step(),q,.5); add(X,ding(1318*2**(i*4/12),.5),q+.02,.24,-.4+.4*i); add(X,ding(1976*2**(i*4/12),.5),q+.10,.18,-.4+.4*i)
for i in range(5): add(X,ding(1046*2**([0,2,4,7,12][i]/12),.5),28.32+.14*i,.15,-.5+.25*i)
for i in range(120): q=29.85+1.9*(i/120)**.9+rng.random()*.05; add(X,ding(1400+rng.random()*2600,.18),q,.022+.03*rng.random(),rng.uniform(-.8,.8))
add(X,filt(whoo(2.2,900,6000),900),29.6,.12); add(X,thud(),30.74,.8); add(X,whoo(.6,200,2500),32.1,.45); add(X,thud(),33.1,.5); add(X,ding(1200,.5),34.2,.16,.5); add(X,step(),34.21,.2,.5)
for i in range(7): add(X,step(),35.45+i*np.pi/8.2,.55)
add(X,whoo(.3),38.0,.35)
for i in range(4): t3=T(.25); hb=np.sin(2*np.pi*52*t3)*np.exp(-t3*16); add(X,hb,38.2+i*.62,.8); add(X,hb,38.36+i*.62,.5)
add(X,slide(260,130,.16),39.2,.22,.4); add(X,popp(170),39.36,.3,.4)
add(X,whoo(.35),41.7,.4); add(X,ding(2093,.9),41.85,.2); add(X,ding(2637,.9),41.92,.16)
add(X,whoo(.3),42.55,.4); add(X,popp(420),42.95,.25); add(X,popp(520),44.05,.3); add(X,ding(1568,.7),44.1,.18); add(X,popp(600),45.03,.22)
def rev(b):
    n=int(.5*SR); ir=rng.standard_normal((2,n))*np.exp(-np.arange(n)/SR*9); from scipy.signal import fftconvolve
    return b+.0045*np.stack([fftconvolve(b[c],ir[c])[:N] for c in (0,1)])*1.6
def save(b,fn,pk):
    b=np.tanh(b/np.max(np.abs(b))*1.3); b=b/np.max(np.abs(b))*pk; w=wave.open(fn,'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((b.T*32767).astype('<i2').tobytes()); w.close()
save(rev(M),'music.wav',.7); save(rev(X),'fx.wav',.8)
