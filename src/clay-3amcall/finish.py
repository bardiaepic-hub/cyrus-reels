# clay-3amcall: captions + end card + light grade over clay.mp4, muxed with mix.wav. usage: finish.py out.mp4 [--frames t,t dir]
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
C=[(0,[[("Three in",WH)],[("the ",WH),("morning.",G)]],124),q("Clive's customers vanish.",[[("Clive's",G),(" customers",WH)],[("vanish.",R)]],112),q("Without a trace.",[[("Without a",WH)],[("trace.",T)]],124),
q("Clive.",[[("Clive.",G)]],130),q("Locksmith.",[[("Locksmith.",T)]],130),q("Never met a lock he couldn't open.",[[("Never met a",WH)],[("lock",G),(" he couldn't",WH)],[("open.",T)]],104),
q("At night, his phone never rings.",[[("At night,",WH)],[("his phone",WH)],[("never",R),(" rings.",WH)]],108),q("So where did they go?",[[("So where",WH)],[("did they ",WH),("go?",G)]],116),
q("Exhibit A.",[[("Exhibit ",WH),("A.",G)]],124),q("Derek.",[[("Derek.",G)]],130),q("Locked out.",[[("Locked ",WH),("out.",R)]],124),q("In his dressing gown.",[[("In his",WH)],[("dressing gown.",T)]],116),
q("Clive's number?",[[("Clive's",G)],[("number?",WH)]],124),q("On Derek's fridge.",[[("On Derek's",WH)],[("fridge.",T)]],120),q("Inside.",[[("Inside.",R)]],130),
q("So Derek searched.",[[("So ",WH),("Derek",G)],[("searched.",WH)]],120),q("Locksmith near me.",[[("\u201cLocksmith",WH)],[("near me.\u201d",T)]],116),
q("Top result.",[[("Top ",WH),("result.",T)]],124),q("Forty minutes away.",[[("Forty minutes",R)],[("away.",WH)]],116),
q("Derek waited.",[[("Derek",G),(" waited.",WH)]],120),q("In the rain.",[[("In the ",WH),("rain.",T)]],124),q("Two hours.",[[("Two ",R),("hours.",WH)]],124),
q("Clive was round the corner.",[[("Clive",G),(" was",WH)],[("round the ",WH),("corner.",T)]],112),q("Asleep.",[[("Asleep.",T)]],130),
q("The suspect was never a person.",[[("The ",WH),("suspect",R)],[("was never",WH)],[("a person.",WH)]],108),q("It was an ad.",[[("It was ",WH),("an ad.",G)]],124),
q("So Clive did the unthinkable.",[[("So ",WH),("Clive",G),(" did",WH)],[("the ",WH),("unthinkable.",T)]],108),q("He got his own.",[[("He got",WH)],[("his ",WH),("own.",G)]],124),
q("Next night.",[[("Next ",WH),("night.",T)]],124),q("Derek. #2",[[("Derek.",G)]],130),q("Locked out. #2",[[("Locked ",WH),("out.",R)]],124),q("Again.",[[("Again.",R)]],130),
q("Locksmith near me. #2",[[("\u201cLocksmith",WH)],[("near me.\u201d",T)]],116),q("Top result. #2",[[("Top ",WH),("result.",T)]],124),q("Clive. #2",[[("Clive.",G)]],130),
q("Four minutes.",[[("Four ",T),("minutes.",WH)]],124),q("Door open.",[[("Door ",WH),("open.",T)]],124),q("Case closed.",[[("Case ",WH),("closed.",G)]],124),
q("Clive's number? #2",[[("Clive's",G)],[("number?",WH)]],124),q("Still on the fridge.",[[("Still on the",WH)],[("fridge.",T)]],120),q("Inside. #2",[[("Inside.",R)]],130),(NS-.02,None,0)]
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
    v=['<div style="top:175px;font-size:96px;line-height:1.04">Can they<br>find you<br><span>at night?</span></div>',cc,cc+'<div style="top:322px;font-size:72px;line-height:1.05">and I\'ll DM you<br>how to get started.</div>']
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); g=b.new_page(viewport=dict(width=W,height=H))
        for i,x in enumerate(v):
            open('end.html','w').write(f'<meta charset=utf-8><style>{css}</style>{x}{foot}'); g.goto('file://'+os.path.abspath('end.html')); g.wait_for_timeout(400); g.screenshot(path=f'end{i+1}.png',omit_background=True)
        b.close()
    os.remove('end.html')
make_end(); EN=[Image.open(f'end{i}.png').convert('RGBA') for i in (1,2,3)]
def replay_im():
    f=ImageFont.truetype(FT,64); w=int(f.getlength('REPLAY'))+150; im=Image.new('RGBA',(w,120),(0,0,0,0)); d=ImageDraw.Draw(im); d.rounded_rectangle((0,0,w-1,119),60,fill=(11,13,14,230)); d.ellipse((38,40,78,80),fill=(255,59,48,255)); d.text((100,22),'REPLAY',font=f,fill='#FFFFFF'); return im
RP=replay_im()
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
        over(fr,EN[(t>=t0["Comment ads,"]-.02)+(t>=t0["and I'll DM you how to get started."]-.02)],0,0); return fr
    if ims[k] is None: return fr
    im=ims[k]; u=(t-C[k][0])/.13
    # on the two phone close-ups the caption sits over the empty result rows, so the search bar and Clive popping out stay clear
    tp=1240 if (CUT[4]<=t<CUT[5] or CUT[10]<=t<CUT[11]) else TOP
    if u<1 and k not in (0,):
        s=.86+.14*(1-(1-max(0,u))**2)*1.0; q=im.resize((int(W*s),int(im.height*s)),Image.BILINEAR); over(fr,q,(W-q.width)//2,tp-60+(im.height-q.height)//2)
    else: over(fr,im,0,tp-60)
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
