import sys; _g=sys.argv[1:]; exec(open('/home/claude/e2/heads.py').read()); exec(open('/home/claude/s/chars3.py').read().split("def sbox")[1].join(["def sbox",""]).split("def sock")[0]) if 0 else None
src=open('/home/claude/s/chars3.py').read(); exec("def sbox"+src.split("def sbox")[1].split("def sock")[0])
draft='-d' in _g; OUT='/home/claude/e2/d2/' if draft else '/home/claude/e2/r2/'; _g=[x for x in _g if x!='-d']
def pt(x,z):
    from bpy_extras.object_utils import world_to_camera_view as w
    a=w(bpy.context.scene,bpy.context.scene.camera,Vector((x,0,z))); return [a.x*W,(1-a.y)*H]
def L2(prof,m,sy=.8,cols=None,n=200,nv=200,flut=0,fr=11):
    """prof: llista (z,r) de dalt a baix"""
    P=np.array(prof,float); t=np.linspace(0,1,len(P))
    from numpy import interp
    def fn(p,u):
        k=u*(len(P)-1); i=min(int(k),len(P)-2); f=k-i; f=f*f*(3-2*f) if 0 else f
        z=interp(u,t,P[:,0]); r=interp(u,t,P[:,1]); r=0 if u in(0,1) else r; q=1+flut*u*np.cos(p*fr)
        return np.c_[r*q*np.cos(p),r*sy*q*np.sin(p),np.full_like(p,z)]
    v,f=lathe(fn,n,nv); c=None
    if cols: c=cols(v)
    o=mesh('l2',v,f,m,cols=c); return o
def smooth(pts,k=60):
    P=np.array(pts,float); Q=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]); out=[]
    for i in range(1,len(Q)-2):
        for s in np.linspace(0,1,12,endpoint=False):
            a,b,c,d=Q[i-1:i+3]; out.append(.5*((2*b)+(-a+c)*s+(2*a-5*b+4*c-d)*s*s+(-a+3*b-3*c+d)*s**3))
    out.append(P[-1]); return out
