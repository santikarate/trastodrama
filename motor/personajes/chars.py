import bpy, sys, math, random, os, json, time
import numpy as np
from mathutils import Vector, Matrix
from mathutils.bvhtree import BVHTree
OUT='/home/claude/v/r/'
W,H=1620,2160
D=math.radians

def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s=bpy.context.scene
    s.render.engine='CYCLES'; c=s.cycles
    c.device='CPU'; c.samples=28; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'
    c.max_bounces=6; c.use_adaptive_sampling=True; c.adaptive_threshold=.03
    s.render.film_transparent=True
    s.render.resolution_x=W; s.render.resolution_y=H
    s.render.image_settings.file_format='PNG'; s.render.image_settings.color_mode='RGBA'
    s.render.threads_mode='AUTO'; s.render.use_persistent_data=True
    s.view_settings.view_transform='AgX'
    try: s.view_settings.look='AgX - Punchy'
    except Exception as e: print(e)
    s.view_settings.exposure=.6
    w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True
    b=w.node_tree.nodes.get('Background') or w.node_tree.nodes.new('ShaderNodeBackground')
    b.inputs[0].default_value=(.62,.5,.75,1); b.inputs[1].default_value=.55
    def area(loc,size,e,col,tgt=(0,0,0)):
        l=bpy.data.lights.new('a','AREA'); l.energy=e; l.size=size; l.color=col
        o=bpy.data.objects.new('a',l); s.collection.objects.link(o); o.location=loc
        o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    area((-3.2,-4.5,3.6),2.2,430,(1,.86,.68))
    area((3.6,2.6,2.6),1.6,620,(1,.62,.42))
    area((-3.8,2.4,1.5),1.6,330,(.55,.62,1))
    area((3,-5,-1),3,70,(1,.7,.75))
    cam=bpy.data.cameras.new('c'); cam.lens=85; co=bpy.data.objects.new('c',cam); s.collection.objects.link(co)
    co.location=(0,-11.5,.25); co.rotation_euler=(D(89),0,0); s.camera=co
    cam.sensor_fit='VERTICAL'; cam.sensor_height=36
    return s

def mat(name,col,rough=.45,sss=0,sr=(1,.3,.15),coat=0,emit=0,metal=0,attr=None,noise=None,alpha=1,blush=None,sheen=0,bump=0):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree
    p=[n for n in nt.nodes if n.type=='BSDF_PRINCIPLED']
    p=p[0] if p else nt.nodes.new('ShaderNodeBsdfPrincipled')
    I=p.inputs
    I['Base Color'].default_value=(*col,1); I['Roughness'].default_value=rough; I['Metallic'].default_value=metal
    I['Subsurface Weight'].default_value=sss; I['Subsurface Radius'].default_value=sr; I['Subsurface Scale'].default_value=.12
    I['Coat Weight'].default_value=coat; I['Coat Roughness'].default_value=.08; I['Alpha'].default_value=alpha
    I['Sheen Weight'].default_value=sheen
    if emit: I['Emission Color'].default_value=(*col,1); I['Emission Strength'].default_value=emit
    if attr:
        a=nt.nodes.new('ShaderNodeAttribute'); a.attribute_name=attr; nt.links.new(a.outputs['Color'],I['Base Color'])
    if bump:
        n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=28; b=nt.nodes.new('ShaderNodeBump')
        b.inputs['Strength'].default_value=bump; b.inputs['Distance'].default_value=.03
        nt.links.new(n.outputs[0],b.inputs['Height']); nt.links.new(b.outputs[0],I['Normal'])
    return m

def mesh(name,v,f,m,cols=None,smooth=True,par=None):
    me=bpy.data.meshes.new(name); me.from_pydata([tuple(x) for x in v],[],f); me.update()
    if smooth: me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    if cols is not None:
        a=me.color_attributes.new('col','FLOAT_COLOR','POINT')
        a.data.foreach_set('color',np.c_[cols,np.ones(len(cols))].astype('f4').ravel())
    o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o)
    if m: me.materials.append(m)
    return o

def lathe(fn,nu=160,nv=140):
    """fn(phi array, t) -> pts ; closed with poles"""
    ph=np.linspace(0,2*np.pi,nu,endpoint=False); v=[];
    ts=(1-np.cos(np.linspace(0,np.pi,nv+2)))/2
    v.append(fn(ph,0.0).mean(0,keepdims=True))
    for t in ts[1:-1]: v.append(fn(ph,t))
    v.append(fn(ph,1.0).mean(0,keepdims=True))
    v=np.concatenate(v); f=[]
    for j in range(nu): f.append((0,1+(j+1)%nu,1+j))
    for i in range(nv-1):
        a=1+i*nu; b=a+nu
        for j in range(nu): k=(j+1)%nu; f.append((a+j,a+k,b+k,b+j))
    a=1+(nv-1)*nu; e=len(v)-1
    for j in range(nu): f.append((a+j,a+(j+1)%nu,e))
    return v,f

