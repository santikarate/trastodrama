import sys,os
ARGV0=sys.argv[:]; sys.argv=['x']
_src=open('/tmp/trastodrama/motor/personajes/solts.py').read().split("HD={")[0]; exec(_src)
sys.argv=ARGV0
def arms(*a,**k): pass
# --- la cara partida en ojos y boca, para poder combinarlas por fotograma
_p=open('/home/claude/s/chars.py').read(); _p=_p[_p.index('    def parts(s,E,M):'):_p.index('    def clear(s):')]
_oj,_bo=_p.split('        # mouth\n'); _h='        f=s.f; made=[]; before=set(bpy.context.scene.objects)\n        re=f[\'re\']\n'
_ns=globals(); exec('def _ojos(s,E):\n'+'\n'.join(l[4:] for l in _oj.split('\n')[1:])+'\n    s.new=[o for o in bpy.context.scene.objects if o not in before]\n',_ns)
exec('def _boca(s,M):\n'+'\n'.join(l[4:] for l in (_h+_bo).split('\n')),_ns)
def grupo(objs,par,name='g'):
    for o in objs: o.parent=par
def vacio(n='v'):
    o=bpy.data.objects.new(n,None); bpy.context.scene.collection.objects.link(o); return o
class Actor:
    """Personaje con cuerpo: gestos {nombre:(E,sm)}; visemas cocidos en mallas propias."""
    def __init__(s,mk,gestos,col,ro=.4,pie=(.05,.05,.06),rb=.085,hm=None,mano=1.35):
        sc=bpy.context.scene; b0=set(sc.objects); F=mk(); s.F=F; s.base=[o for o in sc.objects if o not in b0 and o!=F.b]; s.r=vacio('actor'); s.oj={};s.bo={};s.eyes={}
        for g,(E,sm) in gestos.items():
            for bl in(0,1):
                _ojos(F,dict(E,blink=bl)); s.oj[g,bl]=F.new; s.eyes[g,bl]=[(o,o.rotation_euler.copy()) for o in F.new if o.name.startswith('eye')]
            for v,M in ms(sm).items():
                k=(round(sm,2),v)
                if k in s.bo: continue
                _boca(F,M); dg=bpy.context.evaluated_depsgraph_get(); dg.update(); me=bpy.data.meshes.new_from_object(F.b.evaluated_get(dg)); o=bpy.data.objects.new('bc',me); sc.collection.objects.link(o)
                n=[]
                for q in F.new:
                    if q.name.startswith('cut'): continue
                    n.append(q)
                for m in list(F.b.modifiers):
                    if m.type=='BOOLEAN': F.b.modifiers.remove(m)
                for q in F.new:
                    if q not in n: bpy.data.objects.remove(q,do_unlink=True)
                s.bo[k]=n+[o]
        s.g=gestos; F.b.hide_render=True; s.all=set(o for L in list(s.oj.values())+list(s.bo.values()) for o in L)
        for o in list(s.all)+s.base+[F.b]:
            if o.parent is None: o.parent=s.r
        s.am=mat('brazo',col,ro,sss=.1,coat=.3); s.hm=hm or s.am; s.pm=mat('pie',pie,.35,coat=.5); s.rb=rb; s.tmp=[]; s.h=[]
        for sd in(-1,1):
            b1=set(sc.objects); hand((0,0,0),(0,0,1),s.hm,s=mano,side=-sd); g=vacio('mano'); grupo([o for o in sc.objects if o not in b1 and o!=g],g); s.h.append(g)
        s.z=[]
        for sd in(-1,1):
            b1=set(sc.objects); ell((0,-.12,-.02),(.20,.32,.15),s.pm,n=24); g=vacio('zap'); grupo([o for o in sc.objects if o not in b1 and o!=g],g); s.z.append(g)
    def cara(s,g,v='X',blink=0,gaze=(0,0)):
        on=set(s.oj[g,blink])|set(s.bo[round(s.g[g][1],2),v])
        for o in s.all: o.hide_render=o not in on
        for o,r in s.eyes[g,blink]: o.rotation_euler=(D(-gaze[1]*24),0,r.z+D(gaze[0]*24))
    def cuerpo(s,loc,rot=(0,0,0),sq=1.,esc=1.):
        s.r.location=loc; s.r.rotation_euler=[D(a) for a in rot]; q=esc/sq**.5; s.r.scale=(q,q,esc*sq); bpy.context.view_layer.update(); s.M=s.r.matrix_world.copy()
    def limpia(s):
        for o in s.tmp:
            me=o.data; bpy.data.objects.remove(o,do_unlink=True)
            if me: bpy.data.meshes.remove(me)
        s.tmp=[]
    def miembro(s,a,b,codo,m,r,n=12):
        """a local al cuerpo; b mundo; codo = desvio del punto medio"""
        A=np.array(s.M@Vector(a)); B=np.array(b,float); C=(A+B)/2+np.array(codo,float); b0=set(bpy.context.scene.objects); tube([A,(A*.45+C*.65-(A+B)*.05),C*.9+B*.1,B],r,m,n=n,sub=5); s.tmp+=[o for o in bpy.context.scene.objects if o not in b0]; return A,C,B
    def brazo(s,sd,hombro,mano,codo=(0,0,0),dir=None,giro=0):
        A,C,B=s.miembro(hombro,mano,codo,s.am,s.rb); d=Vector(dir) if dir is not None else Vector(B-C); g=s.h[(sd+1)//2]; g.location=mano; g.rotation_euler=(d.to_track_quat('Z','Y')@Matrix.Rotation(D(giro),4,'Z').to_quaternion()).to_euler()
    def pierna(s,sd,cad,pie,rod=(0,-.1,0),rot=(0,0,0)):
        s.miembro(cad,pie,rod,s.am,s.rb*1.05); g=s.z[(sd+1)//2]; g.location=pie; g.rotation_euler=[D(a) for a in rot]
def caja3(c,sz,m,bv=.04):
    bpy.ops.mesh.primitive_cube_add(size=1,location=c); o=bpy.context.object; o.scale=sz; bpy.ops.object.transform_apply(location=False,rotation=False,scale=True); o.data.materials.append(m)
    if bv: q=o.modifiers.new('b','BEVEL'); q.width=bv; q.segments=3
    return o
def harina():
    f=dict(cx=0,ez=.10,ex=.36,re=.27,mz=-.42,mw=.30,lip=.045,iris=(.45,.22,.06),lash=1,bw=.045)
    def fn(a,t): q=sbox(1.10,.70,-1.55,1.25,4.5,9)(a,t).copy(); z=q[:,2]; k=1-.26*np.clip((z-.55)/.6,0,1)**1.5; q[:,0]*=k*(1+.018*np.sin(z*9)); q[:,1]*=k*(1+.03*np.sin(z*7+2)); return q
    def pinta(v,c): k=front(v,-.9,.9,-1.36,-.92,.02); return c*(1-k)+np.array([.70,.10,.08])*k
    F=cuerpo(fn,f,(.84,.72,.52),(.90,.80,.62),320,280,.75,coat=0,sss=.05,pinta=pinta,lid=(.62,.30,.45),l2=(.80,.68,.50),lip=(.80,.05,.10),brow=(.25,.12,.06)); txt('HARINA',(0,F.y(0,-1.14)-.02,-1.23),.40,mat('w',(1,1,1),.5)); ell((0,F.y(0,-.14)-.02,-.14),(.07,.07,.06),F.mskin2)
    return F
def cocina():
    m=lambda n,c,r=.4,**k: mat(n,c,r,**k)
    caja3((0,3.4,-.22),(22,7.2,.44),m('enc',(.62,.36,.17),.3,coat=.5),.10)
    pu=m('pu',(.16,.42,.46),.4,coat=.3); pu2=m('pu2',(.20,.50,.54),.35,coat=.4); tir=m('tir',(.9,.66,.25),.25,metal=.8)
    caja3((0,3.7,-7.2),(22,6.2,13.6),pu,.02)
    for i in range(-2,3):
        x=i*4.3; caja3((x,.55,-1.9),(3.9,.22,2.3),pu2,.10); caja3((x,.55,-7.9),(3.9,.22,9.0),pu2,.10); caja3((x,.30,-1.9),(1.3,.22,.16),tir,.06); caja3((x+1.5,.30,-5.0),(.16,.22,1.3),tir,.06)
    w1=m('w1',(.93,.84,.70),.3,coat=.5); w2=m('w2',(.90,.60,.42),.3,coat=.5)
    for i in range(-6,7):
        for j in range(0,11): caja3((i*1.75,7.1,1.0+j*1.75),(1.68,.2,1.68),w1 if (i+j)%2 else w2,.05)
    ma=m('ma',(.45,.24,.10),.45); caja3((0,6.5,6.3),(15,1.2,.25),ma,.05); rg=np.random.default_rng(2)
    for i,x in enumerate(np.linspace(-6,6,9)): ell((x,6.4,7.0),(.45,.45,.62),m('bt%d'%i,tuple(rg.uniform(.15,.85,3)),.2,coat=.8),n=24); caja3((x,6.4,7.62),(.6,.6,.16),ma,.05)
    # suelo de baldosas
    s1=m('s1',(.80,.76,.70),.25,coat=.6); s2=m('s2',(.30,.40,.42),.25,coat=.6)
    for i in range(-5,6):
        for j in range(-7,2): caja3((i*2.6,j*2.6,-14.1),(2.56,2.56,.2),s1 if (i+j)%2 else s2,.04)
    # utensilios en la encimera
    bo=m('bo',(.80,.16,.12),.25,coat=.9); o=ell((-3.9,3.6,.85),(1.2,1.2,.95),bo); tb=m('tb',(.72,.48,.25),.5); caja3((4.0,3.9,1.2),(2.0,.25,2.6),tb,.12)
    v,fc=lathe(lambda p,t:np.c_[(.42+.10*math.sin(t*3))*min(1,8*t,8*(1-t))**.5*np.cos(p),(.42+.10*math.sin(t*3))*min(1,8*t,8*(1-t))**.5*np.sin(p),np.full_like(p,2.6*t)],40,30); q=mesh('bote',v,fc,m('ace',(.55,.60,.10),.1,coat=1)); q.location=(2.3,5.0,0)
def luces(s):
    for o in list(bpy.data.objects):
        if o.type=='LIGHT': bpy.data.objects.remove(o,do_unlink=True)
    def area(loc,size,e,col,tgt):
        l=bpy.data.lights.new('a','AREA'); l.energy=e; l.size=size; l.color=col; o=bpy.data.objects.new('a',l); s.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    area((-7,-9,8),4.5,2600,(1,.86,.68),(0,0,-1)); area((7,1,7),3,1100,(1,.60,.36),(0,.5,0)); area((-7,-4,-5),4,700,(.55,.66,1),(0,-1,-4)); area((5,-9,-8),5,1100,(1,.82,.66),(0,-3,-12)); area((0,4,9),5,700,(1,.9,.75),(0,6,2))
    b=s.world.node_tree.nodes.get('Background'); b.inputs[0].default_value=(.60,.55,.70,1); b.inputs[1].default_value=.45
def camara(s,loc,mira,lens=50,roll=0):
    c=s.camera; c.data.lens=lens; c.location=loc; q=(Vector(mira)-Vector(loc)).to_track_quat('-Z','Y'); c.rotation_euler=(q@Matrix.Rotation(D(roll),4,'Z').to_quaternion()).to_euler()
def prepara(w=720,h=1280,sm=16,th=0):
    s=reset(); s.render.film_transparent=False; s.render.resolution_x=w; s.render.resolution_y=h; c=s.cycles; c.samples=sm; c.max_bounces=4; c.diffuse_bounces=2; c.glossy_bounces=2; c.adaptive_threshold=.06; c.caustics_reflective=c.caustics_refractive=False
    if th: s.render.threads_mode='FIXED'; s.render.threads=th
    s.render.image_settings.file_format='JPEG'; s.render.image_settings.color_mode='RGB'; s.render.image_settings.quality=95; s.view_settings.exposure=.35; luces(s); cocina(); return s
