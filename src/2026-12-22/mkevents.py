# Sound cues tied to the voice timings. The burglar alarm bell box is the 22 Dec signature cue.
import json
T=json.load(open("src/2026-12-22/timings.json")); SS=T["SS"]; PT=T["PT"]; PS=lambda i:PT[i][0]; PN=lambda i:PT[i][1]; S=lambda i,j=0:SS[i][j]; E=[]
DUR=round(T["VEND"]+1.5,1); END=S(13)-.15; L=lambda i:S(i)-.06
def PE(i,j=0):
    if j+1<len(SS[i]): return SS[i][j+1]-.3
    return SS[i+1][0]-.35 if i+1<len(SS) else T["VEND"]
fr=lambda i,j,f:S(i,j)+(PE(i,j)-S(i,j))*f
def e(k,t,g=1,**o): E.append({"k":k,"t":round(max(0,t),3),"g":g,**o})
def shut(x): e("ratchet",x-.26,.9); e("whoosh",x-.05,.6); e("kick",x-.02,.5); e("ratchet",x+.08,.6)
hO=S(0,1)-.06
for x in [hO,L(1),L(3),L(5),L(8),L(9),L(10),L(12)]: shut(x)
e("alarm",0,.55,len=.75); e("drill",.05,.6,len=.4); e("tick",.5,1.2,f=420); e("tick",.62,1.2,f=420)
a=hO; k=a+.2+.7*(L(1)-.3-a-.2); e("drill",a+.25,1,len=max(.4,k-a-.35)); e("chime",k,.8); e("pop",k+.05,.6,f=880)
a=L(1); e("wind",a,.8,len=L(2)-a); e("jingle",a+.2,.35); e("pop",a+.4,.5,f=500)
a=L(2); b=S(2,1)-.05; e("whoosh",a+.05,.7); e("pop",a+.25,.5,f=640); e("click",a+.7,.8); e("click",a+1.0,.8)
e("kick",b+.05,.8); [e("tick",b+.1+j*.16,1.6,f=380) for j in range(3)]; e("kick",b+.28,1.1); e("lock",b+.3,.5)
a=L(3); b=PS(8)-.12; e("pop",a+.3,.6,f=560); e("pop",PS(7)+.1,.6,f=420); e("whoosh",b-.05,.6)
for i in range(5): e("ring",b+.1+i*.18,.35)
a=L(4); e("kick",a,1.1); e("wind",a,.8,len=L(5)-a); e("whoosh",a+.3,.6,len=.8)
a=L(5); b=S(5,1)-.05; e("pop",a+.6,.6,f=700); e("tick",a+.62,1,f=380); e("pop",b+.1,.6,f=520); e("boing",b+.5,.5)
a=L(6); b=S(6,1)-.05; e("whoosh",a+.1,.6,len=.7); e("click",b-.3,.6); e("drill",b+.1,.9,len=.7); e("whoosh",b+.35,.6); e("pop",b+.9,.6,f=420)
a=L(7); b=S(7,1)-.05; e("pop",a+.1,.5,f=760); e("kick",fr(7,1,.55),.9); e("click",fr(7,1,.55),1)
a=L(8); b=S(8,1)-.05; e("type",a+.2,.7,len=max(.3,b-a-.3),n=14)
lk=PS(17)+.32; q2=PS(18); q3=PS(19)+.3; tp=PN(19)-.05
e("lock",lk,1.2); e("chime",lk+.05,.6); e("whoosh",q2-.05,.5); e("pop",q2+.1,.6,f=620); e("pop",q3,.7,f=520); e("pop",q3+.15,.6,f=780); e("click",tp,1.2); e("chime",tp+.1,.9)
a=L(9)
for i in range(4): e("chime",a+.25+i*.42,.55); e("pop",a+.3+i*.42,.5,f=480+i*80)
a=L(10); b=S(10,1)-.05; go=PN(22)-.5; e("tick",a+.15,1.4,f=1200); e("tick",a+.65,1.2,f=1200); e("wind",a,.6,len=go-a)
e("alarm",go,1.0,len=L(11)-go)
a=L(11); b=S(11,1)-.05; q=b+.2; e("ring",a+.15,.6); e("ring",a+.75,.6); e("buzz",a+.15,.8)
e("alarm",b,.8,len=q-b); e("click",q,1.4); e("kick",q,.6); e("chime",q+.25,.5)
a=L(12); b=S(12,1)-.05; e("whoosh",a+.1,.6); e("pop",a+.3,.6,f=640); e("click",b+.3,1.2); e("lock",b+.42,.6)
e("whoosh",END,.9); e("lock",END+.55,.6); e("pop",END+.7,.8,f=900)
E.sort(key=lambda x:x["t"])
json.dump({"music":True,"cuts":[[L(4),L(5)]],"mutes":[[PN(22)-.6,L(12)]],"end":END,"events":E},open("src/2026-12-22/events.json","w")); print(DUR)
