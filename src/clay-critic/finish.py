# clay-critic: captions + end card + light grade over clay.mp4, muxed with mix.wav. usage: finish.py out.mp4 [--frames t,t dir]
import json,sys,subprocess,numpy as np,os,asyncio
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import math
W,H,FPS=1080,1920,24; DUR=math.ceil((json.load(open('timing.json'))['end']+1.0)*12)/12
FT='font.ttf'; WH='#FFFFFF'; T='#45D9D1'; R='#FF7A6E'; G='#FFC93C'
TL=json.load(open('timing.json'))['lines']; t0={o[0]:o[1] for o in TL}; t1={o[0]:o[2] for o in TL}
RC={"So Clive books. Clive eats.":23.528}   # shot cut as rendered (see film.py)
def L(k): return t0[k]
def LC(k): return RC.get(k,t0[k])
import math
CUT=[math.floor((LC(k)-.12)*12)/12 for k in ("This is Nina.","This is Clive.","Hungry, he checks her website on his phone.","The menu's sideways.","He pinches. He scrolls.","And then it got worse.","Next door's Frank's Grill.","So Clive books. Clive eats.","His first five stars ever.","That night, Nina sorts it.","Next week, Clive's back.","He gives Nina six stars.","Does your website work on a phone?")]; NS=CUT[-1]
def q(k,l,s): return (L(k),l,s)
C=[(0,[[("A top ",WH),("food critic",G)],[("was ",WH),("starving.",R)]],112),q("Right outside her restaurant.",[[("Right outside",WH)],[("her ",WH),("restaurant.",G)]],112),
q("This is Nina.",[[("This is ",WH),("Nina.",G)]],118),q("Tiny place. Amazing pasta.",[[("Tiny place.",WH)],[("Amazing ",WH),("pasta.",G)]],112),
q("This is Clive.",[[("This is ",WH),("Clive.",G)]],118),q("He's never given anyone five stars.",[[("He's never given",WH)],[("anyone ",WH),("five stars.",G)]],104),
q("Hungry, he checks her website on his phone.",[[("Hungry, he checks her",WH)],[("website",T),(" on his phone.",WH)]],90),
q("The menu's sideways.",[[("The menu's",WH)],[("sideways.",R)]],120),q("The text is tiny.",[[("The text is ",WH),("tiny.",R)]],112),
q("He pinches. He scrolls.",[[("He pinches.",WH)],[("He scrolls.",WH)]],116),q("Back to the start.",[[("Back to the ",WH),("start.",R)]],112),
q("And then it got worse.",[[("And then",WH)],[("it got ",WH),("worse.",R)]],116),
q("Next door's Frank's Grill.",[[("Next door's",WH)],[("Frank's Grill.",R)]],116),q("Their site just works.",[[("Their site",WH)],[("just ",WH),("works.",R)]],116),
(math.floor((LC("So Clive books. Clive eats.")-.12)*12)/12,[[("So Clive books.",WH)],[("Clive eats.",WH)]],112),q("Clive gives Frank five stars.",[[("Clive gives ",WH),("Frank",R)],[("five stars.",G)]],108),
q("His first five stars ever.",[[("His first",WH)],[("five stars ",G),("ever.",WH)]],112),q("Front page.",[[("Front page.",R)]],124),
q("That night, Nina sorts it.",[[("That night,",WH)],[("Nina ",WH),("sorts it.",T)]],112),q("Proper site, one tap to book.",[[("Proper site,",T)],[("one tap to book.",WH)]],108),
q("Next week, Clive's back.",[[("Next week,",WH)],[("Clive's ",G),("back.",WH)]],116),q("One tap, and he's in.",[[("One tap,",T)],[("and he's in.",WH)]],116),
q("He gives Nina six stars.",[[("He gives Nina",WH)],[("six stars.",G)]],112),q("Frank wants a recount.",[[("Frank",R),(" wants",WH)],[("a recount.",WH)]],116),(NS-.02,None,0)]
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
    cc='<div style="top:180px;font-size:128px;line-height:1">Comment <span>SITE</span></div>'
    v=['<div style="top:190px;font-size:112px;line-height:1.02">Does your website<br><span>work on a phone?</span></div>',cc,cc+'<div style="top:322px;font-size:72px;line-height:1.05">and I\'ll DM you<br>how to get started.</div>']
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
    if t>=NS-.001: over(fr,EN[(t>=t0["Comment site,"]-.02)+(t>=t0["and I'll DM you how to get started."]-.02)],0,0); return fr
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
