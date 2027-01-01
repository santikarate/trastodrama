# personajes de "La herencia".  python3 frut.py trabajo... [-d]
import sys; _A=sys.argv[1:]; sys.argv=['x']+(['-d'] if '-d' in _A else [])
exec(open('/tmp/mandoc.py').read())
OUT_='/tmp/dv/' if draft else '/tmp/rv/'
def sobre(F,p,R=6):  # punto de la superficie visto de frente
    return F.y(p[0],p[1])
def collar(F,z0,amp,r,m,n=34):
    for i in range(n):
        a=2*math.pi*i/n; d=Vector((math.cos(a),math.sin(a),0)); h=F.bvh.ray_cast(Vector((6*d.x,6*d.y,z0+amp*d.y)),-d)
        if h[0]: ell(h[0]+d*r*.55,(r,)*3,m,n=16)
def bigote(F,z,esc,c,dy=.05):
    m=mat('bg',c,.5,sheen=.4)
    for q in(-1,1): tube([(q*a*esc,F.y(q*a*esc,z+b*esc)-dy,z+b*esc) for a,b in((.01,.03),(.16,.03),(.32,-.04),(.44,.02),(.47,.12))],[.07*esc,.10*esc,.075*esc,.035*esc,.01],m)
def pajarita(F,z,m,s=1,x=0):
    y=F.y(x,z)-.08
    for q in(-1,1): v,f=lathe(lambda p,t:np.c_[np.full_like(p,q*.34*t*s),(.02+.06*t)*np.cos(p)*(t<1),(.05+.14*t**.8)*s*np.sin(p)*(0<t<1)],30,20); o=mesh('pj',v,f,m); o.location=(x,y,z)
    ell((x,y-.03,z),(.07*s,.07,.08*s),m)
def pera(joven=0):
    f=dict(cx=0,ez=.20,ex=.29,re=.255,mz=-.40,mw=.29,lip=.042,iris=(.10,.40,.16),lash=1,bw=.032)
    def fn(p,t):
        z=-1.40+2.55*t; u=(z+1.40)/2.55; r=1.02*math.sqrt(max(0,1-((z+.50)/.90)**2)) if z<-.50 else .62+.40*(.5+.5*math.cos(math.pi*min(1,(z+.50)/1.15)))
        if z>.65: r=.62*math.sqrt(max(0,1-((z-.65)/.50)**2.2))
        return np.c_[r*np.cos(p),r*.93*np.sin(p),np.full_like(p,z)]
    rg=np.random.default_rng(3)
    def pinta(v,c):
        for i in range(90): p=v[rg.integers(len(v))]; d=np.linalg.norm(v-p,axis=1); k=(np.clip((rg.uniform(.010,.022)-d)/.008,0,1)*.45)[:,None]; c=c*(1-k)+np.array([.35,.28,.05])*k
        return c
    a,b=((.62,.70,.10),(.80,.80,.22)) if joven else ((.60,.60,.07),(.74,.68,.13))
    F=cuerpo(fn,f,a,b,320,280,.32,coat=.45,sss=.2,bl=(.95,.38,.28),blq=.6,pinta=pinta,lid=(.25,.62,.50) if joven else (.34,.10,.36),l2=(.74,.72,.18),lip=(.70,.02,.06),brow=(.10,.05,.02))
    ell((0,F.y(0,-.06)-.03,-.06),(.07,.08,.065),F.mskin2); st=mat('st',(.22,.11,.04),.7)
    tube([(0,0,1.08),(.03,0,1.25),(.10,0,1.40)],[.06,.05,.065],st); ell((.34,F.y(.34,-.30)-.005,-.30),(.022,.015,.022),mat('lu',(.06,.02,.01),.5),n=12)
    pe=mat('pearl',(.95,.90,.86),.12,coat=1)
    for q in(-1,1): h=F.bvh.ray_cast(Vector((6*q,-.1,-.02)),Vector((-q,0,0)))[0]; ell((h.x+q*.03,-.14,-.06),(.05,)*3,mat('gd',(.95,.62,.2),.2,metal=1),n=16); ell((h.x+q*.05,-.16,-.22),(.08,.08,.11),pe,n=20)
    if joven:
        g=mat('lf',(.10,.42,.08),.45,coat=.2); leaf((.05,0,1.15),(-1,-.1,.35),.60,.17,g,droop=.4); ro=mat('ro',(.95,.18,.35),.5,sss=.2)
        for i in range(7): q=i*.898; ell((.42+.10*math.cos(q),F.y(.42,.80)-.06,.80+.10*math.sin(q)),(.085,.05,.085),ro,n=16)
        ell((.42,F.y(.42,.80)-.12,.80),(.06,)*3,mat('am',(1,.72,.1),.4),n=16); collar(F,-.78,.06,.05,mat('rj',(.9,.10,.2),.15,coat=1),44); return F
    collar(F,-.78,.06,.068,pe)
    nl=mat('nl',(.012,.010,.016),.7,sheen=.25); tul=mat('tul',(.015,.012,.02),.6,alpha=.55,sheen=.3)
    v,ff=lathe(lambda p,t:np.c_[1.0*math.sin(math.pi*t)**.35*np.cos(p)*(0<t<1),.9*math.sin(math.pi*t)**.35*np.sin(p)*(0<t<1),(t-.5)*.09+.10*np.cos(p)**2],90,30); o=mesh('ala',v,ff,nl); o.location=(0,-.02,.86); o.rotation_euler=(D(10),D(-9),0)
    v,ff=lathe(lambda p,t:np.c_[(.50*(1-.1*t) if t<.9 else .45*math.sqrt(max(0,1-((t-.9)/.1)**2)))*np.cos(p),(.48*(1-.1*t) if t<.9 else .43*math.sqrt(max(0,1-((t-.9)/.1)**2)))*np.sin(p),np.full_like(p,.48*t)],80,40); o=mesh('copa',v,ff,nl); o.location=(-.02,0,.88); o.rotation_euler=(D(10),D(-9),0)
    for i in range(14): q=i*2.4; r=.02*i**.8; ell((.40+r*math.cos(q),-.50-.03*(1-i/14),1.00+r*math.sin(q)),(.055,.035,.055),mat('rn',(.30,.01,.03),.5,sss=.1),n=12)
    vv=[];fc=[];A=90;Bn=30
    for i in range(Bn):
        t=i/(Bn-1)
        for j in range(A): a=math.pi*(-.06+1.12*j/(A-1)); r=.62+.62*t**.7+.04*math.sin(a*22)*t; vv.append((r*math.cos(a),.10+r*.72*math.sin(a),.95-2.3*t**1.15))
    for i in range(Bn-1):
        for j in range(A-1): k=i*A+j; fc.append((k,k+1,k+A+1,k+A))
    mesh('velo',vv,fc,tul); return F
