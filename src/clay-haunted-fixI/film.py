# re-renders only shot I of clay-haunted (its frames only) after the menu board moved out of the caption area. frames come out numbered from 0000
import sys,os,importlib.util
P=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','clay-haunted','film.py')
sp=importlib.util.spec_from_file_location('hfilm',P); F=importlib.util.module_from_spec(sp); sp.loader.exec_module(F)
A,B=round(F.ST['I']*F.FPS),round(F.ST['J']*F.FPS)
if __name__=='__main__':
    a,b=[int(x) for x in sys.argv[1].split('/')]; W=int(sys.argv[2]); spp=int(sys.argv[3]); out=os.path.abspath(sys.argv[4]); os.makedirs(out,exist_ok=True)
    q=[(i-A,i/F.FPS) for i in range(A,B)]; n=len(q); F.HF.run(q[n*a//b:n*(a+1)//b],W,spp,out+'/%04d.jpg')
