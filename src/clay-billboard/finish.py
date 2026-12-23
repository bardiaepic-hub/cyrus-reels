# captions + end card + light grade over clay.mp4, muxed with mix.wav. usage: finish.py out.mp4 [--frames t,t dir]
import json,sys,subprocess,numpy as np,os,asyncio
from PIL import Image,ImageDraw,ImageFont,ImageFilter
W,H,FPS,DUR=1080,1920,24,48.0
FT='font.ttf'; WH='#FFFFFF'; T='#45D9D1'; R='#FF7A6E'; G='#FFC93C'
TL=json.load(open('timing.json'))['lines']; t0={o[0]:o[1] for o in TL}; t1={o[0]:o[2] for o in TL}
def L(k): return t0[k]
import math
CUT=[math.floor((L(k)-.12)*12)/12 for k in ('This is Big Barry.','He even sold his van','This is Tina.',"Barry thinks that's hilarious.","Then, right under Barry's massive face,","The whole street's getting soaked.",'Emergency plumber, near me.','She turns up.',"Barry's phone?",'Then Barry gets home.','No van. No tools.','And guess who turns up.','Want to be the one they find?')]; NS=CUT[-1]
def q(k,l,s): return (L(k),l,s)
C=[(0,[[("Barry just spent",WH)],[("his ",WH),("entire budget",G)]],112),q("on a giant picture of his own face.",[[("on a giant picture",WH)],[("of his ",WH),("own face.",R)]],106),
q("This is Big Barry.",[[("This is ",WH),("Big Barry.",R)]],100),q("He's a plumber.",[[("He's a plumber.",WH)]],108),q("And that's his billboard.",[[("And that's his",WH)],[("billboard.",G)]],108),q("Biggest one in town.",[[("Biggest",G),(" one in town.",WH)]],94),
q("He even sold his van",[[("He even ",WH),("sold his van",R)]],92),q("to pay for it.",[[("to pay for it.",WH)]],112),q("This is Tina.",[[("This is ",WH),("Tina.",T)]],118),q("Also a plumber.",[[("Also a plumber.",WH)]],108),q("No billboard.",[[("No billboard.",WH)]],116),
q("Just a little Google ad.",[[("Just a little",WH)],[("Google ad.",T)]],116),q("Barry thinks that's hilarious.",[[("Barry thinks",WH)],[("that's ",WH),("hilarious.",G)]],112),q("Then, right under Barry's massive face,",[[("Then, right under",WH)],[("Barry's massive face,",WH)]],92),
q("a pipe bursts.",[[("a pipe bursts.",T)]],124),q("The whole street's getting soaked.",[[("The whole street's",WH)],[("getting ",WH),("soaked.",T)]],102),q("And nobody looks up.",[[("And ",WH),("nobody",R),(" looks up.",WH)]],92),q("They all get their phones out.",[[("They all get",WH)],[("their ",WH),("phones out.",G)]],108),
q("Emergency plumber, near me.",[[("\u201cEmergency plumber",WH)],[("near me.\u201d",G)]],96),q("And up pops Tina.",[[("And up pops ",WH),("Tina.",T)]],100),q("She turns up.",[[("She turns up.",WH)]],118),q("She fixes it.",[[("She ",WH),("fixes it.",T)]],120),q("And her phone does not stop ringing.",[[("And her phone does",WH)],[("not stop ringing.",G)]],98),
q("Barry's phone?",[[("Barry's phone?",WH)]],112),q("Not one call.",[[("Not one call.",R)]],120),q("Then Barry gets home.",[[("Then Barry gets home.",WH)]],88),q("And his own kitchen's underwater.",[[("And his own kitchen's",WH)],[("underwater.",T)]],92),
q("No van. No tools.",[[("No van. No tools.",R)]],104),q("So he gets his phone out.",[[("So he gets",WH)],[("his phone out.",WH)]],108),q("And guess who turns up.",[[("And guess who",WH)],[("turns up.",T)]],112),(NS-.02,None,0)]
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
    v=['<div style="top:190px;font-size:112px;line-height:1.02">Want to be the<br><span>one they find?</span></div>',cc,cc+'<div style="top:322px;font-size:72px;line-height:1.05">and I\'ll DM you<br>how to get started.</div>']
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