def kiwi(jard=0):
    f=dict(cx=0,ez=.16,ex=.31,re=.265,mz=-.36,mw=.29,lip=.032,iris=(.42,.20,.05),lash=0 if jard else 1,bw=.06 if jard else .036); rg=np.random.default_rng(5)
    def fn(p,t): q=2*t-1; r=1.04*max(0,1-abs(q)**2.2)**.5; return np.c_[r*np.cos(p),r*.90*np.sin(p),np.full_like(p,-1.16+2.2*t)]
    def pinta(v,c):
        x,z=v[:,0],v[:,2]+.06; r=np.hypot(x/.90,z/.95); fr=v[:,1]<0; a=np.arctan2(z,x)
        k=(np.clip((.985-r)/.02,0,1)*fr)[:,None]; gr=np.array([.30,.56,.05])*(1+.10*np.sin(a*38)[:,None]); cl=np.clip((.55-r)/.35,0,1)[:,None]; gr=gr*(1-cl*.6)+np.array([.66,.80,.28])*cl*.6; bd=np.clip((r-.90)/.05,0,1)[:,None]; gr=gr*(1-bd*.6)+np.array([.55,.72,.20])*bd*.6; c=c*(1-k)+gr*k
        for i in range(34):
            q=2*math.pi*i/34; rr=.80+.035*(i%2); px,pz=rr*.90*math.cos(q),rr*.95*math.sin(q); dx,dz=x-px,z-pz; u=dx*math.cos(q)+dz*math.sin(q); w=-dx*math.sin(q)+dz*math.cos(q); s=(np.clip(1.5-np.hypot(u/.042,w/.018),0,1)*fr)[:,None]; c=c*(1-s)+np.array([.02,.015,.01])*s
        return c
    F=cuerpo(fn,f,(.26,.14,.05),(.34,.20,.08),420,340,.42,coat=.35,sss=.15,bl=(.95,.45,.25),blq=.35,pinta=pinta,lid=(.24,.42,.05) if jard else (.85,.30,.45),l2=(.45,.64,.12),lip=(.35,.14,.05) if jard else (.80,.10,.22),brow=(.10,.05,.02))
    ell((0,F.y(0,-.10)-.03,-.10),(.10,.10,.085) if jard else (.065,.07,.06),F.mskin2)
    if jard:
        bigote(F,-.20,.95,(.10,.045,.015)); pj=mat('pj',(.86,.62,.24),.85,bump=.5); rb=mat('rb',(.75,.06,.06),.6)
        v,ff=lathe(lambda p,t:np.c_[1.32*math.sin(math.pi*t)**.35*np.cos(p)*(0<t<1),1.1*math.sin(math.pi*t)**.35*np.sin(p)*(0<t<1),(t-.5)*.09+.13*np.cos(p)**2+.02*np.sin(p*9)],120,30); o=mesh('ala',v,ff,pj); o.location=(0,-.05,.80); o.rotation_euler=(D(9),D(6),0)
        v,ff=lathe(lambda p,t:np.c_[.62*(1-t**4)**.5*np.cos(p),.58*(1-t**4)**.5*np.sin(p),np.full_like(p,.55*t)],80,40); o=mesh('copa',v,ff,pj); o.location=(0,0,.82); o.rotation_euler=(D(9),D(6),0)
        v,ff=lathe(lambda p,t:np.c_[.635*(0<t<1)*np.cos(p),.60*(0<t<1)*np.sin(p),np.full_like(p,.04+.14*t)],80,8); o=mesh('cin',v,ff,rb); o.location=(0,0,.82); o.rotation_euler=(D(9),D(6),0)
    else:
        m=mat('lz',(.90,.12,.30),.4,coat=.4); z=1.0
        for q in(-1,1): v,ff=lathe(lambda p,t:np.c_[np.full_like(p,q*.40*t),(.03+.08*t)*np.cos(p)*(t<1),(.05+.17*t**.8)*np.sin(p)*(0<t<1)],30,20); o=mesh('lz',v,ff,m); o.location=(.30,-.42,z); o.rotation_euler=(0,D(18),0)
        ell((.30,-.50,z),(.085,.08,.095),m)
    return F