def ell(c,r,m,rot=None,n=40):
    v,f=lathe(lambda p,t:np.c_[math.sin(math.pi*t)*np.cos(p),math.sin(math.pi*t)*np.sin(p),np.full_like(p,-math.cos(math.pi*t))],n,n//2)
    o=mesh('e',v*np.array(r),f,m); o.location=c
    if rot: o.rotation_euler=rot
    return o

def tube(pts,rad,m,n=14,closed=False,sub=6):
    P=np.array(pts,float); R=np.array(rad,float)*np.ones(len(P)) if np.ndim(rad)==0 else np.array(rad,float)
    if sub>1 and not closed and len(P)>2:   # catmull-rom
        Q=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]); out=[];ro=[]
        for i in range(1,len(Q)-2):
            for s in np.linspace(0,1,sub,endpoint=False):
                a,b,c,d=Q[i-1:i+3]
                out.append(.5*((2*b)+(-a+c)*s+(2*a-5*b+4*c-d)*s*s+(-a+3*b-3*c+d)*s**3)); ro.append(R[i-1]*(1-s)+R[i]*s)
        out.append(P[-1]);ro.append(R[-1]); P=np.array(out);R=np.array(ro)
    N=len(P); T=np.roll(P,-1,0)-np.roll(P,1,0)
    if not closed: T[0]=P[1]-P[0];T[-1]=P[-1]-P[-2]
    T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-9
    ref=np.array([0,1,0.]) if abs(T[:,1]).mean()<.8 else np.array([1,0,0.])
    A=np.cross(T,ref);A/=np.linalg.norm(A,axis=1,keepdims=True)+1e-9;B=np.cross(T,A)
    ph=np.linspace(0,2*np.pi,n,endpoint=False)
    v=(P[:,None]+R[:,None,None]*(A[:,None]*np.cos(ph)[None,:,None]+B[:,None]*np.sin(ph)[None,:,None])).reshape(-1,3)
    f=[]
    for i in range(N if closed else N-1):
        k=(i+1)%N
        for j in range(n): l=(j+1)%n; f.append((i*n+j,i*n+l,k*n+l,k*n+j))
    o=mesh('t',v,f,m)
    if not closed:
        for p,r in((P[0],R[0]),(P[-1],R[-1])):
            if r>.004: ell(p,(r,r,r),m,n=16)
    return o

def leaf(base,direc,L,wid,m,droop=.3,up=(0,0,1)):
    d=np.array(direc,float);d/=np.linalg.norm(d); u=np.array(up,float); s=np.cross(d,u); s/=np.linalg.norm(s)+1e-9; n=np.cross(s,d)
    v=[];f=[]; K=16;J=7
    for i in range(K):
        t=i/(K-1); w=wid*math.sin(math.pi*min(1,t**.7*.93+.07))**.8
        for j in range(J):
            q=(j/(J-1)-.5)*2
            v.append(np.array(base)+d*L*t+s*w*q+n*(-droop*L*t*t+abs(q)*w*.35))
    for i in range(K-1):
        for j in range(J-1): a=i*J+j; f.append((a,a+1,a+J+1,a+J))
    o=mesh('leaf',v,f,m); q=o.modifiers.new('s','SOLIDIFY'); q.thickness=.022
    return o

def hand(p,direc,m,s=1,mode='open',side=1):
    p=np.array(p,float); d=np.array(direc,float); d/=np.linalg.norm(d)
    ell(p,(.115*s,.09*s,.115*s),m)
    fw=np.array([0,-1,0.]); a=np.cross(d,fw); a/=np.linalg.norm(a)+1e-9
    for k,q in enumerate((-.6,0,.6)):
        L=.22*s if not(mode=='point' and k!=1) else .07*s
        if mode=='point' and k==1: L=.32*s
        dd=d+a*q*.65; dd/=np.linalg.norm(dd); b=p+dd*.07*s+a*q*.05*s
        tube([b,b+dd*L*.55+fw*.02,b+dd*L+fw*.03],[.052*s,.05*s,.04*s],m,n=10,sub=4)
    dd=a*side*1+d*.35; dd/=np.linalg.norm(dd)
    tube([p+dd*.05*s,p+dd*.13*s+fw*.03,p+dd*.2*s+fw*.03],[.05*s,.048*s,.04*s],m,n=10,sub=4)