def cloth(c,**k): return mat('cl',c,k.pop('rough',.75),sheen=k.pop('sheen',.15),bump=k.pop('bump',.12),**k)
TZ=1.45
def off(z): return z+TZ
# ---- torsos: coll a z=0, cintura -1.05, maluc -1.4
def torso(k):
    up=lambda P:[(off(z),r) for z,r in smooth(P)]
    if k=='lemon':
        d=cloth((.22,.03,.32),sheen=.5); L2(up([(.12,.38),(0,.52),(-.35,.56),(-.9,.40),(-1.3,.58),(-2.1,.86),(-2.55,.98)]),d,flut=.05,fr=14)
        gd=mat('gd',(.95,.62,.2),.2,metal=1); tube([(.415*math.cos(a),.34*math.sin(a),off(-.9)) for a in np.linspace(0,6.283,60,endpoint=False)],.045,gd,closed=True); ell((0,-.36,off(-.9)),(.10,.04,.10),mat('gm',(.6,.02,.15),.05,coat=1))
    if k=='straw':
        d=cloth((.93,.88,.88),sheen=.4); L2(up([(.12,.36),(0,.46),(-.35,.52),(-.75,.56),(-1.05,.60),(-1.4,.66),(-2.3,1.0),(-3.0,1.25)]),d,flut=.06,fr=16)
        b=ell((0,-.34,off(-.85)),(.44,.34,.42),d,n=60)
        sa=mat('sa',(.90,.35,.45),.35,sheen=.5); tube([(.55*math.cos(a),.45*math.sin(a)-.05*(math.sin(a)<0),off(-.46)) for a in np.linspace(0,6.283,60,endpoint=False)],.05,sa,closed=True)
        for q in(-1,1): tube([(0,-.52,off(-.46)),(q*.14,-.60,off(-.38)),(q*.20,-.58,off(-.50)),(q*.02,-.54,off(-.48))],.04,sa)
    if k in('placido','groom','twin'):
        c={'placido':(.85,.13,.05),'groom':(.013,.015,.03),'twin':(.030,.020,.022)}[k]
        def cc(v):
            a=np.tile(np.array(c),(len(v),1)); z=v[:,2]-TZ; x=abs(v[:,0]); f=v[:,1]<0
            if k=='groom': w=.30*np.clip((z+.95)/.95,0,1); q=(x<w)&f; a[q]=.86; q=(x<.018)&f&(z<-.3); a[q]=(.0,.0,.01)
            if k=='placido': q=(x<.35)&f&(z<-.62)&(z>-1.0); a[q]=np.array(c)*.72; q=(abs(z+.42)<.055); a[q]=(.95,.80,.55)
            if k=='twin': w=.20*np.clip((z+1.3)/1.3,0,1)+.02; q=(x<w)&f; a[q]=(.30,.02,.03)
            return a
        m=mat('ja',(1,1,1),.7,attr='col',sheen=.1,bump=.1)
        base=[(.16,.60),(0,.72),(-.3,.70),(-.75,.64),(-1.15,.64),(-1.38,.60)] if k!='twin' else [(.16,.60),(0,.73),(-.3,.71),(-.9,.64),(-1.3,.72),(-2.35,.92)]
        L2(up(base),m,cols=cc,n=500,nv=400)
        if k=='placido':
            hd=mat('hd',(.72,.10,.04),.9,bump=.15); tube([(.70*math.cos(a),.58*math.sin(a),off(.10)+.05*math.sin(a)) for a in np.linspace(0,6.283,60,endpoint=False)],.12,hd,closed=True)
            for q in(-1,1): tube([(q*.16,-.66,off(.0)),(q*.17,-.70,off(-.2)),(q*.15,-.68,off(-.36))],.018,mat('co',(.95,.9,.8),.8))
        if k=='groom':
            bl=mat('blk',(.35,.01,.03),.4,sheen=.3)
            for q in(-1,1):
                v2,f2=lathe(lambda p,t:np.c_[np.full_like(p,q*.27*t),(.02+.05*t)*np.cos(p)*(t<1),(.04+.10*t**.8)*np.sin(p)*(0<t<1)],30,20); o=mesh('bow',v2,f2,bl); o.location=(0,-.62,off(-.02))
            ell((0,-.65,off(-.02)),(.055,.055,.06),bl); ell((.42,-.52,off(-.42)),(.08,.05,.08),mat('ro',(.9,.35,.45),.6,sss=.3))
            for z in(-.62,-.85,-1.06): ell((0,-.565+.0*z,off(z)),(.03,.02,.03),mat('bu',(.02,.02,.03),.2))
        if k=='twin':
            sc=cloth((.50,.012,.03),sheen=.4); tube([(.70*math.cos(a),.60*math.sin(a),off(.08)+.07*math.sin(a)) for a in np.linspace(0,6.283,60,endpoint=False)],.13,sc,closed=True); tube([(.22,-.66,off(.0)),(.30,-.78,off(-.4)),(.26,-.76,off(-.85))],[.10,.12,.13],sc)
            gd=mat('gd',(.6,.5,.35),.25,metal=1); tube([(.655*math.cos(a),.525*math.sin(a),off(-1.02)) for a in np.linspace(0,6.283,60,endpoint=False)],.06,mat('be',(.06,.025,.012),.4),closed=True); box=ell((0,-.56,off(-1.02)),(.13,.05,.10),gd)
SK={'lemon':(.88,.62,.04),'straw':(.62,.02,.03),'placido':(.88,.54,.045),'groom':(.88,.54,.045),'twin':(.88,.54,.045),'pine':(.80,.38,.05)}
RA=lambda k:.058 if k in('lemon','straw','pine') else .068
def upper(k): tube([(0,0,off(0)),(0,0,off(-.27)),(0,0,off(-.54))],RA(k),mat('arm',SK[k],.4,sss=.2),n=24)
def fore(k):
    m=mat('arm',SK[k],.4,sss=.2); tube([(0,0,off(0)),(0,0,off(-.25)),(0,0,off(-.5))],RA(k),m,n=24); hand((0,-.02,off(-.58)),(0,0,-1),m,s=1.12)
