# clay-namethief: captions + end card + light grade over clay.mp4, muxed with mix.wav. usage: finish.py out.mp4 [--frames t,t dir]
import json,sys,subprocess,numpy as np,os,asyncio
from PIL import Image,ImageDraw,ImageFont,ImageFilter
W,H,FPS,DUR=1080,1920,24,43.75
FT='font.ttf'; WH='#FFFFFF'; T='#45D9D1'; R='#FF7A6E'; G='#FFC93C'
TL=json.load(open('timing.json'))['lines']; t0={o[0]:o[1] for o in TL}; t1={o[0]:o[2] for o in TL}
def L(k): return t0[k]
import math
CUT=[math.floor((L(k)-.12)*12)/12 for k in ("This is Leon.","His mum fancies a trim.","Top result?","Mum taps the first thing she sees.","And then it got worse.","Leon gets a selfie.","Lovely new shop, son.","Ray pays to pop up","That night, Leon sorts it.","Next morning, Mum searches again.","She's straight in.","And this time,","Searched your own name lately?")]; NS=CUT[-1]
def q(k,l,s): return (L(k),l,s)
C=[(0,[[("His own ",WH),("mum",G)],[("got a haircut.",WH)]],112),q("At his rival's.",[[("At his ",WH),("rival's.",R)]],116),
q("This is Leon.",[[("This is ",WH),("Leon.",G)]],118),q("He's a barber.",[[("He's a ",WH),("barber.",G)]],116),
q("His mum fancies a trim.",[[("His mum fancies",WH)],[("a trim.",G)]],104),q("So she googles Leon's Barbers.",[[("So she googles",WH)],[("Leon's Barbers.",T)]],100),
q("Top result?",[[("Top result?",WH)]],124),q("An ad for Ray's, across the road.",[[("An ad for ",WH),("Ray's,",R)],[("across the road.",WH)]],100),
q("Mum taps the first thing she sees.",[[("Mum taps the",WH)],[("first thing",G),(" she sees.",WH)]],100),q("And then it got worse.",[[("And then",WH)],[("it got ",WH),("worse.",R)]],116),
q("Leon gets a selfie.",[[("Leon gets a ",WH),("selfie.",G)]],104),q("Mum, in Ray's chair.",[[("Mum, in",WH)],[("Ray's chair.",R)]],116),
q("Lovely new shop, son.",[[("\u201cLovely new",WH)],[("shop, son.",G)]],108),q("Where are you?",[[("Where are you?\u201d",R)]],108),
q("Ray pays to pop up",[[("Ray ",R),("pays",WH)],[("to pop up",WH)]],116),q("whenever anyone searches for Leon.",[[("whenever anyone",WH)],[("searches for ",WH),("Leon.",G)]],96),
q("That night, Leon sorts it.",[[("That night,",WH)],[("Leon ",WH),("sorts it.",T)]],108),q("His own ad, on his own name.",[[("His own ad,",T)],[("on his own name.",WH)]],108),
q("Next morning, Mum searches again.",[[("Next morning,",WH)],[("Mum searches again.",WH)]],96),q("There's Leon, right at the top.",[[("There's ",WH),("Leon,",G)],[("right at the ",WH),("top.",T)]],100),
q("She's straight in.",[[("She's straight in.",WH)]],104),q("Can you fix what Ray did?",[[("\u201cCan you fix",WH)],[("what ",WH),("Ray",R),(" did?\u201d",WH)]],104),
q("And this time,",[[("And this time,",WH)]],112),q("the selfie goes to Ray.",[[("the selfie",G)],[("goes to ",WH),("Ray.",R)]],112),(NS-.02,None,0)]
def text_im(lines,size):
    f=ImageFont.truetype(FT,size); lh=int(size*1.02); pad=60; hh=lh*len(lines)+2*pad+30
    im=Image.new('RGBA',(W,hh),(0,0,0,0)); m=Image.new('L',(W,hh),0); dm=ImageDraw.Draw(m); d=ImageDraw.Draw(im); y=pad
    for l in lines:
        w=sum(f.getlength(a) for a,_ in l); assert w<970,(l,w); x=(W-w)/2
        for a,c in l: dm.text((x,y),a,font=f,fill=255,stroke_width=max(6,size//13)); x+=f.getlength(a)
        y+=lh
    sh=Image.new('RGBA',im.size,(6,8,18,0)); sh.putalpha(m.filter(ImageFilter.GaussianBlur(16)).point(lambda v:min(255,int(v*1.0)))); im.alpha_composite(sh,(0,6)); ol=Image.new('RGBA',im.size,(12,13,24,255)); ol.putalpha(m); im.alpha_composite(ol)
    d=ImageDraw.Draw(im); y=pad
    for l in lines:
        w=sum(f.getlength(a) for a,_ in l); x=(W-w)/2
        for a,c in l: d.text((x,y),a,font=f,fill=c); x+=f.getlength(a)
        y+=lh
    return im
def make_end():
    from playwright.sync_api import sync_playwright
    css=f"@font-face{{font-family:X;src:url(file://{os.path.abspath(FT)})}}body{{margin:0;width:1080px;height:1920px;position:relative;font-family:X;color:#fff;text-align:center;letter-spacing:-.03em}}div,img{{position:absolute;left:0;width:1080px}}span{{color:{G}}}"
    foot=f'''<img src="file://{os.path.abspath('../../brand/logo-light.svg')}" style="left:350px;width:380px;top:1365px"><div style="top:1532px;font-size:44px;letter-spacing:-.02em;color:{T}">Google Ads &nbsp;&middot;&nbsp; Websites &nbsp;&middot;&nbsp; Review cards</div><div style="top:1596px;font-size:38px;letter-spacing:-.01em">@cyrusdigital</div>'''
    cc='<div style="top:180px;font-size:128px;line-height:1">Comment <span>ADS</span></div>'
    v=['<div style="top:190px;font-size:112px;line-height:1.02">Searched your own<br><span>name lately?</span></div>',cc,cc+'<div style="top:322px;font-size:72px;line-height:1.05">and I\'ll DM you<br>how to get started.</div>']
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); g=b.new_page(viewport=dict(width=W,height=H))
        for i,x in enumerate(v):
            open('end.html','w').write(f'<meta charset=utf-8><style>{css}</style>{x}{foot}'); g.goto('file://'+os.path.abspath('end.html')); g.wait_for_timeout(400); g.screenshot(path=f'end{i+1}.png',omit_background=True)
        b.close()
    os.remove('end.html')
make_end(); EN=[Image.open(f'end{i}.png').convert('RGBA') for i in (1,2,3)]
ims=[text_im(c[1],c[2]) if c[1] else None for c in C]; TOP=235
def over(fr,im,x,y):
    a=np.asarray(im); y0=max(0,y); a=a[y0-y:]; h=min(a.shape[0],H-y0); a=a[:h]; w=a.shape[1]; al=a[...,3:4].astype(np.uint16); reg=fr[y0:y0+h,x:x+w]; reg[:]=((reg.astype(np.uint16)*(255-al)+a[...,:3].astype(np.uint16)*al)//255).astype(np.uint8)
LE=[o[2] for o in TL]
def comp(fr,t):
    k=[i for i,c in enumerate(C) if t>=c[0]-.02][-1]
    # a caption never hangs over into the next scene
    if t<NS and any(c<=t+.001 and c>C[k][0]+.2 and not any(o[1]<=c-.05 and o[2]>c for o in TL) for c in CUT): return fr
    if t>=NS-.001: over(fr,EN[(t>=t0["Comment ads,"]-.02)+(t>=t0["and I'll DM you how to get started."]-.02)],0,0); return fr
    if ims[k] is None: return fr
    im=ims[k]; u=(t-C[k][0])/.13
    if u<1 and k not in (0,):
        s=.86+.14*(1-(1-max(0,u))**2)*1.0; q=im.resize((int(W*s),int(im.height*s)),Image.BILINEAR); over(fr,q,(W-q.width)//2,TOP-60+(im.height-q.height)//2)
    else: over(fr,im,0,TOP-60)
    return fr
GR="eq=contrast=1.05:saturation=1.16:brightness=0.018,unsharp=5:5:0.35"
if __name__=='__main__':
    out=sys.argv[1]; src='clay.mp4'
    if len(sys.argv)>2:
        for x in sys.argv[3].split(','):
            r=subprocess.run(['ffmpeg','-v','error','-ss',x,'-i',src,'-frames:v','1','-vf',GR+f',scale={W}:{H}','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
            fr=np.frombuffer(r,np.uint8).reshape(H,W,3).copy(); Image.fromarray(comp(fr,float(x))).save(f'{out}_{float(x):05.2f}.jpg',quality=88)
    else:
        i=subprocess.Popen(['ffmpeg','-v','error','-i',src,'-vf',f'fps={FPS},tpad=stop=6:stop_mode=clone,'+GR+f',scale={W}:{H}','-t',str(DUR),'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
        o=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i','mix.wav','-map','0:v','-map','1:a','-c:v','libx264','-preset','medium','-crf','19','-maxrate','9M','-bufsize','18M','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart','-t',str(DUR),out],stdin=subprocess.PIPE)
        n=0
        while True:
            r=i.stdout.read(W*H*3)
            if len(r)<W*H*3: break
            o.stdin.write(comp(np.frombuffer(r,np.uint8).reshape(H,W,3).copy(),n/FPS).tobytes()); n+=1
        o.stdin.close(); print(n,o.wait())