def uva():
    f=dict(cx=0,ez=.22,ex=.30,re=.265,mz=-.33,mw=.28,lip=.03,iris=(.20,.45,.60),bw=.052)
    def fn(p,t): q=2*t-1; r=.88*max(0,1-abs(q)**2.2)**.5; return np.c_[r*np.cos(p),r*.92*np.sin(p),np.full_like(p,-1.0+2.0*t)]
    F=cuerpo(fn,f,(.20,.035,.26),(.34,.07,.42),300,260,.20,coat=.8,sss=.2,bl=(.85,.20,.45),blq=.5,lid=(.24,.04,.32),l2=(.36,.09,.44),lip=(.45,.04,.16),brow=(.05,.01,.06))
    ell((0,F.y(0,-.06)-.03,-.06),(.085,.085,.075),F.mskin2); g=[mat('g%d'%i,c,.18,coat=.9,sss=.2) for i,c in enumerate(((.26,.045,.33),(.20,.035,.27),(.32,.07,.38)))]
    random.seed(4)
    for z,n,R,r in((.55,7,.84,.30),(.05,8,.95,.31),(-.45,8,.90,.31),(-.88,6,.66,.30),(-1.22,4,.34,.28)):
        for i in range(n):
            a=2*math.pi*(i+.5*random.random())/n+z*3; x,y=R*math.cos(a),R*.85*math.sin(a)
            if y<-.25 and z>-.8 and abs(x)<.80: continue
            ell((x,y+.05,z+random.uniform(-.05,.05)),(r,r,r*1.08),g[random.randrange(3)],n=24)
    tube([(0,.1,.9),(.02,.05,1.2),(-.10,0,1.42)],[.07,.05,.065],mat('st',(.24,.15,.05),.7)); lf=mat('lf',(.14,.42,.08),.45,coat=.2); leaf((.0,0,1.05),(1,-.25,.30),.75,.26,lf,droop=.4); leaf((.0,0,1.05),(-1,.1,.25),.55,.2,lf,droop=.4)
    return F
