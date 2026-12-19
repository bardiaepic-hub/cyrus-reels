# Sound cues tied to the voice timings.
import json
T=json.load(open("src/2026-12-19/timings.json")); SS=T["SS"]; S=lambda i,j=0:SS[i][j]; E=[]
DUR=round(T["VEND"]+1.5,1); END=S(15)-.15; L=lambda i:S(i)-.06; B=.5
def e(k,t,g=1,**o): E.append({"k":k,"t":round(max(0,t),3),"g":g,**o})
paper=lambda t:(e("whoosh",t-.12,.8),e("rip",t-.01,1.1))
e("tick",0,1,f=2100); e("squeak",.05,.6); e("whoosh",.55,.9); e("mic",.84,1); e("kick",.92,1); e("splat",.92,.5); e("crowd",.95,.5,len=.7)
a=S(0,1)-.06; paper(a); d=L(1)-a; e("whoosh",a+.3,.6); e("whoosh",a+.3+d*.2,.6); e("rip",a+.36+d*.42,.6); e("chime",a+.5+d*.56,.7)
a=L(1); [e("whoosh",a+.1+i*.13,.5) or e("click",a+.05+i*.13,.8) for i in range(4)]; e("chime",a+.62,.4)
b=S(1,1)-.05; e("pop",b+.25,.7,f=300); e("squeak",b+.8,.5)
a=L(2); paper(a); [e("ring",a+.1+j*.42,1) for j in range(1)]; e("click",a+.5,1); b=S(2,1)-.05; e("door",b,.7); e("crowd",b,.5,len=1.6); e("mic",S(2,2)+.1,.6)
b=S(3,1)-.05; e("whoosh",b+.1,.9); e("squeak",b+.4,.5); e("splat",b+.8,.6); e("kick",b+.8,.5)
e("whoosh",L(4)+.1,.7); e("tick",L(4)+.35,1.1); e2=S(4,1)-.05; e("kick",e2,1); e("crowd",e2+.1,.4,len=.8); e("pop",e2+1.05,.7,f=320)
paper(L(5)); [e("crunch",L(5)+.4+j*.36,.25,n=0) for j in range(6) if L(5)+.4+j*.36<L(6)-.2]; e("door",L(5)+1.3,.7)
e("kick",L(6),1); e("whoosh",L(6)+.3,.8); e("mic",L(6)+.45,1.1)
paper(L(7)); e("pop",L(7)+.75,.7,f=500); b=S(7,1)-.05; e("whoosh",b+.15,.9); e("mic",b+.45,1); e("crowd",b+.5,.7,len=.8)
e("whoosh",L(8)+.1,.5); b=S(8,1)-.05; e("kick",b,.8); e("pop",b+1.0,.8,f=300); d=S(8,2)-.05; e("click",d,1); e("beep",d+.1,.9,fs=[1568,1568])
a=L(9); e("whoosh",a+.4,.8); e("shing",a+.55,.8)
f,t0,b0=S(9,1),S(9,2),S(9,3); e("whoosh",f+.05,.7); e("whoosh",f+.3,.7); e("rip",t0,.9); e("whoosh",b0+.2,.8); e("chime",b0+.42,.7)
e("pop",S(10)+.2,.5,f=420); w=S(10,1); e("kick",w,1); e("crowd",w+.15,1,len=max(1,L(11)-w-.1)); e("chime",w+.1,.5)
a=L(11); b=S(11,1)-.05; hit=a+min(1.45,(b-a)*.72); paper(a); e("ratchet",a+.45,.6); e("kick",hit,1); e("buzz",hit+.02,.7); e("chime",hit+.1,1)
e("whoosh",b+.1,.9); e("pop",b+.5,.8,f=520); q=L(12)-.75; e("click",q,1.2); e("chime",q+.1,.8)
paper(L(12)); e("jingle",L(12)+.25,.8); [e("pop",L(12)+.4+j*.2,.4,f=560+j*80) for j in range(4)]
e("door",L(13)+.05,1); b=S(13,1)-.05; e("whoosh",b+.1,.5); e("pop",b+.06,.7,f=640); e("type",b+.64,.5,len=max(.3,L(14)-.62-b-.64),n=9); e("pop",L(14)-.6,.7,f=820)
a=L(14); paper(a); e("type",a+.3,.6,len=.5,n=8); e("chime",a+.9,.8); e("whoosh",S(14,1)-.05,.6); e("kick",S(14,1),.5)
e("whoosh",END,.9); e("mic",END+.55,.5); e("pop",END+.7,.8,f=900)
E.sort(key=lambda x:x["t"]); R0=S(9,0)
json.dump({"music":True,"cuts":[[L(6),L(7)],[L(8),L(9)]],"mutes":[[R0-.06,L(11)]],"beats":[{"t0":R0,"t1":L(11)-.05,"beat":B}],"end":END,"events":E},open("src/2026-12-19/events.json","w")); print(DUR)
