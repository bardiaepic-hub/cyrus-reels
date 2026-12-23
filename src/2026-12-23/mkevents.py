# Sound cues tied to the voice timings. The scanner beep (and the 404 buzz) is the 23 Dec signature cue.
import json
D="src/2026-12-23/"
T=json.load(open(D+"timings.json")); SS=T["SS"]; PT=T["PT"]; PS=lambda i:PT[i][0]; PN=lambda i:PT[i][1]; S=lambda i,j=0:SS[i][j]; E=[]
DUR=round(T["VEND"]+1.5,1); END=S(13)-.15; L=lambda i:S(i)-.06
def PE(i,j=0):
    if j+1<len(SS[i]): return SS[i][j+1]-.3
    return SS[i+1][0]-.35 if i+1<len(SS) else T["VEND"]
fr=lambda i,j,f:S(i,j)+(PE(i,j)-S(i,j))*f
def e(k,t,g=1,**o): E.append({"k":k,"t":round(max(0,t),3),"g":g,**o})
def wipe(x): e("tumble",x-.28,.8,n=12,len=.3); e("whoosh",x-.05,.6); e("kick",x-.02,.45); e("tumble",x+.03,.6,n=10,len=.35)
hO=S(0,1)-.06
for x in [hO,L(3),L(5),L(7),L(9),L(10),L(12)]: wipe(x)
e("scan",0,1.0); e("err",.12,.9); e("tumble",0,.9,n=24,len=1.2)
a=hO; e("pop",a+.3,.6,f=700); e("chime",a+.5,.5)
a=L(1); q=S(1,1); e("whoosh",a+.12,.5,len=.4); e("tick",a+.3,1,f=1200); e("tick",a+.8,1,f=1200); e("pop",q+.12,.6,f=420)
a=L(2); e("tumble",a+.05,1,n=30,len=S(2,1)-a-.3); e("chime",S(2,1)-.25,.5)
e("pop",S(2,1),.6,f=640); e("whoosh",S(2,2)-.05,.6)
for i in range(7): e("flap" if False else "pop",S(2,2)+i*.06+.2,.35,f=500+i*60)
e("pop",S(2,3)+.1,.6,f=820)
a=L(3); b=S(3,1)-.05; e("whoosh",a+.05,.6); e("click",a+.6,.7); e("scan",b-.08,1.1); e("err",b+.1,1.0); e("kick",b+.15,.7); e("pop",b+.5,.6,f=360)
a=L(4); b=S(4,1)-.05; e("pop",a+.4,.6,f=880); e("chime",a+.45,.4); e("whoosh",b+.1,.5,len=.8); e("err",b+.85,.8)
a=L(5); e("scan",a+.25,.7); e("scan",a+.4,.7,f=1900); e("scan",a+.55,.7,f=2300); e("err",S(5,1)+.02,.8)
q2=S(5,2)-.05; e("whoosh",q2-.05,.5)
for i in range(5): e("chime",q2+.25+i*.2,.35)
a=L(6); e("kick",a,1.1); e("wind",a,.7,len=L(7)-a); e("door",a+.2,.6)
a=L(7); b=S(7,1)-.05; q=b+.35; e("whoosh",a+.1,.5,len=.6); e("slap",q+.33,1.2); e("pop",q+.45,.6,f=360)
a=L(8); q=a+.4; e("pop",a+.1,.6,f=700); e("scan",q+.45,.8); e("chime",q+.55,.4); e("kick",a+.5,.8); e("click",a+.5,.9)
a=L(9); b=S(9,1)-.05; e("type",a+.2,.7,len=max(.3,b-a-.3),n=14); e("tumble",a+.25,.8,n=26,len=b-a-.5)
q1=PS(21)-.05; tp=PN(21)-.1
for i in range(6): e("pop",b+i*.07+.15,.4,f=600+i*50)
e("scan",q1+.55,1.0); e("chime",q1+.6,.5); e("click",tp,1.2); e("chime",tp+.25,.9)
a=L(10)
for i in range(4): e("chime",a+.2+i*.42,.5); e("pop",a+.25+i*.42,.5,f=480+i*80)
a=L(11); q1=S(11,1)-.05; q2=S(11,2)-.05; e("whoosh",a+.1,.5,len=.6); e("whoosh",q1+.02,.5); e("slap",q1+.45,1.2); e("pop",q1+.55,.6,f=360); e("pop",q2+.08,.6,f=700)
a=L(12); b=S(12,1)-.05; e("whoosh",a+.1,.6); e("pop",a+.3,.6,f=640); e("click",b+.3,1.0); e("scan",b+.4,1.0); e("chime",b+.47,.6)
e("whoosh",END,.9); e("scan",END+.55,.7); e("pop",END+.7,.8,f=900)
E.sort(key=lambda x:x["t"])
json.dump({"music":True,"cuts":[[L(6),L(7)]],"end":END,"events":E},open(D+"events.json","w")); print(DUR)