def blender():
    f=dict(cx=0,ez=-.33,ex=.36,re=.27,mz=-.96,mw=.36,lip=.035,iris=(.75,.10,.02),bw=.08)
    v,fc=lathe(sbox(1.05,.85,-1.75,.10,4.5,9,-.10),360,240); col=np.tile(np.array([.42,.012,.02]),(len(v),1)); m=mat('bl',(1,1,1),.18,attr='col',coat=1); b=mesh('body',v,fc,m,cols=col); F=Face(b,f)
    commons(F,m,mat('l2',(.36,.01,.018),.2,coat=1),mat('lid',(.20,.006,.012),.2,coat=1),mat('lip',(.07,.004,.008),.2,coat=1),(.03,.03,.035))
    ch=mat('chr',(.75,.77,.80),.12,metal=1); y=F.y(0,-1.5)
    for i,x in enumerate((-.5,-.17,.17,.5)): ell((x,y-.02,-1.48),(.11,.06,.09),ch if i else mat('on',(1,.12,.02),emit=5),n=24)
    tube([(.80*math.cos(a),.68*math.sin(a),.14) for a in np.linspace(0,6.283,72,endpoint=False)],.09,ch,closed=True)
    gl=mat('glass',(.75,.88,.95),.04,coat=1,alpha=.22); jar=lambda p,t:np.c_[(.68+.26*t)*np.cos(p)*(0<t<1),(.60+.22*t)*np.sin(p)*(0<t<1),np.full_like(p,.16+1.42*t)]
    vv,ff=lathe(jar,120,60); mesh('jar',vv,ff,gl)
    sm=mat('sm',(.98,.72,.16),.3,sss=.4,coat=.6); vv,ff=lathe(lambda p,t:np.c_[(.62+.12*t)*np.cos(p)*(0<t<1),(.54+.10*t)*np.sin(p)*(0<t<1),.20+.66*t+.03*np.sin(p*3)*(t>.9)],100,40); mesh('sm',vv,ff,sm)
    ic=mat('ic',(.8,.93,1),.05,coat=1,alpha=.55); random.seed(3)
    for i in range(7): bpy.ops.mesh.primitive_cube_add(size=.24,location=(random.uniform(-.5,.5),random.uniform(-.45,-.2),random.uniform(.80,.98))); o=bpy.context.object; o.rotation_euler=[random.random()*3 for _ in range(3)]; o.data.materials.append(ic); o.modifiers.new('b','BEVEL').width=.03
    bk=mat('bk',(.015,.015,.02),.3,coat=.4); vv,ff=lathe(lambda p,t:np.c_[.98*np.cos(p)*(0<t<1),.86*np.sin(p)*(0<t<1),np.full_like(p,1.56+.16*t)],100,20); mesh('ld',vv,ff,bk); ell((0,0,1.78),(.26,.24,.13),bk)
    tube([(.86,0,1.35),(1.25,0,1.25),(1.27,0,.6),(.78,0,.40)],.085,bk); return F
HD={'lemon':(lambda:lemon('n'),e(lid=30,brow=(-.05,.09,.02),roll=-8),ms(.03),{'L':(-.8,0)}),
 'straw':(lambda:strawberry('n'),e(lid=62,brow=(.11,-.05,.05),roll=8,pupil=.85),ms(-.07),{'L':(0,-.85)}),
 'placido':(lambda:banana(1,'clean'),e(lid=56,brow=(.07,-.02,.06),roll=3,pupil=1.05),ms(.05),{'L':(-.8,.1)}),
 'groom':(lambda:banana(0,'n'),e(lid=62,brow=(.12,-.09,.03),roll=10,pupil=.75),ms(-.07),{'L':(-.8,0)}),
 'twin':(lambda:banana(1,'n'),e(lid=28,brow=(-.03,-.03,-.02),roll=2),ms(-.08),{'L':(-.7,-.2)}),
 'pine':(lambda:pine('n'),e(lid=46,brow=(.03,-.02,0)),ms(-.03),{'L':(-.5,-.1)}),
 'blender':(blender,e(lid=22,brow=(-.12,.10,-.02),roll=-12,pupil=.6),ms(.09),{'L':(-.8,0)})}
if __name__=='__main__':
    piv=pt
    for job in _g:
        k,part=job.split(':'); s=reset(); s.cycles.samples=14 if draft else 26
        if draft: s.render.resolution_percentage=30
        if part=='head':
            mk,E,Ms,gz=HD[k]; F=mk(); f=F.f
            for o in getattr(F,'mous',[]): bpy.data.objects.remove(o,do_unlink=True)
            bm=box(s,f['cx']-f['mw']*1.45,f['cx']+f['mw']*1.45,f['mz']-f['mw']*1.05,f['mz']+f['mw']*.72); be=box(s,f['cx']-f['ex']-f['re']*1.75,f['cx']+f['ex']+f['re']*1.75,f['ez']-f['re']*1.25,f['ez']+f['re']*2.0)
            ks=[('X',E,Ms['A'],None)] if draft else [('X',E,Ms['X'],None)]+[(q,E,Ms[q],bm) for q in 'AEOW']+[('blink',dict(E,blink=1),Ms['X'],be)]+[('g'+q,dict(E,gaze=g),Ms['X'],be) for q,g in gz.items()]
            for q,EE,M,b in ks: F.parts(EE,M); render(s,f'{OUT}{k}_{q}.png',b); F.clear()
            json.dump(dict(bm=bm,be=be),open(f'{OUT}{k}.json','w'))
        else:
            {'torso':torso,'upper':upper,'fore':fore,'leg':None}[part](k); render(s,f'{OUT}{k}_{part}.png',None if part=='torso' else (.3,.7,.0,1))
    json.dump(dict(pivot=pt(0,TZ)),open(OUT+'piv.json','w'))
