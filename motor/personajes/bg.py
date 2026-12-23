import sys; sys.argv=['x']; exec(open('/home/claude/v/chars.py').read().split("if __name__")[0])
def base(cam,tgt,lens,fd,fst):
    s=reset(); s.render.film_transparent=False; s.render.resolution_x=1240; s.render.resolution_y=2204
    for o in list(s.objects):
        if o.type=='LIGHT': bpy.data.objects.remove(o)
    c=s.camera; c.location=cam; c.rotation_euler=(Vector(tgt)-Vector(cam)).to_track_quat('-Z','Y').to_euler(); c.data.lens=lens
    c.data.dof.use_dof=True; c.data.dof.focus_distance=fd; c.data.dof.aperture_fstop=fst
    mats(); return s
def mats():
    global wall,trim,fl,gold,fc,gr
    wall=mat('w',(.55,.27,.22),.7); trim=mat('t',(.85,.62,.42),.45); fl=mat('f',(.35,.12,.08),.18,coat=.6); gold=mat('g',(.95,.6,.2),.25,metal=1)
    fc=[mat('a',(.95,.45,.55),.6,sss=.2),mat('b',(.98,.88,.85),.6,sss=.2),mat('c',(.8,.1,.25),.6,sss=.2)]; gr=mat('gr',(.08,.27,.08),.5)
def L(loc,size,e,col,tgt):
    l=bpy.data.lights.new('a','AREA'); l.energy=e; l.size=size; l.color=col; o=bpy.data.objects.new('a',l); bpy.context.scene.collection.objects.link(o); o.location=loc
    o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
def box3(c,s,m,bev=.03):
    bpy.ops.mesh.primitive_cube_add(size=1,location=c); o=bpy.context.object; o.scale=s; bpy.ops.object.transform_apply(location=False,scale=True); o.data.materials.append(m)
    b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=3; return o
def archpts(cx,z0,z1,hw,n=30): return [(cx-hw,z0),(cx-hw,z1)]+[(cx-hw*math.cos(a),z1+hw*math.sin(a)) for a in np.linspace(0,math.pi,n)][1:-1]+[(cx+hw,z1),(cx+hw,z0)]
def archfill(cx,z0,z1,hw,y,m):
    p=archpts(cx,z0,z1,hw); return mesh('af',[(x,y,z) for x,z in p],[tuple(range(len(p)))],m,smooth=False)
_v,_f=lathe(lambda p,t:np.c_[math.sin(math.pi*t)*np.cos(p),math.sin(math.pi*t)*np.sin(p),np.full_like(p,-math.cos(math.pi*t))],16,9)
def leafmesh(b,d,L,w):
    d=np.array(d,float);d/=np.linalg.norm(d);u=np.array([0,-1,0.3]);s=np.cross(d,u);s/=np.linalg.norm(s)+1e-6
    T=[(0,.1),(.12,.5),(.25,.8),(.5,1),(.75,.7),(.9,.35),(1,.05)]; v=[]
    for t,k in T: v+=[np.array(b)+d*L*t+s*w*k,np.array(b)+d*L*t-s*w*k]
    return np.array(v),[(2*i,2*i+1,2*i+3,2*i+2) for i in range(6)]
def flowers(P,n,sp,r,cols,g):
    B={}
    def put(k,v,f): b=B.setdefault(k,[[],[],0]); b[0].append(v); b[1]+=[tuple(x+b[2] for x in q) for q in f]; b[2]+=len(v)
    for i in range(n):
        q=P[random.randrange(len(P))]; c=np.array([q[k]+random.gauss(0,sp[k]) for k in range(3)]); m=random.randrange(len(cols)); rr=r*random.uniform(.6,1.2)
        put(m,_v*rr*.4+c+[0,-.05,0],_f); tl=random.uniform(-.4,.4)
        for ring,(R,S,dy) in enumerate(((.75,.5,0),(.42,.38,-.04))):
            for k in range(6): a=k*math.pi/3+i+ring*.5; put(m,_v*np.array([rr*S,rr*.28,rr*S])+c+np.array([rr*R*math.cos(a),dy+tl*rr*math.sin(a),rr*R*math.sin(a)]),_f)
        if i%2: a=random.uniform(0,6.28); put('g',*leafmesh(c,(math.cos(a),-.3,math.sin(a)),r*2.6,r*.55))
    for k,(v,f,_) in B.items(): mesh('fl',np.concatenate(v),f,g if k=='g' else cols[k])
