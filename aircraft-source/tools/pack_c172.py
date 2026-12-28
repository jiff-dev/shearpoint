# FlightGear C172P (GPL v2, see licenses/c172p) -> skin that rides on the soft-body structure, plus rigid parts and textures.
import sys,struct,zlib,numpy as np,cv2,math; sys.path.insert(0,'./models'); from ac3d import load
SRC='./models/c172p/Models/'; OUT='game/aircraft/'; DX,DY=.26,.27
S=lambda v:np.c_[-v[:,0]+DX,v[:,1]+DY,-v[:,2]]            # model (aft, up, left) -> structure (forward, up, right)
TEX={'fuselage.png':0,'wing.png':1,'tail.png':2,'interior.png':3,'panel.png':4,'panel_parts.png':5}
def corners(o): # triangles with smoothed normals grouped by the object's crease angle
    v=S(o.v); T=[];F=[]
    for fl,mt,r in o.surfs:
        if (fl&15)!=0 or len(r)<3: continue
        p=v[[q[0] for q in r]]; n=np.zeros(3)
        for i in range(len(r)): n+=np.cross(p[i],p[(i+1)%len(r)])
        l=np.linalg.norm(n)
        if l<1e-12: continue
        n/=l
        for i in range(1,len(r)-1): T.append((r[0],r[i],r[i+1])); F.append((n,l/2,(fl>>4)&1))
    key=[tuple(q) for q in np.round(v*2000).astype(int)]; at={}
    for t,tr in enumerate(T):
        for c in range(3): at.setdefault(key[tr[c][0]],[]).append((t,c))
    cr=math.cos(math.radians(min(o.crease,50))); grp={}; ng=0
    for k,L in at.items():
        par=list(range(len(L)))
        def f(i):
            while par[i]!=i: i=par[i]
            return i
        for i in range(len(L)):
            for j in range(i): 
                a,b=F[L[i][0]],F[L[j][0]]
                if a[2] and b[2] and a[0]@b[0]>cr: par[f(i)]=f(j)
        ids={}
        for i,q in enumerate(L):
            r=f(i)
            if r not in ids: ids[r]=ng; ng+=1
            grp[q]=ids[r]
    gn=np.zeros((ng,3))
    for (t,c),g in grp.items(): gn[g]+=F[t][0]*F[t][1]
    gn/=np.maximum(np.linalg.norm(gn,axis=1,keepdims=True),1e-12); return v,T,grp,gn
uvf=lambda o,q:(q[1]*o.rep[0]+o.toff[0],1-(q[2]*o.rep[1]+o.toff[1]))
_,obs=load(SRC+'c172-common.ac'); _,inn=load(SRC+'Interior/Panel/c172p-panel/c172p-interior.ac')
# ---- outer skin
SKIP=('HotSpot','Fast','PropellerCowlPlugs','Propeller','Spinner','LeftWheel','RightWheel','NoseWheel','Panel_','panel_','SeatMounts','glove','sun_and','courtesy','BeaconOff','landinglight','taxilight','glas_','_interior','carpethole','cablelefthinge','cablerighthinge','cableports','TieDown','fuelvent','fuelport','fuelcomp','oilcomp','OilCap','VHFAntenna','wing_1C','FuelCap','lightlanding','lighttaxi','wingvent','handle','Beacon','ELT','Marker','Transponder')
leg={'fairing1':7,'Axle':7,'NoseWheelStrut':7,'BottomLink':7,'TopLink':7,'fairing2':5,'LeftWheelStrut':5,'LeftWheelBrake':5,'fairing3':6,'RightWheelStrut':6,'RightWheelBrake':6}
hin=[((4.918,-.310,0),(5.805,1.007,.013)),((4.87869,-.42222,.135),(4.7439,-.4222,1.7279)),((4.7439,-.4222,-1.7279),(4.87869,-.42222,-.135)),((.862,.40,2.62),(.862,.52,5.46)),((.862,.52,-5.46),(.862,.40,-2.62)),((1.152,.32,-2.62),(1.152,.32,2.62))]
ctl={'rudder_1':(4,0),'RearNavLight':(4,0),'elevatorleft':(3,1),'elevatorright':(3,2),'elevatortrim':(3,2),'leftaileron':(2,3),'rightaileron':(2,4),'flaps':(1,5)}
c=lambda n:[o for o in obs if o.name==n][0]; mid=lambda n:S(c(n).v).min(0)*.5+S(c(n).v).max(0)*.5; WC=[mid('LeftWheel'),mid('RightWheel'),mid('NoseWheel')]
V=[];IDX={};tri=[];glass=[];rep={}; ngt=0; used=[]
for o in obs:
    if not o.surfs or (any(k in o.name for k in SKIP) and o.name not in leg and o.name!='BeaconMount'): continue
    if o.name=='landinglightcover': pass
    v,T,grp,gn=corners(o); isg=o.tex is None or 'glass' in o.tex or o.name in('leftwindow','rightwindow','glas'); used.append((o.name,len(T)))
    n=o.name; mat=TEX.get(o.tex,0)
    for t,tr in enumerate(T):
        ids=[]
        for k,q in enumerate(tr):
            p=v[q[0]]; reg,w=0,0.; x,y,z=p
            if n in leg: reg=leg[n]; h=WC[reg-5]; w=1. if 'fairing' in n or n in('Axle','LeftWheelBrake','RightWheelBrake') else np.clip((abs(z)-.42)/(1.06-.42),0,1) if reg<7 else np.clip((-.42-y)/(.38),0,1)
            elif n in('hstab','elevatorleft','elevatorright','elevatortrim'): reg=2
            elif n in('rudder_1','RearNavLight') or n.startswith('vstab') and (y>.18 or x<-4.6): reg=3
            elif 'wing' in n or 'aileron' in n or n in('flaps','LeftNavLight','RightNavLight','PitotTube','Antenna_VOR') : reg=3 if n=='Antenna_VOR' else 1
            elif n=='fuselage' and abs(z)>.62: reg=4; w=np.clip((abs(z)-.50)/(2.32-.50),0,1)
            cc,hh=ctl.get(n,(0,0)); u,vv=uvf(o,q); key=(n,grp[(t,k)],round(u,5),round(vv,5),q[0])
            if key not in IDX: IDX[key]=len(V); g=(n,grp[(t,k)]); rep.setdefault(g,len(V)); V.append((*p,u,vv,7 if isg else mat,cc|hh<<4,reg,int(round(w*255)),rep[g]))
            ids.append(IDX[key])
        (glass if isg else tri).append(ids)