def sandia(papa=0):
    f=dict(cx=0,ez=.20,ex=.33,re=.265,mz=-.38,mw=.31,lip=.032,iris=(.30,.14,.04),bw=.07 if papa else .055)
    def fn(p,t): q=2*t-1; r=1.14*max(0,1-abs(q)**2.15)**.5; return np.c_[r*np.cos(p),r*.90*np.sin(p),np.full_like(p,-1.22+2.3*t)]
    def pinta(v,c):
        a=np.arctan2(v[:,1],v[:,0]); z=v[:,2]; w=a*9+.55*np.sin(z*9+np.round(a*9/6.283)*2)+.25*np.sin(z*23+a*5); k=np.clip((np.cos(w)-.15)/.25,0,1)
        d=np.hypot(v[:,0]/.72,(z+.03)/.78); k=k*np.where(v[:,1]<0,np.clip((d-.72)/.35,.12,1),1); k=k[:,None]; return c*(1-k)+np.array([.02,.13,.03])*k
    F=cuerpo(fn,f,(.22,.50,.10),(.34,.62,.16),420,340,.22,coat=.7,sss=.1,bl=(.95,.30,.25),blq=.5,pinta=pinta,lid=(.16,.40,.08),l2=(.32,.58,.16),lip=(.62,.10,.10),brow=(.62,.62,.60) if papa else (.03,.05,.02))
    ell((0,F.y(0,-.08)-.03,-.08),(.12,.12,.10),F.mskin2); tube([(0,0,1.02),(.05,0,1.20),(.18,0,1.30),(.24,0,1.20)],[.06,.05,.04,.02],mat('st',(.25,.30,.06),.6))
    if papa:
        bigote(F,-.20,1.15,(.66,.66,.64)); dk=mat('cb',(.50,.02,.03),.5,sheen=.2); z=-.86; pajarita(F,z,dk,1.1)
    else:
        bigote(F,-.20,.80,(.03,.02,.01),.04); pajarita(F,-.86,mat('cb',(.06,.10,.45),.5,sheen=.2),.95)
    return F
def sombrero():
    pj=mat('pj',(.86,.62,.24),.85,bump=.5); rb=mat('rb',(.75,.06,.06),.6); R=(D(28),D(-8),0)
    for g,m in((lambda p,t:np.c_[1.25*math.sin(math.pi*t)**.35*np.cos(p)*(0<t<1),1.1*math.sin(math.pi*t)**.35*np.sin(p)*(0<t<1),(t-.5)*.09+.13*np.cos(p)**2],pj),(lambda p,t:np.c_[.62*(1-t**4)**.5*np.cos(p),.58*(1-t**4)**.5*np.sin(p),np.full_like(p,.58*t)],pj),(lambda p,t:np.c_[.635*(0<t<1)*np.cos(p),.60*(0<t<1)*np.sin(p),np.full_like(p,.04+.14*t)],rb)):
        v,ff=lathe(g,120,40); o=mesh('s',v,ff,m); o.rotation_euler=R; o.location=(0,0,-.2)
def jardin():
    os.environ['BG']='x'; exec(open('/home/claude/s/bg2.py').read().split("if which=='cellar':")[0],globals())
    box3((0,9,4),(30,.1,20),mat('ci',(.35,.68,.95),emit=.9),.001); box3((0,0,-1.7),(20,16,.2),mat('cs',(.20,.50,.10),.9,bump=.8),.01)
    for x,z,r in((-3,5,.7),(-2.2,5.2,.9),(-1.4,4.95,.6),(2.6,5.6,.6),(3.3,5.7,.75)): ell((x,8.6,z),(r*1.2,.2,r*.6),mat('nu',(1,1,1),emit=1.1))
    wh=mat('va',(.92,.90,.85),.5)
    for i in range(17): x=-5.6+i*.7; box3((x,6.2,-.5),(.42,.10,2.1),wh,.03); ell((x,6.2,.56),(.21,.05,.2),wh)
    for z in(-.9,.1): box3((0,6.3,z),(12,.08,.2),wh,.02)
    g=[mat('h%d'%i,c,.7) for i,c in enumerate(((.10,.36,.08),(.16,.46,.10),(.08,.28,.07)))]; fl=[mat('f%d'%i,c,.5,sss=.2) for i,c in enumerate(((.95,.12,.25),(1,.70,.10),(.95,.45,.75),(1,.95,.9)))]
    for x,y,z,r in((-4,5.2,-.6,1.2),(-2.6,5.4,-.9,.9),(3.9,5.2,-.5,1.3),(2.5,5.4,-.95,.85),(0,5.7,-1.25,.7)):
        for i in range(60): a=random.uniform(0,6.28);b=random.uniform(-.2,1.5); q=(x+r*math.cos(a)*math.cos(b),y+r*.7*math.sin(a)*math.cos(b),z+r*math.sin(b)); ell(q,(.24,)*3,g[i%3],n=10)
        for i in range(16): a=random.uniform(3.4,6.0);b=random.uniform(0,1.3); ell((x+r*1.12*math.cos(a)*math.cos(b),y-.25+r*.85*math.sin(a)*math.cos(b),z+r*1.1*math.sin(b)),(.13,.08,.13),fl[(i+int(x))%4],n=10)
    wd=mat('wd',(.34,.18,.08),.7); cyl(-3.9,7.2,-1.6,2.6,.35,wd)
    for i in range(70): a=random.uniform(0,6.28);b=random.uniform(-1,1.5); ell((-3.9+1.7*math.cos(a)*math.cos(b),7.2+.8*math.sin(a)*math.cos(b),3.6+1.3*math.sin(b)),(.45,)*3,g[i%3],n=10)
    for i in range(12): ell((-3.9+random.uniform(-1.4,1.4),6.2,3.4+random.uniform(-1,1)),(.16,)*3,fl[0],n=12)
    L((-4,-3,7),3,1300,(1,.93,.75),(0,5,0)); s=bpy.context.scene; s.world.node_tree.nodes['Background'].inputs[1].default_value=.9; s.cycles.samples=22; s.render.resolution_percentage=58; render(s,OUT_+'jardin.png')
