# Re-renders only shot J of clay-matchday (camera raised so the scoreboard sits below the captions). Frames are numbered from 0;
# the result (clay.mp4 here) replaces frames round(ST['J']*12) onwards of src/clay-matchday/clay.mp4.
import sys,os,importlib.util
HERE=os.path.dirname(os.path.abspath(__file__)); sp=importlib.util.spec_from_file_location('mfilm',os.path.join(HERE,'..','clay-matchday','film.py')); F=importlib.util.module_from_spec(sp); sp.loader.exec_module(F)
FPS=F.FPS; K0=int(round(F.ST['J']*FPS)); K1=int(round(F.nxt('J')*FPS))
if __name__=='__main__':
    m=sys.argv[1]; W=int(sys.argv[2]); spp=int(sys.argv[3]); out=os.path.abspath(sys.argv[4]); os.makedirs(out,exist_ok=True)
    q=[(i-K0,i/FPS) for i in range(K0,K1)]; a,b=[int(x) for x in m.split('/')]; n=len(q)
    F.HF.run(q[n*a//b:n*(a+1)//b],W,spp,out+'/%04d.jpg')