b=b'SPM1'+struct.pack('<III',len(V),len(tri),len(glass))+np.array(WC,'<f4').tobytes()+S(np.array([p for h in hin for p in h])).astype('<f4').tobytes()+b''.join(struct.pack('<5f4BI',*q) for q in V)+np.array(tri,'<u4').tobytes()+np.array(glass,'<u4').tobytes()
open(OUT+'c172.skin','wb').write(struct.pack('<I',len(b))+zlib.compress(b,9)); print('skin verts',len(V),'tris',len(tri),'glass',len(glass)); print(sorted(used,key=lambda q:-q[1])[:12]); P=np.array([q[:3] for q in V]); print('extent',P.min(0).round(2),P.max(0).round(2),'wheels',np.round(WC,2).tolist())
# ---- rigid parts: surfaces per texture, normals baked
def part(f,objs,xf,skip=()):
    g={}
    for o in objs:
        if not o.surfs or any(k in o.name for k in skip): continue
        m=TEX.get(o.tex,6 if o.tex is None else 5); v,T,grp,gn=corners(o); G=g.setdefault(m,([],[],[],[],{})); 
        for t,tr in enumerate(T):
            for k in(0,2,1):
                q=tr[k]; u,vv=uvf(o,q); key=(id(o),grp[(t,k)],round(u,5),round(vv,5),q[0])
                if key not in G[4]: G[4][key]=len(G[0]); G[0].append(v[q[0]]); G[1].append(gn[grp[(t,k)]]); G[2].append((u,vv))
                G[3].append(G[4][key])
    b=struct.pack('<I',len(g))
    for m,(p,n,u,i,_) in sorted(g.items()): b+=struct.pack('<III',m,len(p),len(i))+xf(np.array(p),1).astype('<f4').tobytes()+xf(np.array(n),0).astype('<f4').tobytes()+np.array(u,'<f4').tobytes()+np.array(i,'<i4').tobytes(); print(f,'tex',m,'verts',len(p),'tris',len(i)//3)
    open(OUT+f,'wb').write(struct.pack('<I',len(b))+zlib.compress(b,9))
ax=lambda c0,s:(lambda a,pt:(lambda a:np.c_[a[:,0],a[:,2],-a[:,1]]*(s if pt else 1))(a-c0 if pt else a)); hubc=mid('Spinner').copy(); hubc[0]=mid('Propeller')[0]
part('wheel_main.part',[c('LeftWheel')],ax(WC[0],1/.18)); part('wheel_nose.part',[c('NoseWheel')],ax(WC[2],1/.18))
pr=lambda s:(lambda a,pt:(lambda a:np.c_[a[:,2],a[:,1],-a[:,0]]*(s if pt else 1))(a-hubc if pt else a)); part('prop.part',[c('Propeller')],pr(1.11)); part('spinner.part',[c('Spinner')],pr(1.0)); print('hub',hubc.round(3))
cab=lambda a,pt:np.c_[a[:,2],a[:,1],-a[:,0]]              # right, up, aft in structure metres; the game shifts it to the dash
part('cabin.part',inn+[o for o in obs if o.name in('Panel_0','Panel_1','gloveboxdoor') or o.name.startswith('SeatMounts')],cab,skip=('glass_panel','bolts','TrimWheel','Baggage','HotSpot','hotspot','InstrumentCover','Placard','placard','mike','BreakersBase','strap'))
# ---- textures: our own livery, no maker's marks and no registration
def tx(n): return cv2.imread(SRC+n,-1)[...,:3]
def text(a,s,x,y,h,col,rot=0):
    (w,hh),_=cv2.getTextSize(s,cv2.FONT_HERSHEY_DUPLEX,1,2); k=h/hh; m=np.zeros((int(h*1.8),int(w*k)+20),np.uint8); cv2.putText(m,s,(8,int(h*1.35)),cv2.FONT_HERSHEY_DUPLEX,k,255,max(2,int(h/7)),cv2.LINE_AA)
    if rot: m=np.rot90(m,rot)
    y0,x0=int(y-m.shape[0]/2),int(x-m.shape[1]/2); r=a[y0:y0+m.shape[0],x0:x0+m.shape[1]]; r[:]=r*(1-m[...,None]/255.)+np.array(col)*(m[...,None]/255.)
def clean(a,x0,y0,x1,y1): # paint out lettering: keep the light shading underneath
    k=3.2; x0,y0,x1,y1=[int(q*k) for q in(x0,y0,x1,y1)]; r=a[y0:y1,x0:x1]; e=np.concatenate([r[0],r[-1],r[:,0],r[:,-1]]); r[:]=cv2.GaussianBlur(np.broadcast_to(np.linspace(r[0].mean(0),r[-1].mean(0),y1-y0)[:,None],r.shape).astype(np.float32),(0,0),5)
def livery(a): # blue -> deep orange
    h=cv2.cvtColor(a,cv2.COLOR_BGR2HSV).astype(np.float32); m=np.clip((h[...,1]-90)/70,0,1)*((h[...,0]>95)&(h[...,0]<130)); v=h[...,2]/100.; o=np.stack([18*v,62*v,212*v],-1); return np.clip(a*(1-m[...,None])+o*m[...,None],0,255).astype(np.uint8)
NAVY=(60,34,20); f,w,t=tx('fuselage.png').copy(),tx('wing.png').copy(),tx('tail.png').copy()
clean(f,410,89,496,119); clean(f,92,434,176,466); clean(w,49,42,85,160); clean(w,49,478,85,596); clean(t,1630-1280,24,1652-1280,47); clean(t,1577-1280,84,1619-1280,100); clean(t,1342-1280,285,1366-1280,308); clean(t,1376-1280,344,1420-1280,360)
f,w,t=livery(f),livery(w),livery(t); text(f,'SP-172',455*3.2,104*3.2,46,NAVY); text(f,'SP-172',134*3.2,450*3.2,46,NAVY); text(w,'SP-172',66*3.2,101*3.2,66,NAVY,3); text(w,'SP-172',66*3.2,537*3.2,66,NAVY,3); text(t,'KESTREL',(1598-1280)*3.2,92*3.2,18,NAVY); text(t,'KESTREL',(1398-1280)*3.2,352*3.2,18,NAVY)
pn,pp=tx('panel.png').copy(),tx('panel_parts.png').copy(); pn[1050:1095,150:240]=pn[1100:1145,150:240]; text(pn,'SP-172',196,1073,22,(200,215,225))
pp[478:826,8:206]=(74,38,20); text(pp,'KESTREL',106,560,24,(235,235,235)); text(pp,'CHECKLIST',106,610,20,(235,235,235)); pp[562:602,264:312]=(22,22,22)   # manual and pedal badge
for n,a in(('fuselage',f),('wing',w),('tail',t),('interior',tx('interior.png')),('panel',pn),('panel_parts',pp)): cv2.imwrite(OUT+'c172_'+n+'.webp',a,[cv2.IMWRITE_WEBP_QUALITY,93])
cv2.imwrite('/tmp/i1.png',np.hstack([cv2.resize(q,(800,800),interpolation=cv2.INTER_AREA) for q in(f,w,t)]))
