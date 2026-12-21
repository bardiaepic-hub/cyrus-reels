# Sound cues tied to the voice timings.
import json
T=json.load(open("src/2026-12-21/timings.json")); SS=T["SS"]; S=lambda i,j=0:SS[i][j]; E=[]
DUR=round(T["VEND"]+1.5,1); END=S(14)-.15; L=lambda i:S(i)-.06
def e(k,t,g=1,**o): E.append({"k":k,"t":round(max(0,t),3),"g":g,**o})
wipe=lambda t:(e("pipe",t-.26,1.3,len=.55),e("whoosh",t-.02,.7),e("kick",t,.35))
def bell(t,g=1,fs=(1046.5,1318.5,1568.0)): [e("tick",t+j*.09,2.2*g,f=f) for j,f in enumerate(fs)]
e("knock",.0,1.2,n=4,gap=.16); e("knock",.72,1,n=2,gap=.13); e("pop",.1,.6,f=520); e("squeak",.35,.3)
a=S(0,1)-.06; wipe(a); e("pipe",a+.35,1,len=.6); e("pipe",a+.95,1,len=.5); bell(L(1)-.42,.8)
a=L(1); wipe(a); b=S(1,1)-.05; e("jingle",a+.12,.8); e("crunch",a+.45,.9); [e("pop",b-.28+j*.05,.5,f=360+j*50) for j in range(7)]; e("splat",b+.25,.4)
a=L(2); b=S(2,1)-.05; e("whoosh",a+.08,.8); e("tick",b,1.4,f=1100); e("click",b+.85,1.4); e("whoosh",L(3)-.15,1.1); e("kick",L(3),.6)
a=L(3); b=S(3,1)-.05; e("wind",a,.9,len=b-a); e("knock",a+.25,.8,n=2,gap=.2); e("creak",b-.55,1.5,len=.65); [e("tick",b+.05+j*.03,.5,f=1800+j*60) for j in range(8)]; e("click",b+.42,1.6); e("kick",b+.42,.7); e("crowd",b+.45,.9,len=1.1)
a=L(4); [e("pop",a+.12+d,.7,f=480+i*70) for i,d in enumerate((0,.35,.7,1.05,1.4))]; b=S(4,1)-.05; e("whoosh",b,.6); e("creak",b+.2,.7,len=.7); e("boing",b+1.2,.6)
a=L(5); e("kick",a,1.1); e("wheel",a+.1,1.3,n=int((L(6)-a)/.3),gap=.3); e("wind",a,.8,len=L(6)-a)
a=L(6); b=S(6,1)-.05; e("whoosh",a,.7); bell(a+.15,1); [e("coin",a+.3+i*.17,1) for i in range(5)]; e("wheel",a,.8,n=3); e("whoosh",b+.05,.8); e("kick",b+.3,.7); bell(b+.32,.8,(784.0,1046.5))
a=L(7); b=S(7,1)-.05; e("whoosh",a,.4); e("wheel",b,1.2,n=int((L(8)-b)/.26),gap=.26); [e("tick",b+.1+i*.14,.9,f=300+(i%2)*60) for i in range(10)]; e("kick",b+.55,1); e("splat",b+.56,.4)
a=L(8); wipe(a); b=S(8,1)-.05; e("type",a+.3,.7,len=b-a-.5,n=18); [e("pop",a+.2+i*(b-a-.5)/7,.7,f=520+i*60) for i in range(7)]; e("chime",b-.15,.7)
e("whoosh",b+.05,.7); e("click",b+1.0,1.2); e("click",b+1.7,1.4); e("chime",b+1.8,1)
a=L(9); wipe(a); [bell(a+.25+i*.38,.8,(1318.5,1568.0)) for i in range(5)]; [e("pop",a+.25+i*.3,.6,f=420+i*60) for i in range(5)]
a=L(10); b=S(10,1)-.05; e("whoosh",a,.5); e("buzz",a+.55,1.4); e("knock",a+.62,1,n=3,gap=.12); e("creak",b-.12,1,len=.5); e("click",b+.05,.8); e("knock",b+.5,.4,n=2,gap=.22)
a=L(11); b=S(11,1)-.05; e("whoosh",a,.5); e("wheel",a+.05,.9,n=2); e("splat",a+.3,.4); e("whoosh",b,.5)
a=L(12); b=S(12,1)-.05; d=S(12,2)-.05; e("pop",a+.05,.7,f=640); bell(a+.36,.9,(1568.0,2093.0)); e("creak",b+.05,1.5,len=max(.4,d-b-.4)); e("kick",d-.28,1.5); e("knock",d-.28,1.3,n=1); e("knock",d-.12,.5,n=1)
e("wind",d,.9,len=L(13)-d); e("boing",d+.15,.9); e("jingle",d+.45,.4)
a=L(13); b=S(13,1)-.05; wipe(a); e("whoosh",b+.02,.8); e("tick",b+.4,1.4,f=1100); e("click",b+.75,1.3); e("knock",b+.95,.7,n=3)
e("whoosh",END,.9); bell(END+.5,1.1,(1046.5,1318.5,1568.0,2093.0)); e("pop",END+.7,.8,f=900)
E.sort(key=lambda x:x["t"])
json.dump({"music":True,"cuts":[[L(5),L(6)]],"mutes":[[S(3,1)-.3,S(3,1)+.36],[S(12,2)-.35,S(12,2)+.75]],"end":END,"events":E},open("src/2026-12-21/events.json","w")); print(DUR)
