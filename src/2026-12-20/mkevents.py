# Sound cues tied to the voice timings.
import json
T=json.load(open("src/2026-12-20/timings.json")); SS=T["SS"]; S=lambda i,j=0:SS[i][j]; E=[]
DUR=round(T["VEND"]+1.5,1); END=S(15)-.15; L=lambda i:S(i)-.06
def e(k,t,g=1,**o): E.append({"k":k,"t":round(max(0,t),3),"g":g,**o})
wipe=lambda t:(e("brush",t-.2,1.1,n=1),e("whoosh",t-.02,.8),e("kick",t,.4))
pan=lambda t,g=1,**o:e("steel",t,g,**o)
e("wind",0,1,len=1.3); pan(.02,.9,fs=[784.0,1046.5,1318.5],gap=.11); e("boing",.5,1); e("pop",.52,.5,f=520)
a=S(0,1)-.06; wipe(a); e("brush",a+.12,1,n=int((L(1)-a-.3)/.28),gap=.285)
a=L(1); wipe(a); e("jingle",a+.35,.9); e("wind",a+.2,.7,len=1.4); b=S(1,1)-.05; e("pop",b+.25,.8,f=300); e("squeak",b+.75,.6)
a=L(2); b=S(2,1)-.05; e("whoosh",a+.1,.8); sd=a+(b-a)*.62; e("type",a+.3,.6,len=sd-a-.5,n=14); e("click",sd,1.2); e("whoosh",sd+.25,1)
e("chime",b+.1,.9); e("buzz",b+.12,.7); e("boing",b+.2,.5)
a=L(3); pan(a,1.2); e("wave",a+.1,1,len=2.0); e("pop",a+.14,.7,f=640); e("pop",S(3,1)+.1,.4,f=420)
a=L(4); e("whoosh",a,.5); e("click",a+.1,1); b=S(4,1)-.05; [e("rip",b+.1+j*.15,.45) for j in range(6)]; [e("tick",b+.1+j*.15,1,f=900+j*120) for j in range(6)]; pan(b+1.1,.6,fs=[1046.5,784.0])
a=L(5); wipe(a); D=L(6)-a; [ (e("whoosh",a+.06+i*D*.16,.5), e("pop",a+.08+i*D*.36,.8,f=520+i*90)) for i in range(3)]; pan(a+D*.22,.5,fs=[1046.5,1318.5])
a=L(6); D=L(7)-a; e("whoosh",a+.1,.9); e("kick",a+.38,.8); e("shing",a+.4,.8); [e("coin",a+.5+i*D*.12,1) for i in range(5)]
a=L(7); wipe(a); e("wind",a+.1,1.4,len=L(8)-a); e("whoosh",L(8)-.4,1)
a=L(8); e("splat",a+.05,.5); e("pop",a+.38,.6,f=360); b=S(8,1)-.05; e("whoosh",b+.1,.8); pan(b+.2,.8); e("whoosh",L(9)-.1,.9)
a=L(9); e("wave",a,1,len=1.8); e("chime",a+.65,.7); b=S(9,1)-.05; e("crunch",b+.05,.0); e("whoosh",b+.05,.5); e("kick",b+.6,1); e("coin",b+.62,1.1); e("coin",b+.74,.9)
a=L(10); wipe(a); b=S(10,1)-.05; sw=a+(b-a)*.62; pan(a+.15,.5,fs=[784.0,1046.5,1318.5]); e("click",sw,1.5); e("kick",sw+.05,.8); pan(sw+.1,.6,fs=[523.3,392.0,261.6],gap=.16)
q=b+(L(11)-b)*.5; e("whoosh",b+.05,.6); e("click",q-.5,1); e("click",q,1.2); e("chime",q+.12,.9)
a=L(11); wipe(a); [e("pop",a+.18+i*.19,.6,f=520+i*70) for i in range(7)]; e("buzz",a+.15,.9); e("buzz",a+.75,.9); e("squeak",a+1.0,.6)
a=L(12); e("crowd",a+.1,.5,len=1.0); [e("pop",a+.1+i*.16,.5,f=420+i*60) for i in range(3)]; b=S(12,1)-.05; e("kick",b-.1,.5); d=S(12,2)-.05; pan(d,1,fs=[1046.5,784.0,659.3]); e("wave",d,1,len=1.7); e("buzz",d+.3,.6); e("buzz",d+.95,.6)
a=L(13); e("pop",a+.15,.6,f=480); b=S(13,1)-.05; e("whoosh",b-.35,1.1); wipe(b); e("wind",b+.05,1.5,len=S(13,2)-b-.1); e("rip",b+.1,.3); d=S(13,2)-.05; e("kick",d-.12,.5); e("jingle",d+.75,.8)
a=L(14); wipe(a); e("whoosh",a+.35,.6); e("splat",a+.7,.4); e("pop",a+.82,.7,f=560); b=S(14,1)-.05; e("pop",b+.05,.5,f=700)
e("whoosh",END,.9); pan(END+.5,.9,fs=[784.0,1046.5,1318.5,1568.0]); e("pop",END+.7,.8,f=900)
E=[x for x in E if x["g"]>0]; E.sort(key=lambda x:x["t"])
json.dump({"music":True,"cuts":[[L(7),L(8)]],"mutes":[[S(12,1)-.35,S(12,2)-.02],[S(13,2)-.5,S(13,2)+.65]],"end":END,"events":E},open("src/2026-12-20/events.json","w")); print(DUR)