class Face:
    def __init__(s,body,f):
        s.b=body; dg=bpy.context.evaluated_depsgraph_get(); s.bvh=BVHTree.FromObject(body,dg); s.f=f
    def y(s,x,z):
        h=s.bvh.ray_cast(Vector((x,-6,z)),Vector((0,1,0))); return h[0].y if h[0] else 0.
    def outline(s,M,n=72):
        f=s.f; w,h,sm=M; w*=f['mw']; u=np.linspace(0,2*np.pi,n,endpoint=False)
        x=w*np.sign(np.cos(u))*abs(np.cos(u))**.85; z=np.where(np.sin(u)>0,.38,.62)*h*f['mw']*np.sin(u)+sm*f['mw']*((x/w)**2-.4)
        return np.c_[f['cx']+x,f['mz']+z]
    def parts(s,E,M):
        """E: lid, blink, gaze(x,z), brow(inner,outer,raise), roll ; M: mouth"""
        f=s.f; made=[]; before=set(bpy.context.scene.objects)
        re=f['re']
        for sd in(-1,1):
            if f.get('patch')==sd: continue
            ex=f['cx']+sd*f['ex']; ey=s.y(ex,f['ez'])+re*f.get('emb',.45); c=(ex,ey,f['ez'])
            # eyeball
            nr=90
            def fn(p,t): a=math.pi*t; return np.c_[math.sin(a)*np.cos(p),np.full_like(p,-math.cos(a)),math.sin(a)*np.sin(p)]
            v,fc=lathe(fn,64,nr); an=np.degrees(np.arccos(np.clip(-v[:,1],-1,1))); ang=np.arctan2(v[:,2],v[:,0])
            ir=np.array(f['iris']); pi=f.get('pup',17)*E.get('pupil',1); ii=36
            col=np.full((len(v),3),.93)
            k=(an<ii); br=(.55+.9*(an-pi)/(ii-pi))*(1+.18*np.sin(ang*22))*(1.15-.55*np.sin(ang)); col[k]=np.clip(ir*br[k,None],0,1)
            col[(an<ii+1.5)&(an>ii-3.5)]=ir*.18; col[an<pi]=.004
            o=mesh('eye',v*re,fc,s.meye,cols=col); o.location=c
            gx,gz=E['gaze']; o.rotation_euler=(D(-gz*24),0,D(gx*24-sd*-3))
            # glint
            g=ell((ex-re*.30,ey-re*.93,f['ez']+re*.36),(re*.12,re*.05,re*.14),s.mgl,n=16)
            ell((ex+re*.26,ey-re*.97,f['ez']-re*.22),(re*.05,re*.03,re*.05),s.mgl,n=12)
            # lids
            roll=E.get('roll',0)*sd
            for up in(1,0):
                if up: th=-E['lid']+(E['lid']+40)*E['blink']
                else: th=E.get('low',52)-12*E['blink']
                v,fc=lathe(lambda p,t:np.c_[math.sin(math.pi*t/2)*np.cos(p),math.sin(math.pi*t/2)*np.sin(p),np.full_like(p,math.cos(math.pi*t/2)*(1 if up else -1))],56,24)
                o=mesh('lid',v*re*1.085,fc,s.mlid if up else s.mskin2); o.location=c
                R=Matrix.Rotation(D(roll if up else 0),4,'Y')@Matrix.Rotation(D(th),4,'X'); o.rotation_euler=R.to_euler()
                if up:
                    R3=np.array(R.to_3x3()); cc=np.array(c); r1=re*1.09
                    ed=[cc+R3@np.array([r1*math.cos(q),-r1*math.sin(q),0]) for q in np.linspace(.12,math.pi-.12,24)]
                    tube(ed,.013 if not f.get('lash') else .024,s.mdark,n=8,sub=1)
                    if f.get('lash'):
                        for q in np.linspace(.25,1.25,5):
                            qq=q if sd>0 else math.pi-q
                            b=np.array([math.cos(qq),-math.sin(qq),0.])
                            tube([cc+R3@(b*r1),cc+R3@(b*r1*1.18+np.array([0,0,.03])),cc+R3@(b*r1*1.32+np.array([sd*.02,0,.11]))],[.02,.014,.003],s.mdark,n=8,sub=4)
            # brows
            bi,bo,rz=E['brow']; bw=f.get('bw',.05); bz=f['ez']+re*1.28+rz
            P=[]
            for q,zz in((-.85,bi),(-.2,(bi+bo)/2+.05),(.45,bo*.6+bi*.1+.05),(1.0,bo-.02)):
                x=ex+sd*q*re; z=bz+zz; P.append((x,min(s.y(x,z),ey-re*.55 if q<.6 else 9)-.03,z))
            tube(P,[bw,bw*1.05,bw*.85,bw*.35],s.mbrow,n=12)
        # mouth
        ol=s.outline(M); closed=M[1]<.05
        ys=np.array([s.y(x,z) for x,z in ol])
        for m in list(s.b.modifiers):
            if m.type=='BOOLEAN': s.b.modifiers.remove(m)
        if not closed:
            n=len(ol); v=[(x,-4,z) for x,z in ol]+[(x,yy+.34,z) for (x,z),yy in zip(ol,ys)]
            fc=[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]
            fc=[tuple(x) for x in fc]
            cu=mesh('cut',v,fc,s.mmouth,smooth=False)
            import bmesh
            bm=bmesh.new(); bm.from_mesh(cu.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(cu.data); bm.free()
            cu.hide_render=True
            md=s.b.modifiers.new('b','BOOLEAN'); md.object=cu; md.operation='DIFFERENCE'; md.solver='EXACT'; md.material_mode='TRANSFER'
            w=M[0]*f['mw']; h=M[1]*f['mw']; top=ol[:,1].max() if M[2]<0 else f['mz']+.38*h-M[2]*f['mw']*.4
            th=min(.4*h,.13)
            xs=np.linspace(-w*.86,w*.86,25); v=[];fc=[]
            for x in xs:
                yy=s.y(f['cx']+x,f['mz'])+.075; zt=top+.03+ M[2]*f['mw']*(x/w)**2
                for a,b in((0,0),(.0,-th-.03),(.05,-th-.045),(.12,-th-.02)): v.append((f['cx']+x,yy+a,zt+b))
            for i in range(24):
                for j in range(3): a=i*4+j; fc.append((a,a+1,a+5,a+4))
            mesh('teeth',v,fc,s.mteeth)
            if h>.15: ell((f['cx'],s.y(f['cx'],f['mz'])+.2,ol[:,1].min()+h*.02),(w*.62,.15,h*.3),s.mtong)
        if closed:
            L=ol[:len(ol)//2+1]; L=[(x,s.y(x,f['mz']+M[2]*f['mw']*(((x-f['cx'])/(M[0]*f['mw']))**2-.4))-.0,f['mz']+M[2]*f['mw']*(((x-f['cx'])/(M[0]*f['mw']))**2-.4)) for x,_ in L]
            n=len(L); lr=f['lip']; tube(L,[lr*(.45+.75*math.sin(math.pi*i/(n-1))) for i in range(n)],s.mlip,n=12,sub=1)
            if f.get('lash'): tube([(x,y-.005-lr*.9*math.sin(math.pi*i/(n-1)),z) for i,(x,y,z) in enumerate(L)],.009,s.mdark,n=8,sub=1)
        else:
            tube(np.c_[ol[:,0],ys-.004,ol[:,1]],f['lip'],s.mlip,n=12,closed=True)
        s.new=[o for o in bpy.context.scene.objects if o not in before]
    def clear(s):
        for m in list(s.b.modifiers):
            if m.type=='BOOLEAN': s.b.modifiers.remove(m)
        for o in s.new: bpy.data.objects.remove(o,do_unlink=True)

def commons(F,skin,skin2,lid,lip,brow,dark=(.02,.008,.01)):
    F.meye=mat('eye',(1,1,1),.06,attr='col',coat=1); F.mgl=mat('gl',(1,1,1),emit=6)
    F.mlid=lid;F.mskin2=skin2;F.mlip=lip;F.mbrow=mat('brow',brow,.6);F.mdark=mat('dk',dark,.5)
    F.mmouth=mat('mo',(.16,.012,.02),.5); F.mteeth=mat('te',(.93,.9,.84),.18,coat=.5); F.mtong=mat('to',(.75,.14,.17),.35,sss=.4)

def blushcol(col,v,f,front,c,amt=.5,r=.17):
    for sd in(-1,1):
        d=np.hypot(v[:,0]-(f['cx']+sd*f['ex']*1.45),v[:,2]-(f['ez']-f['re']*1.35)); k=np.exp(-(d/r)**2)*amt*(v[:,1]<front); col[:]=col*(1-k[:,None])+np.array(c)*k[:,None]

# ---------- characters ----------
def strawberry(pose):
    f=dict(cx=0,ez=.28,ex=.33,re=.285,mz=-.27,mw=.30,lip=.034,iris=(.16,.42,.12),lash=1,bw=.036)
    def prof(t):  # t 0 bottom..1 top
        z=-1.28+2.2*t; r=1.0*(math.sin(math.pi*min(1,t*.5/.68)) if t<.68 else math.sqrt(max(0,1-((t-.68)/.32)**2.4)))
        r=max(r,0)**.82; return z,r
    def fn(p,t): z,r=prof(t); return np.c_[r*np.cos(p),r*.88*np.sin(p),np.full_like(p,z)]
    v,fc=lathe(fn,300,240)
    # seeds
    S=[]
    for i,t in enumerate(np.linspace(.1,.93,13)):
        z,r=prof(t); n=max(5,int(r*17))
        for j in range(n):
            a=2*math.pi*(j+.5*(i%2))/n; x,y=r*math.cos(a),r*.88*math.sin(a)
            if y<.1:
                if abs(abs(x)-f['ex'])<.36 and abs(z-f['ez']-.03)<.42: continue
                if abs(x)<.44 and -.62<z<.1: continue
            S.append((x,y,z,a))
    S=np.array(S); c0=v.mean(0); nrm=v-np.array([0,0,-.1]); nrm/=np.linalg.norm(nrm,axis=1,keepdims=True)
    disp=np.zeros(len(v))
    for x,y,z,a in S: disp+=np.exp(-(((v-np.array([x,y,z]))**2).sum(1))/.062**2)
    col=np.tile(np.array([.72,.012,.022]),(len(v),1)); t=np.clip((v[:,2]-.62)/.35,0,1)[:,None]; col=col*(1-t*.5)+np.array([.9,.42,.2])*t*.5
    blushcol(col,v,f,.0,(.95,.12,.16),.55)
    v=v-nrm*np.clip(disp,0,1)[:,None]*.045
    m=mat('sb',(1,1,1),.3,sss=.25,sr=(1,.15,.1),attr='col',coat=.6)
    b=mesh('body',v,fc,m,cols=col)
    ms=mat('seed',(.95,.62,.16),.35,coat=.5)
    for x,y,z,a in S:
        n=Vector((x,y/.88,(z+.1)*.55)).normalized(); o=ell(Vector((x,y,z))-n*.022,(.026,.017,.045),ms,n=10); o.rotation_euler=n.to_track_quat('Y','Z').to_euler()
    g=mat('leaf',(.08,.36,.05),.45,sss=.1,coat=.2)
    for i in range(11):
        a=2*math.pi*i/11+.2; leaf((.05*math.cos(a),.05*math.sin(a),.93),(math.cos(a),math.sin(a),.32 if i%2 else .1),.62,.15,g,droop=.55)
    F=Face(b,f); commons(F,m,mat('l2',(.62,.012,.02),.4,sss=.2),mat('lid',(.75,.09,.14),.35,sss=.2,coat=.3),mat('lip',(.42,.0,.03),.18,coat=1),(.09,.015,.01))
    # tiara + veil
    mv=mat('veil',(1,.97,.98),.6,alpha=.42,sheen=.5); pe=mat('pearl',(.95,.9,.87),.15,coat=1)
    fl=mat('fl',(1,.86,.9),.5,sss=.3)
    for i in range(9):
        a=math.pi*(1.12+.76*i/8); x,y=.52*math.cos(a),.50*math.sin(a); z=1.02+.1*math.sin(math.pi*i/8)
        for k in range(5): q=2*math.pi*k/5; ell((x+.055*math.cos(q),y-.02,z+.055*math.sin(q)),(.045,.03,.045),fl,n=12)
        ell((x,y-.05,z),(.028,.028,.028),pe,n=12)
    vv=[];ff=[];A=90;Bn=30
    for i in range(Bn):
        t=i/(Bn-1)
        for j in range(A):
            a=math.pi*(-.08+1.16*j/(A-1)); r=.45+.95*t**.6+.045*math.sin(a*22)*t; vv.append((r*math.cos(a),.16+r*.75*math.sin(a)*.9,1.14-2.9*t**1.25))
    for i in range(Bn-1):
        for j in range(A-1): k=i*A+j; ff.append((k,k+1,k+A+1,k+A))
    mesh('veil',vv,ff,mv)
    ar=mat('arm',(.62,.02,.03),.4,sss=.2)
    if pose=='belly':
        tube([(.8,-.2,-.35),(1.02,-.5,-.72),(.55,-.92,-.92),(.2,-.95,-.86)],.055,ar); hand((.12,-.98,-.84),(-1,0,-.1),ar,side=1)
        tube([(-.8,-.2,-.35),(-1.08,-.45,-.75),(-.65,-.88,-1.05),(-.3,-.9,-1.02)],.055,ar); hand((-.24,-.92,-1.0),(1,0,0),ar,side=-1)
    elif pose=='shock':
        for q in(-1,1): tube([(q*.8,-.2,-.35),(q*1.12,-.5,-.55),(q*1.02,-.8,-.2)],.055,ar); hand((q*.96,-.84,-.1),(-q*.35,0,1),ar,side=-q)
    else:
        bq=mat('bq',(1,.8,.85),.5,sss=.3)
        for q in(-1,1): tube([(q*.8,-.2,-.35),(q*1.02,-.5,-.85),(q*.2,-1.05,-.95)],.055,ar)
        random.seed(3)
        for i in range(34): ell((random.gauss(0,.17),-1.05-random.random()*.12,-.78+random.gauss(0,.11)),(.075,)*3,bq if i%3 else fl,n=12)
        for i in range(9): a=2*math.pi*i/9; leaf((0,-1.02,-.8),(math.cos(a),-.2,math.sin(a)),.42,.09,g)
    return F

def banana(twin,pose):
    f=dict(cx=.02,ez=.42,ex=.265,re=.25,mz=-.17,mw=.27,lip=.028,iris=(.28,.13,.05) ,bw=.05)
    if twin: f['patch']=1
    def cen(t): z=-1.65+3.0*t; return .34*((t-.55)/.5)**2*1.0-.02, z
    def fn(p,t):
        x,z=cen(t); r=.66*max(0,1-abs((t-.5)/.5)**3.2)**.55
        if t>.88: r=max(r,.13*min(1,(1-t)*60+.6))
        q=1+.028*np.cos(5*(p+math.pi/2)); return np.c_[x+r*q*np.cos(p),r*q*np.sin(p),np.full_like(p,z)]
    v,fc=lathe(fn,220,240)
    col=np.tile(np.array([.95,.56,.012]),(len(v),1)); z=v[:,2]
    k=np.clip((z-1.12)/.22,0,1)[:,None]; col=col*(1-k)+np.array([.36,.42,.06])*k
    k=np.clip((-1.42-z)/.12,0,1)[:,None]; col=col*(1-k)+np.array([.07,.035,.015])*k
    k=np.clip((z-1.31)/.03,0,1)[:,None]; col=col*(1-k)+np.array([.10,.05,.02])*k
    random.seed(8 if twin else 5); vs=v
    for i in range(70 if twin else 16):
        a=random.uniform(0,2*math.pi);t=random.uniform(.12,.88); p=fn(np.array([a]),t)[0]
        if abs(p[0])<.5 and p[1]<0 and -.4<p[2]<.8 and not twin: continue
        r=random.uniform(.015,.04)*(1.7 if twin and random.random()<.25 else 1); d=((v-p)*np.array([1,1,.55])); k=np.clip(1.6-np.sqrt((d**2).sum(1))/r,0,1)[:,None]*.85; col=col*(1-k)+np.array([.17,.07,.015])*k
    blushcol(col,v,f,0,(.95,.33,.08),.5,.15)
    m=mat('bn',(1,1,1),.38,sss=.18,sr=(1,.5,.1),attr='col',coat=.35)
    b=mesh('body',v,fc,m,cols=col)
    F=Face(b,f); commons(F,m,mat('l2',(.85,.52,.04),.4,sss=.2),mat('lid',(.80,.44,.035),.4,sss=.2),mat('lip',(.55,.2,.05),.35,coat=.4),(.045,.02,.01))
    ell((f['cx'],F.y(f['cx'],.13)-.03,.13),(.085,.085,.075),F.mskin2)
    bl=mat('blk',(.008,.008,.012),.35,sheen=.05)
    ar=mat('arm',(.88,.54,.045),.4,sss=.2)
    if twin:
        # patch
        ex=f['cx']+f['ex'];y=F.y(ex,f['ez'])
        ell((ex,y+.02,f['ez']),(.27,.13,.25),bl,rot=(0,0,D(24)))
        P=[]
        for a in np.linspace(0,2*np.pi,60,endpoint=False):
            zz=f['ez']+.05-.42*math.cos(a+.0)*1 if 0 else f['ez']+.30*(-math.cos(a)); h=F.bvh.ray_cast(Vector((6*math.cos(a),6*math.sin(a),zz)),Vector((-math.cos(a),-math.sin(a),0)))
            if h[0]: P.append(tuple(h[0]+Vector((math.cos(a),math.sin(a),0))*.012))
        tube(P,.022,bl,closed=True,n=8)
        # scar
        sc=mat('scar',(.33,.10,.03),.5)
        tube([(x,F.y(x,z)-.008,z) for x,z in((-.40,.06),(-.34,-.02),(-.33,-.12),(-.27,-.2))],[.008,.018,.018,.006],sc)
        for x,z in((-.38,.03),(-.335,-.05),(-.31,-.14)): tube([(x-.05,F.y(x-.05,z-.015)-.008,z-.015),(x+.05,F.y(x+.05,z+.015)-.008,z+.015)],.011,sc,sub=1)
        # hat
        hx,hz=cen(.86); hz=.98; hx=.12
        fe=mat('felt',(.012,.009,.012),.8,sheen=.12); rb=mat('rib',(.45,.01,.03),.4)
        def brim(p,t):
            r=1.12*math.sin(math.pi*t)**.35 if 0<t<1 else 0; zz=(t-.5)*.08; return np.c_[r*np.cos(p),r*.95*np.sin(p),zz+.13*(r/1.12)**4*abs(np.cos(p))**2]
        def crown(p,t):
            r=.60*(1-.12*t) if t<.93 else .53*math.sqrt(max(0,1-((t-.93)/.07)**2)); return np.c_[r*np.cos(p),r*np.sin(p),np.full_like(p,.62*t)]
        def rib(p,t): r=.612*(math.sin(math.pi*t)**.1 if 0<t<1 else 0); return np.c_[r*np.cos(p),r*np.sin(p),np.full_like(p,.03+.13*t)]
        for g,mm in((brim,fe),(crown,fe),(rib,rb)):
            vv,ff=lathe(g,80,60); o=mesh('hat',vv,ff,mm); o.location=(hx,0,hz); o.rotation_euler=(D(6),D(7),0)
        # cape
        vv=[];ff=[];A=100;Bn=26; cp=mat('cape',(.010,.007,.012),.7,sheen=.12); rl=mat('capein',(.42,.008,.025),.5,sheen=.5)
        for i in range(Bn):
            t=i/(Bn-1)
            for j in range(A):
                a=math.pi*(-.25+1.5*j/(A-1)); r=.70+.42*t+.05*math.sin(a*13)*t; vv.append((r*math.cos(a)*1.02,r*.9*math.sin(a),-.62-1.4*t))
        for i in range(Bn-1):
            for j in range(A-1): k=i*A+j; ff.append((k,k+1,k+A+1,k+A))
        o=mesh('cape',vv,ff,cp); q=o.modifiers.new('s','SOLIDIFY'); q.thickness=.04
        tube([vv[j] for j in range(0,A,3)],.05,rl,sub=2)
        if pose=='point':
            tube([(-.5,-.3,-.75),(-.86,-.8,-.95),(-.80,-1.3,-.62)],.065,ar); hand((-.80,-1.36,-.55),(-.75,-.4,.5),ar,mode='point',side=1,s=1.15)
            tube([(.5,-.3,-.75),(.95,-.45,-.95),(.62,-.7,-1.2)],.065,ar)
    else:
        by=F.y(.0,-.72)-.05
        for q in(-1,1):
            v2,f2=lathe(lambda p,t:np.c_[np.full_like(p,q*.3*t),(.02+.05*t)*np.cos(p)*(1 if t<1 else 0),(.045+.11*t**.8)*np.sin(p)*(1 if 0<t<1 else 0)],30,20); o=mesh('bow',v2,f2,bl); o.location=(.02,by,-.72)
        ell((.02,by-.03,-.72),(.06,.06,.065),bl)
        wh=mat('wh',(.9,.9,.92),.5)
        # shirt/jacket lower
        def jk(p,t):
            tt=.02+.36*(1-t); x,z=cen(tt); r=.69*max(0,1-abs((tt-.5)/.5)**3.2)**.55+.02*math.sin(math.pi*t); return np.c_[x+r*np.cos(p),r*np.sin(p),np.full_like(p,z-.13)]
        vv,ff=lathe(jk,600,300); cc=np.tile(np.array([.014,.016,.03]),(len(vv),1)); wv=.27*np.clip((vv[:,2]+1.45)/.75,0,1); kk=(abs(vv[:,0]-.02)<wv)&(vv[:,1]<0); cc[kk]=.85
        mesh('jk',vv,ff,mat('jk',(1,1,1),.55,attr='col',sheen=.08),cols=cc)
        if pose=='hands':
            for q in(-1,1): tube([(q*.52,-.3,-.85),(q*.95,-.6,-1.0),(q*.86,-.95,-.55)],.065,ar); hand((q*.85,-1.0,-.46),(q*.3,0,1),ar,side=-q)
        # moustache objects
        F.mous=[]; mm=mat('mst',(.05,.018,.008),.45,sheen=.5,coat=.2)
        pre=set(bpy.context.scene.objects)
        for q in(-1,1):
            P=[(f['cx']+q*a,F.y(f['cx']+q*a,z)-.05,z) for a,z in((.01,.02),(.14,.0),(.27,-.03),(.36,.03),(.38,.11))]; tube(P,[.055,.07,.05,.025,.008],mm)
        F.mous=[o for o in bpy.context.scene.objects if o not in pre]
    return F

def lemon(pose):
    f=dict(cx=0,ez=.26,ex=.31,re=.265,mz=-.30,mw=.30,lip=.036,iris=(.30,.12,.42),lash=1,bw=.032)
    def fn(p,t):
        z=-1.2+2.4*t; q=abs(2*t-1); r=.98*math.sqrt(max(0,1-(q/.93)**2.3)) if q<.93 else 0
        nub=.24*math.sqrt(max(0,1-((q-.75)/.25)**2)) if q>.75 else 0
        r=(r**4+nub**4)**.25; return np.c_[r*np.cos(p),r*.9*np.sin(p),np.full_like(p,z)]
    v,fc=lathe(fn,260,220); col=np.tile(np.array([.96,.74,.008]),(len(v),1)); k=np.clip((abs(v[:,2])-.95)/.25,0,1)[:,None]; col=col*(1-k*.5)+np.array([.45,.6,.05])*k*.5
    blushcol(col,v,f,0,(.95,.36,.16),.55)
    m=mat('lm',(1,1,1),.35,sss=.2,sr=(1,.6,.1),attr='col',coat=.4,bump=.35); b=mesh('body',v,fc,m,cols=col)
    F=Face(b,f); commons(F,m,mat('l2',(.86,.62,.04),.4,sss=.2),mat('lid',(.36,.10,.50),.3,coat=.6),mat('lip',(.45,.01,.12),.18,coat=1),(.10,.04,.02))
    ell((0,F.y(0,-.02)-.03,-.02),(.07,.09,.07),F.mskin2)
    pe=mat('pearl',(.95,.90,.86),.12,coat=1); pu=mat('pur',(.20,.03,.30),.6,sheen=.8); gd=mat('gd',(.95,.62,.2),.2,metal=1)
    for i in range(34):
        a=2*math.pi*i/34; h=F.bvh.ray_cast(Vector((6*math.cos(a),6*math.sin(a),-.74+.08*math.sin(a))),Vector((-math.cos(a),-math.sin(a),0)))
        if h[0]: ell(h[0]+Vector((math.cos(a),math.sin(a),0))*.04,(.072,)*3,pe,n=18)
    for q in(-1,1): ell((q*1.0,-.12,.0),(.045,)*3,gd,n=16); ell((q*1.03,-.14,-.15),(.095,.095,.12),pe,n=24)
    # hat
    vv,ff=lathe(lambda p,t:np.c_[.66*math.sin(math.pi*t)**.4*np.cos(p) if 0<t<1 else 0*p,.6*math.sin(math.pi*t)**.4*np.sin(p) if 0<t<1 else 0*p,np.full_like(p,(t-.5)*.1)],80,30); o=mesh('h',vv,ff,pu); o.location=(.22,-.12,1.0); o.rotation_euler=(D(14),D(17),0)
    ell((.26,-.1,1.12),(.34,.32,.22),pu,rot=(D(14),D(17),0))
    ro=mat('ro',(.75,.03,.2),.5,sss=.2)
    for i in range(14): a=i*2.4; r=.02*i**.8; ell((.08+r*math.cos(a),-.46-.03*(1-i/14),1.1+r*math.sin(a)),(.05,.035,.05),ro,n=12)
    fe=mat('fe',(.55,.2,.7),.7,sheen=1)
    for k,(dx,dz) in enumerate(((.55,.9),(.8,.65),(.3,1.0))): leaf((.4,-.05,1.15),(dx,.05,dz),.75,.11,fe,droop=.5)
    ar=mat('arm',(.88,.62,.04),.4,sss=.2)
    if pose=='shock':
        tube([(.85,-.2,-.35),(1.12,-.55,-.7),(.62,-1.1,-.58)],.055,ar); hand((.58,-1.15,-.52),(-.6,0,.9),ar,side=1)
        tube([(-.85,-.2,-.35),(-1.12,-.5,-.6),(-1.04,-.85,-.2)],.055,ar); hand((-1.0,-.88,-.1),(.25,0,1),ar,side=1)
    else:
        for q in(-1,1): tube([(q*.85,-.2,-.35),(q*1.1,-.5,-.85),(q*.35,-1.0,-1.0)],.055,ar); hand((q*.25,-1.03,-1.0),(-q,0,.1),ar,side=q)
    return F

def pine(pose):
    f=dict(cx=0,ez=.22,ex=.29,re=.25,mz=-.30,mw=.27,lip=.028,iris=(.10,.25,.45),bw=.055)
    def fn(p,t):
        z=-1.45+2.45*t; q=abs(2*t-1); r=.88*max(0,1-q**2.8)**.5; return np.c_[r*np.cos(p),r*.92*np.sin(p),np.full_like(p,z)]
    v,fc=lathe(fn,360,300); a=np.arctan2(v[:,1],v[:,0]); z=v[:,2]
    u1=(a*8/(2*np.pi)+z*2.3)%1; u2=(a*8/(2*np.pi)-z*2.3)%1
    e=np.minimum(np.minimum(u1,1-u1),np.minimum(u2,1-u2))*2; cen=np.clip(e,0,1)
    fm=np.ones(len(v)); fr=v[:,1]<0
    d=np.minimum(((v[:,0])/.62)**2+((z-.22)/.36)**2,((v[:,0])/.40)**2+((z+.28)/.33)**2); fm=np.where(fr,np.clip((d-.85)/.5,0,1),1)
    n=np.c_[v[:,0],v[:,1],v[:,2]*.3]; n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-6
    h=(1-(1-cen)**3)*.10+np.exp(-((1-cen)/.12)**2)*.05
    col=np.array([.42,.17,.02])*(1-cen[:,None]**.6)+np.array([.92,.46,.05])*cen[:,None]**.6
    tip=np.exp(-((1-cen)/.1)**2)[:,None]; col=col*(1-tip*.6)+np.array([.35,.2,.05])*tip*.6
    sk=np.array([.93,.55,.10]); col=col*fm[:,None]+sk*(1-fm[:,None])
    blushcol(col,v,f,0,(.95,.3,.1),.45,.14)
    v=v+n*(h*fm+.055*(1-fm))[:,None]
    m=mat('pn',(1,1,1),.42,sss=.15,sr=(1,.5,.1),attr='col',coat=.25); b=mesh('body',v,fc,m,cols=col)
    g=mat('leaf',(.07,.30,.09),.4,sss=.1,coat=.3); random.seed(2)
    for ring,(n_,el,L) in enumerate(((11,.25,.62),(10,.75,.85),(8,1.6,1.0),(5,4,1.1))):
        for i in range(n_): aa=2*math.pi*i/n_+ring*.4; leaf((.16*math.cos(aa),.16*math.sin(aa),.92),(math.cos(aa),math.sin(aa),el),L*random.uniform(.9,1.1),.11,g,droop=.35)
    F=Face(b,f); commons(F,m,mat('l2',(.86,.46,.07),.45,sss=.2),mat('lid',(.80,.38,.05),.45,sss=.2),mat('lip',(.5,.17,.05),.4),(.75,.72,.68))
    ell((0,F.y(0,-.04)-.03,-.04),(.10,.10,.085),F.mskin2)
    gd=mat('gd',(.95,.62,.2),.18,metal=1)
    for q in(-1,1):
        yy=F.y(q*f['ex'],f['ez'])-.24; tube([(q*(f['ex']+.015)+.285*math.cos(a),yy+.05*abs(math.cos(a)),f['ez']-.02+.285*math.sin(a)) for a in np.linspace(0,2*np.pi,48,endpoint=False)],.017,gd,closed=True,n=10)
    tube([(-.03,F.y(0,.2)-.2,.24),(0,F.y(0,.2)-.22,.27),(.03,F.y(0,.2)-.2,.24)],.015,gd)
    ar=mat('arm',(.80,.38,.05),.45,sss=.1)
    if pose=='book':
        bk=mat('bk',(.32,.03,.05),.4); pg=mat('pg',(.93,.88,.75),.7)
        for q in(-1,1):
            tube([(q*.8,-.2,-.6),(q*1.1,-.6,-1.1),(q*.62,-1.25,-1.18)],.06,ar)
            bpy.ops.mesh.primitive_cube_add(size=1,location=(q*.27,-1.3,-1.08)); o=bpy.context.object; o.scale=(.52,.05,.55); o.rotation_euler=(D(-38),0,D(-q*16)); o.data.materials.append(bk)
            hand((q*.55,-1.38,-1.2),(-q*.4,0,1),ar,side=-q)
    else:
        for q in(-1,1): tube([(q*.8,-.2,-.6),(q*1.15,-.5,-.75),(q*1.04,-.85,-.35)],.06,ar); hand((q*1.0,-.9,-.25),(-q*.2,0,1),ar,side=-q)
    return F

V=dict(X=(.85,.0,0),A=(.95,.62,.0),E=(1.05,.34,.02),O=(.55,.55,0),W=(1.05,1.0,0))
def ms(sm): return {k:(w,h,s+sm*(1 if h<.5 else .6)) for k,(w,h,s) in V.items()}
N=dict(lid=38,blink=0,gaze=(0,0),brow=(0,0,0))
def e(**k): d=dict(N); d.update(k); return d
ST={
 'pine_talk':(lambda:pine('book'),e(lid=46,brow=(.03,-.02,0)),ms(-.03),{'L':(-.5,-.1)}),
 'pine_shock':(lambda:pine('shock'),e(lid=74,low=66,brow=(.08,.0,.12),pupil=.65),{'X':(.6,.9,0)},{}),
 'groom':(lambda:banana(0,'hands'),e(lid=62,brow=(.10,-.09,.02),roll=10,pupil=.8),ms(-.06),{'L':(-.8,0),'R':(.8,0)}),
 'twin':(lambda:banana(1,'point'),e(lid=36,brow=(-.11,.05,-.03),roll=-14),ms(-.10),{}),
 'lemon':(lambda:lemon('proud'),e(lid=26,brow=(-.03,.10,.03),roll=-6),{'X':(.8,.0,-.10)},{'L':(-.8,0)}),
 'lemon_shock':(lambda:lemon('shock'),e(lid=70,low=62,brow=(.05,.02,.10),pupil=.7),ms(-.08),{}),
 'straw_happy':(lambda:strawberry('bouquet'),e(lid=50,brow=(.03,-.02,.03)),{'X':(1.0,.0,.22)},{}),
 'straw_shock':(lambda:strawberry('shock'),e(lid=74,low=66,brow=(.09,.0,.10),pupil=.65),{'X':(.7,.95,0),'A':(.85,.6,0),'O':(.55,.55,0)},{}),
 'straw_sad':(lambda:strawberry('belly'),e(lid=46,brow=(.13,-.09,.02),roll=14),ms(-.12),{'L':(0,-.8)}),
}
def render(s,path,border=None):
    r=s.render; r.use_border=bool(border); r.use_crop_to_border=False
    if border: r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=border
    r.filepath=path; t=time.time(); bpy.ops.render.render(write_still=True); print('##',path,round(time.time()-t,1),flush=True)
def box(s,x0,x1,z0,z1,y=-.9):
    from bpy_extras.object_utils import world_to_camera_view as w
    a=w(s,s.camera,Vector((x0,y,z0)));b=w(s,s.camera,Vector((x1,y,z1))); return (max(0,a.x),min(1,b.x),max(0,a.y),min(1,b.y))
if __name__=='__main__':
    args=sys.argv[1:]; draft='-d' in args; names=[a for a in args if a!='-d'] or list(ST)
    for n in names:
        s=reset()
        mk,E,Ms,gz=ST[n]; F=mk(); f=F.f; meta={}
        if draft: s.render.resolution_percentage=40; s.cycles.samples=24
        first=True
        mous=getattr(F,'mous',[])
        for o in mous: o.hide_render=True
        bm=box(s,f['cx']-f['mw']*1.45,f['cx']+f['mw']*1.45,f['mz']-f['mw']*1.05,f['mz']+f['mw']*.72)
        be=box(s,f['cx']-f['ex']-f['re']*1.75,f['cx']+f['ex']+f['re']*1.75,f['ez']-f['re']*1.25,f['ez']+f['re']*2.6)
        keys=[('X',E,Ms['X'],None)]
        if draft: keys=[(k,E,Ms[k],None) for k in Ms if k in 'AW'][:1] or keys
        if not draft:
            keys+=[(k,E,Ms[k],bm) for k in Ms if k!='X']+[('blink',dict(E,blink=1),Ms['X'],be),('half',dict(E,blink=.5),Ms['X'],be)]+[('g'+k,dict(E,gaze=g),Ms['X'],be) for k,g in gz.items()]
        for k,EE,M,b in keys:
            F.parts(EE,M); render(s,f'{OUT}{n}_{k}.png',b); F.clear()
        if mous:
            for o in s.objects:
                if o.type=='MESH': o.hide_render=True
            for o in mous: o.hide_render=False
            render(s,f'{OUT}{n}_mous.png',box(s,-.5,.55,-.2,.25))
        json.dump(dict(bm=bm,be=be),open(f'{OUT}{n}.json','w'))
