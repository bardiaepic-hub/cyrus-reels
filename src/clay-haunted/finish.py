# clay-haunted: captions + end card + light grade over clay.mp4, muxed with mix.wav. usage: finish.py out.mp4 [--frames t,t dir]
import json,sys,subprocess,numpy as np,os,asyncio
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import math
W,H,FPS=1080,1920,24; DUR=math.ceil((json.load(open('timing.json'))['end']+1.0)*12)/12
FT='font.ttf'; WH='#FFFFFF'; T='#45D9D1'; R='#FF7A6E'; G='#FFC93C'
TL=json.load(open('timing.json'))['lines']; t0={o[0]:o[1] for o in TL}; t1={o[0]:o[2] for o in TL}
def L(k): return t0[k]
import re as _re
_BL=eval(_re.search(r'^BL=(\[.*?\])\n',open('film.py').read(),_re.S|_re.M).group(1))
CUT=[math.floor((L(k)-.12)*12)/12 for n,k in _BL[1:]]; NS=CUT[-1]
def q(k,l,s): return (L(k),l,s)
C=[(0,[[("One ",WH),("hungry",G)],[("family.",WH)]],120),q("One chip shop.",[[("One ",WH),("chip shop.",G)]],116),q("One website from 2009.",[[("One website",WH)],[("from ",WH),("2009.",R)]],116),
q("It started with one click.",[[("It started with",WH)],[("one ",WH),("click.",T)]],108),q("Order chips.",[[("Order ",WH),("chips.",G)]],120),
q("Then the music started.",[[("Then the",WH)],[("music",R),(" started.",WH)]],112),q("By itself.",[[("By ",WH),("itself.",R)]],124),
q("The menu was a PDF.",[[("The menu",WH)],[("was a ",WH),("PDF.",R)]],116),q("It never finished loading.",[[("It ",WH),("never",R),(" finished",WH)],[("loading.",WH)]],104),
q("Somewhere, a counter was watching.",[[("Somewhere,",WH)],[("a counter",G)],[("was watching.",WH)]],104),q("Visitor number seven.",[[("Visitor",WH)],[("number ",WH),("seven.",R)]],116),
q("They tried to go back.",[[("They tried",WH)],[("to go ",WH),("back.",G)]],112),q("Under construction.",[[("Under",R)],[("construction.",R)]],112),
q("Dad found the number.",[[("Dad found",WH)],[("the ",WH),("number.",G)]],112),q("Inside a blurry photo.",[[("Inside a",WH)],[("blurry photo.",R)]],112),
q("Mum, whispered the kid.",[[("Mum,",G),(" whispered",WH)],[("the kid.",WH)]],108),q("Is it toast again?",[[("Is it",WH)],[("toast",G),(" again?",WH)]],116),
q("Down the road, Maureen fried chips for nobody.",[[("Down the road,",WH)],[("Maureen",G),(" fried chips",WH)],[("for ",WH),("nobody.",R)]],96),
q("So she did something brave.",[[("So she did",WH)],[("something ",WH),("brave.",G)]],108),
q("A new website.",[[("A ",WH),("new website.",T)]],112),q("One page. One big order button.",[[("One page.",WH)],[("One big",WH)],[("order button.",T)]],108),
q("The family escaped in ten seconds.",[[("The family ",WH),("escaped",T)],[("in ",WH),("ten seconds.",T)]],100),
q("Chips. Hot. On the table.",[[("Chips. Hot.",G)],[("On the table.",WH)]],116),
q("But the music is still playing.",[[("But the music",WH)],[("is ",WH),("still playing.",R)]],108),(NS-.02,None,0)]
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
    v=['<div style="top:190px;font-size:120px;line-height:1.02">Is your website<br><span>haunted?</span></div>',cc,cc+'<div style="top:322px;font-size:72px;line-height:1.05">and I\'ll DM you<br>how to get started.</div>']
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
    if t>=NS-.001:
        # the end shot is shrunk into the gap between the question and the logo, over a soft blur of itself, so nothing sits under the text
        im=Image.fromarray(fr); bg=im.resize((W//8,H//8)).filter(ImageFilter.GaussianBlur(6)).resize((W,H),Image.BILINEAR); bg=Image.blend(bg,Image.new('RGB',(W,H),(6,24,28)),.35)
        sc=.7; w2,h2=int(W*sc),int(H*sc); sm=im.resize((w2,h2),Image.LANCZOS); mk=Image.new('L',(w2,h2),0); ImageDraw.Draw(mk).rectangle((70,70,w2-70,h2-70),fill=255); mk=mk.filter(ImageFilter.GaussianBlur(40))
        bg.paste(sm,((W-w2)//2,195),mk); fr[:]=np.asarray(bg)
        over(fr,EN[(t>=t0["Comment site,"]-.02)+(t>=t0["and I'll DM you how to get started."]-.02)],0,0); return fr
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