which=os.environ['BG']; random.seed(1)
if which=='altar':
    s=base((0,-11.5,.6),(0,2,1.05),62,14,1.1)
    box3((0,6.5,3),(16,.4,12),wall,0.01); box3((0,0,-1.7),(16,14,.2),fl,0.01); red=mat('red',(.5,.015,.04),.9,sheen=.1); box3((0,0,-1.59),(2.3,13,.03),red,0.005)
    for x in(-3.6,-1.45,1.45,3.6):
        v,f=lathe(lambda p,t:np.c_[(.26+.02*np.cos(12*p))*np.cos(p)*(0<t<1),(.26+.02*np.cos(12*p))*np.sin(p)*(0<t<1),np.full_like(p,-1.6+6.6*t)],120,8); o=mesh('col',v,f,trim); o.location=(x,5.9,0)
        for z in(-1.5,4.9): box3((x,5.9,z),(.75,.75,.25),trim)
    for cx,c in((-2.5,(1,.45,.7)),(0,(1,.72,.3)),(2.5,(.5,.55,1))):
        hw=.72 if cx else 1.0; archfill(cx,.2,2.9 if cx else 3.4,hw,6.27,mat('win',c,emit=2.6))
        p=archpts(cx,.2,2.9 if cx else 3.4,hw); tube([(x,6.2,z) for x,z in p],.09,trim,closed=True)
        for k in(-.33,.33): tube([(cx+k*hw,6.22,.2),(cx+k*hw,6.22,(2.9 if cx else 3.4)+hw*.93)],.025,trim,sub=1)
        for z in np.arange(.8,3.6 if cx else 4,.6): 
            d=max(0,z-(2.9 if cx else 3.4)); q=math.sqrt(max(0,hw*hw-d*d)); tube([(cx-q,6.22,z),(cx+q,6.22,z)],.025,trim,sub=1)
    P=[(x,3,z) for x,z in archpts(0,-1.5,2.4,2.2,60)]; Q=[]
    for a,b in zip(P,P[1:]): Q+=[tuple(np.array(a)*(1-t)+np.array(b)*t) for t in np.linspace(0,1,max(2,int(np.hypot(a[0]-b[0],a[2]-b[2])/.1)))]
    flowers(Q,420,(.14,.14,.14),.14,fc,gr)
    L((-5,-4,6),3,900,(1,.75,.5),(0,3,0)); L((5,-2,5),3,500,(1,.55,.6),(0,5,1)); L((0,5,6),2,300,(1,.8,.5),(0,2,-1))
if which=='fg':
    s=base((0,-11.5,.25),(0,0,.25),85,9.5,2.2); s.render.film_transparent=True; s.render.resolution_y=1240
    s.camera.data.sensor_fit='HORIZONTAL'; s.camera.data.sensor_width=20
    flowers([(x,-2,.75+z+.06*math.sin(x*5)) for x in np.linspace(-1.4,1.4,60) for z in(0,-.1,-.2,-.3,-.4,-.5,-.6,-.7,-.8,-.9)],520,(.04,.10,.03),.12,fc,gr)
    L((-3,-6,4),2,400,(1,.86,.68),(0,-2,0)); L((3,2,3),2,500,(1,.6,.4),(0,-2,0))
s.world.node_tree.nodes['Background'].inputs[1].default_value=.3; s.cycles.samples=36
s.render.image_settings.color_mode='RGBA'
s.render.resolution_percentage=int(os.environ.get('RP','100'))
render(s,f'/home/claude/v/bg/{which}.png')
