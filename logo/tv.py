import sys; D_='-d' in sys.argv; sys.argv=['x']; exec(open('/home/claude/s/chars3.py').read().split("S3={")[0])
def tv():
    f=dict(cx=-.0,ez=.16,ex=.36,re=.33,mz=-.40,mw=.36,lip=.04,iris=(.05,.45,.50),bw=.075)
    v,fc=lathe(sbox(1.32,.72,-1.02,.92,4.2,8),460,380); col=np.tile(np.array([.02,.42,.42]),(len(v),1))
    q=(np.abs(v[:,0])/1.10)**5+(np.abs(v[:,2]+.05)/.80)**5; fr=v[:,1]<0
    k=(np.clip((1.12-q)/.05,0,1)*fr)[:,None]; col=col*(1-k)+np.array([.95,.86,.66])*k
    k=(np.clip((.80-q)/.04,0,1)*fr)[:,None]; g=np.clip((v[:,2]+.9)/1.7,0,1)[:,None]; col=col*(1-k)+(np.array([1.0,.30,.01])*(1-g)+np.array([1.0,.60,.01])*g)*k
    blushcol(col,v,f,0,(1,.16,.16),.75,.2)
    m=mat('tv',(1,1,1),.2,sss=.08,attr='col',coat=.7); b=mesh('body',v,fc,m,cols=col); F=Face(b,f)
    commons(F,m,mat('l2',(.98,.48,.06),.3,coat=.4),mat('lid',(.93,.38,.04),.3,coat=.4),mat('lip',(.62,.02,.10),.18,coat=1),(.05,.015,.03))
    gd=mat('gd',(.97,.66,.22),.16,metal=1); rd=mat('ba',(.92,.03,.16),.15,coat=1)
    for q,x,z in((-1,-.62,1.72),(1,.66,1.66)): tube([(q*.06,0,.88),(x,0,z)],[.045,.03],gd,sub=1); ell((x,0,z),(.12,)*3,rd,n=30)
    ell((0,0,.90),(.24,.2,.13),mat('bs',(.015,.28,.30),.3,coat=.5))
    for q in(-1,1): tube([(q*.72,-.1,-.95),(q*.92,-.1,-1.32)],[.10,.06],gd,sub=1)
    return F
s=reset(); s.render.resolution_x=s.render.resolution_y=1600; s.cycles.samples=16 if D_ else 48
if D_: s.render.resolution_percentage=35
c=s.camera; c.data.sensor_fit='VERTICAL'; c.data.lens=112; c.location=(0,-11.5,.35); c.rotation_euler=(D(89),0,0)
F=tv(); f=F.f; F.parts(e(lid=66,low=50,brow=(.17,-.13,.02),roll=12,gaze=(.25,.45),pupil=1.05),(.95,.72,-.16))
# llagrima 3D
tm=mat('tear',(.35,.75,1),.03,sss=.3,coat=1); x,z=f['ex']+.30,-.40; y=F.y(x,z)-.07
def dr(p,t):
    r=.165*(math.sqrt(max(0,1-(1-t/.36)**2)) if t<.36 else math.cos((t-.36)/.64*math.pi/2)**1.25); return np.c_[r*np.cos(p),r*.7*np.sin(p),np.full_like(p,-.17+.52*t)]
v,fc=lathe(dr,60,50); o=mesh('tear',v,fc,tm); o.location=(x,y,z); ell((x-.06,y-.115,z-.04),(.028,.015,.045),F.mgl,n=16)
render(s,'/home/claude/logo/tv.png')
# teló
s=reset()
for o in list(s.objects):
    if o.type=='LIGHT': bpy.data.objects.remove(o)
s.render.film_transparent=False; s.render.resolution_x,s.render.resolution_y=2560,1440; s.render.resolution_percentage=25 if D_ else 60; s.cycles.samples=16 if D_ else 32
X=np.linspace(-9,9,1400); Z=np.linspace(-5,5,40); vv=[];ff=[]
for z in Z:
    y=.28*np.sin(X*5.2+.25*np.sin(X*1.7+z*.25))+.10*np.sin(X*11+z*.2); vv.append(np.c_[X,y,np.full_like(X,z)])
n=len(X); vv=np.concatenate(vv); i=(np.arange(39)[:,None]*n+np.arange(n-1)).ravel(); ff=[(a,a+1,a+n+1,a+n) for a in i.tolist()]
mesh('cur',vv,ff,mat('cu',(.33,.004,.075),.6,sheen=.12))
def L(loc,size,en,col,tgt):
    l=bpy.data.lights.new('a','AREA'); l.energy=en; l.size=size; l.color=col; o=bpy.data.objects.new('a',l); s.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
L((-2,-6,5),2.5,520,(1,.6,.45),(0,0,0)); L((5,-3,-2),3,160,(.6,.25,1),(1,0,0)); s.world.node_tree.nodes['Background'].inputs[1].default_value=.18
s.camera.data.sensor_fit='HORIZONTAL'; s.camera.data.lens=42
render(s,'/home/claude/logo/curtain.png')
