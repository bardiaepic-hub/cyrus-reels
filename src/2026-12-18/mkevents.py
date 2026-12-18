# Sound cues tied to the voice timings.
import json
T=json.load(open("src/2026-12-18/timings.json")); SS=T["SS"]; S=lambda i,j=0:SS[i][j]; E=[]
DUR=round(T["VEND"]+1.5,1); END=S(13)-.15; L=lambda i:S(i)-.06
def e(k,t,g=1,**o): E.append({"k":k,"t":round(max(0,t),3),"g":g,**o})
lid=lambda t:(e("whoosh",t-.1,.8),e("shing",t-.02,.9),e("crunch",t+.02,.45,n=0))
e("kick",0,.7); e("shing",.02,.8); e("whoosh",.35,.6); e("crunch",.62,1,n=3)
lid(S(0,1)-.06); e("flap",S(0,1)+.1,1,n=12); [e("pop",S(0,1)+.15+j*.24,.5,f=560+j*70) for j in range(6)]
for j in range(9):
    if L(1)+.12+j*.27<S(1,1)-.15: e("tick",L(1)+.12+j*.27,.9,f=1250); e("type",L(1)+.14+j*.27,.6,len=.16,n=5)
P2=S(1,1)-.05; e("pop",P2,.7,f=420); e("shing",P2+.45,.9); e("crunch",P2+1.0,1,n=3)
a=L(2); lid(a); n=int((L(3)-a-.12)/.36)+1
for j in range(n):
    if a+.12+j*.36<L(3)-.1: e("shing",a+.2+j*.36,.5); e("crunch",a+.4+j*.36,.7,n=0)
e("door",L(3)+.05,1); e("kick",L(3)+.2,.7); b=S(3,1)-.05
for j,q in enumerate((.2,.44,.68)): e("shing",b+q-.06,.8); e("whoosh",b+q+.1,.7)
e("pop",b+.97,.9,f=330)
e("kick",L(4),1); e("crunch",L(4)+.02,.9,n=0); e("crunch",L(5)-.1,1,n=0)
lid(L(5)); e("buzz",L(5)+.3,.9); e("pop",L(5)+.95,.8,f=380); e("pop",S(5,1)-.02,.5,f=460)
d=S(5,2)-.05; e("whoosh",d,.9); e("kick",d+.25,.7); e("chime",d+.3,.5)
lid(L(6)); b=S(6,1)-.05; e("crunch",b+.25,1,n=2); e("kick",b+.32,.8); e("crunch",b+.95,.7,n=1)
e("pop",L(7),.6,f=300)
lid(L(8)); b=S(8,1)-.2; e("type",L(8)+.25,.8,len=max(.4,b-L(8)-.4),n=12); e("whoosh",b+.1,.8)
for j in range(3): e("pop",b+.25+j*.16,.5,f=620+j*90)
d=S(8,2)-.05; e("click",d-.32,1); e("chime",d-.26,.7); e("flap",d+.05,.9,n=10)
for j in range(6): e("chime" if j==5 else "pop",d-.05+j*.13+.85,.5,f=700+j*80)
lid(L(9)); e("whoosh",L(9)+.4,.6); e("kick",L(9)+.5,.6); e("chime",L(9)+.52,.9); e("pop",L(9)+.74,.7,f=820)
lid(L(10)) if False else e("whoosh",L(10),.5)
e("door",S(9,1)-.05,.8)
lid(L(10)); e("pop",L(10)+.5,.9,f=340); e("squeak",L(10)+.75,.8); e("squeak",S(10,1)-.05,.6)
e("door",L(11)+.05,.6); r=S(11,1)-.06; e("whoosh",r+.05,.9); e("kick",r+.22,.9); e("beep",r+.95,1.3,fs=[988,1319])
lid(L(12)); e("crunch",S(12,1)+.15,.7,n=2)
e("whoosh",END,.9); e("crunch",END+.62,.6,n=1); e("pop",END+.7,.8,f=900)
E.sort(key=lambda x:x["t"])
json.dump({"music":True,"cuts":[[L(4),L(5)],[S(10,1)-.05,L(11)]],"end":END,"events":E},open("src/2026-12-18/events.json","w")); print(DUR)
