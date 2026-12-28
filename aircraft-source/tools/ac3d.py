import numpy as np, shlex
class Obj: pass
def load(path): # AC3D: returns list of objects with world-space verts and surfaces
    L=open(path,errors='replace').read().split('\n'); p=1; mats=[]; out=[]
    while L[p].startswith('MATERIAL'): mats.append(shlex.split(L[p])); p+=1
    def obj(off,R,par):
        nonlocal p
        o=Obj(); o.type=L[p].split()[1]; p+=1; o.name=''; o.tex=None; o.verts=np.zeros((0,3)); o.surfs=[]; o.crease=61; o.rep=(1,1); o.toff=(0,0); loc=np.zeros(3); rot=np.eye(3); o.parent=par
        while p<len(L):
            t=L[p].split(None,1); k=t[0] if t else ''; p+=1
            if k=='name': o.name=t[1].strip().strip('"')
            elif k=='data': p+=1
            elif k=='texture': o.tex=t[1].strip().strip('"') if not o.tex else o.tex
            elif k=='texrep': o.rep=tuple(map(float,t[1].split()))
            elif k=='texoff': o.toff=tuple(map(float,t[1].split()))
            elif k=='crease': o.crease=float(t[1])
            elif k=='loc': loc=np.array(list(map(float,t[1].split())))
            elif k=='rot': rot=np.array(list(map(float,t[1].split()))).reshape(3,3)
            elif k=='numvert': n=int(t[1]); o.verts=np.array([list(map(float,L[p+i].split()[:3])) for i in range(n)]).reshape(-1,3); p+=n
            elif k=='numsurf':
                for _ in range(int(t[1])):
                    fl=0; mt=0; refs=[]
                    while True:
                        q=L[p].split(); p+=1
                        if q[0]=='SURF': fl=int(q[1],16)
                        elif q[0]=='mat': mt=int(q[1])
                        elif q[0]=='refs':
                            for i in range(int(q[1])): a=L[p].split(); refs.append((int(a[0]),float(a[1]),float(a[2]))); p+=1
                            break
                    o.surfs.append((fl,mt,refs))
            elif k=='kids':
                R2=rot@R; off2=off+loc@R; o.v=o.verts@R2+off2; out.append(o)
                for _ in range(int(t[1])): obj(off2,R2,o)
                return
    obj(np.zeros(3),np.eye(3),None); return mats,out