HD={'pera':(pera,e(lid=34,brow=(.02,.06,.04),roll=-4),ms(-.02)),'pera_n':(pera,e(lid=66,low=60,brow=(.11,-.04,.08),pupil=.75,gaze=(.5,.1)),ms(-.10)),
'perajoven':(lambda:pera(1),e(lid=36,brow=(.09,.03,.05),roll=2),ms(.24)),
'kiwi':(kiwi,e(lid=40,brow=(-.05,.05,-.01),roll=-8),ms(-.06)),'kiwi_s':(kiwi,e(lid=78,low=64,brow=(.10,-.01,.12),pupil=.62),ms(-.12)),
'uva':(uva,e(lid=42,brow=(.06,-.04,.02),roll=6),ms(-.08)),'uva_s':(uva,e(lid=78,low=64,brow=(.11,-.02,.13),pupil=.62),ms(-.12)),
'sandia':(sandia,e(lid=28,brow=(-.03,.09,.02),roll=-6),ms(.18)),'sandia_s':(sandia,e(lid=78,low=64,brow=(.10,-.02,.13),pupil=.62),ms(-.12)),
'papa':(lambda:sandia(1),e(lid=30,brow=(-.09,.05,-.02),roll=-12),ms(-.08)),'jardinero':(lambda:kiwi(1),e(lid=34,brow=(.02,.07,.05),roll=-4),ms(.20))}
if 'jardin' in _A: jardin()
if 'sombrero' in _A:
    s=reset(); s.cycles.samples=12 if draft else 20; s.render.resolution_percentage=28 if draft else 60; sombrero(); render(s,OUT_+'sombrero_X.png'); json.dump(dict(bm=[0]*4,be=[0]*4),open(OUT_+'sombrero.json','w'))
if 'brazos' in _A:
    for n,c in(('pera',(.74,.68,.13)),('kiwi',(.34,.20,.08)),('uva',(.34,.07,.42)),('sandia',(.30,.56,.14))): brazos(n,c,.058,.4)
for k in [a for a in _A if a in HD]:
    s=reset(); s.cycles.samples=12 if draft else 18; s.render.resolution_percentage=28 if draft else 70
    mk,E,Ms=HD[k]; F=mk(); f=F.f
    bm=box(s,f['cx']-f['mw']*1.45,f['cx']+f['mw']*1.45,f['mz']-f['mw']*1.05,f['mz']+f['mw']*.72); be=box(s,f['cx']-f['ex']-f['re']*1.75,f['cx']+f['ex']+f['re']*1.75,f['ez']-f['re']*1.25,f['ez']+f['re']*2.0)
    Q=[('X',E,Ms['X'],None)] if draft else [('X',E,Ms['X'],None)]+[(q,E,Ms[q],bm) for q in 'AEOW']+[('blink',dict(E,blink=1),Ms['X'],be),('gL',dict(E,gaze=(-.8,0)),Ms['X'],be)]
    for q,EE,M,b in Q: F.parts(EE,M); render(s,f'{OUT_}{k}_{q}.png',b); F.clear()
    json.dump(dict(bm=bm,be=be),open(f'{OUT_}{k}.json','w'))
